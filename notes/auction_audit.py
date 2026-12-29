"""Reproduce the axp.one Devnet campaign counts with Python 3.9+.

python3 auction_audit.py
python3 auction_audit.py --cap 20000
python3 auction_audit.py --check devnet-funded-acceptance.json devnet-funded-verification.json

Sources: Gaganub/axp-one @ b27f8865bf9b6641113c0819a3f12899a151234d
See axp.md for the two source files, test restrictions and interpretation.
No network access. Monetary inputs are integer base units of test USDC.
"""

import argparse
import json
from collections import Counter, defaultdict
from pathlib import Path

PRICE = 1500
CAP = 40000
DEPOSIT = 50000
# Accepted deliveries per funded campaign, sorted within each worker.
# A row of seven belongs to an excluded worker. Each had one expired opening.
SNAPSHOT = [
    (26, 26, 12, 0, 0, 0, 0, 0),  # 01
    (26, 26, 12, 0, 0, 0, 0, 0),
    (26, 26, 12, 0, 0, 0, 0, 0),
    (26, 26, 12, 0, 0, 0, 0, 0),
    (26, 26, 12, 0, 0, 0, 0, 0),
    (26, 26, 12, 0, 0, 0, 0, 0),
    (26, 26, 12, 0, 0, 0, 0, 0),
    (26, 26, 11, 0, 0, 0, 0, 0),
    (26, 26, 11, 0, 0, 0, 0, 0),
    (26, 26, 11, 0, 0, 0, 0, 0),  # 10
    (0, 0, 0, 0, 0, 0, 0),
    (26, 26, 11, 0, 0, 0, 0, 0),
    (26, 26, 10, 0, 0, 0, 0, 0),
    (0, 0, 0, 0, 0, 0, 0),
    (0, 0, 0, 0, 0, 0, 0),
    (26, 26, 10, 0, 0, 0, 0, 0),  # 16
]


def require(ok, message):
    if not ok:
        raise ValueError(message)


def check_sources(acceptance, verification):
    """Reconcile two public exports locally. This does not query a blockchain."""
    a, v = (json.loads(Path(p).read_text(encoding='utf-8')) for p in (acceptance, verification))
    require(a['network'] == v['network'] == 'solana-devnet', 'Unexpected network')
    require(a['source']['runId'] == v['source']['runId'] == 'network-scale-2026-10-07-v1', 'Run ID mismatch')
    tx = {(t['channelId'], t['operation']): t for t in v['transactions']}
    require(len(tx) == len(v['transactions']) == 250, 'Expected 250 distinct channel events')
    require(v['status'] == 'verified', 'Unexpected report status')
    groups = defaultdict(list)
    total_paid = 0
    for campaign in a['campaigns']:
        payment = campaign['payment']
        ident = payment['channelId']
        groups[payment['workerId']].append(campaign['deliveryCount'])
        require(payment['phase'] == 'finalized', 'Unfinished channel')
        require(int(payment['confirmedDepositBaseUnits']) == DEPOSIT, 'Deposit mismatch')
        charges = payment['vouchers']
        require(len(charges) == campaign['deliveryCount'], 'Voucher count mismatch')
        for i, charge in enumerate(charges, start=1):
            require(int(charge['incrementBaseUnits']) == PRICE, 'Unexpected price')
            require(int(charge['cumulativeAmountBaseUnits']) == i * PRICE, 'Voucher total mismatch')
        paid = len(charges) * PRICE
        require(paid <= CAP and paid == int(payment['settledBaseUnits']), 'Settlement mismatch')
        opened = tx.pop((ident, 'open'))['tokenDeltas']
        closed = tx.pop((ident, 'close'))['tokenDeltas']
        total_paid += paid
        require(-int(opened['payer']) == DEPOSIT, 'Opening amount mismatch')
        require(int(closed['publisher']) == paid, 'Publisher amount mismatch')
        require(int(closed['payer']) == int(payment['refundBaseUnits']), 'Refund mismatch')
        require(-int(opened['payer']) == int(closed['payer']) + paid, 'Unbalanced deposit')
    require(total_paid == 1236000, 'Unexpected total payout')
    require(sorted(groups) == [f'worker-{i:02}' for i in range(1, 17)], 'Worker mismatch')
    observed = [tuple(sorted(groups[k], reverse=True)) for k in sorted(groups)]
    require(not tx and observed == SNAPSHOT, 'Snapshot mismatch')


def floor_for(cap):
    """Fewest campaigns that could carry the observed volume, at a fixed price."""
    require(cap <= DEPOSIT, 'Cap exceeds the test deposit.')
    max_uses = cap // PRICE
    require(max_uses > 0, 'Cap must fund at least one delivery.')
    result = []
    for row in SNAPSHOT:
        count = (sum(row) + max_uses - 1) // max_uses
        require(count <= len(row), 'Original volume impossible at this cap.')
        result.append(count)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--cap', type=int, default=CAP, help='Base units per campaign')
    parser.add_argument('--check', nargs=2, metavar=('ACCEPTANCE', 'VERIFICATION'))
    args = parser.parse_args()
    try:
        if args.check:
            check_sources(*args.check)
            print('Both source exports reconcile to the snapshot.')
        minimum = floor_for(args.cap)
    except (OSError, KeyError, ValueError, TypeError) as exc:
        parser.error(str(exc))
    counts = Counter(x for row in SNAPSHOT for x in row)
    served = [sum(x > 0 for x in row) for row in SNAPSHOT]
    active = [row for row in SNAPSHOT if len(row) == 8]
    total = sum(map(sum, SNAPSHOT))
    print(f'Funded: {sum(counts.values())} | Served: {sum(served)} | Zero: {counts[0]}')
    deposited = sum(counts.values()) * DEPOSIT
    paid = total * PRICE
    print(f'Deliveries: {total} | Active workers: {len(active)}')
    print(f'Test USDC: {deposited / 1e6:.3f} deposited | {paid / 1e6:.3f} paid | '
          f'{(deposited - paid) / 1e6:.3f} refunded')
    print(f'Zero on active workers: {sum(r.count(0) for r in active)}')
    print(f'Zero on excluded workers: {sum(len(r) for r in SNAPSHOT if len(r) < 8)}')
    print(f'Top two per active worker: {sum(sum(r[:2]) for r in active) / total:.1%}')
    print(f'At cap {args.cap}, one campaign can fund {args.cap // PRICE} deliveries.')
    print(f'Minimum campaigns at fixed volume and unit price: {sum(minimum)}')
    if args.cap == CAP:
        require(minimum == served, 'Unexpected spread')
        print('Every active worker hit its mathematical minimum.')


if __name__ == '__main__':
    main()
