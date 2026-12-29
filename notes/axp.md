[Back to profile](../README.md)

# axp.one campaign results

[axp.one](https://github.com/Gaganub/axp-one) · Solana devnet · 7 October 2026 · [Benchmark report](https://github.com/Gaganub/axp-one/blob/b27f8865bf9b6641113c0819a3f12899a151234d/BENCHMARK.md)

The test used 128 fictional campaigns, one sponsor and test USDC. Each group required eight funded campaigns. Three openings expired in separate groups, which left 21 funded campaigns idle. The 13 active groups completed 824 of the 1,024 planned requests.

<picture>
  <img src="../assets/campaigns.svg" width="100%" alt="39 campaigns delivered ads, 65 saw no delivery in active groups, 21 were idle and three openings expired.">
</picture>

| Campaign status | Count |
| --- | ---: |
| Delivered at least one ad | 39 |
| Active group, no delivery | 65 |
| Idle group, no delivery | 21 |
| Opening expired | 3 |
| **Total planned** | **128** |

## Settlement

The [publisher workflow](https://github.com/Gaganub/axp-one/blob/b27f8865bf9b6641113c0819a3f12899a151234d/docs/FLOWS.md) uses a signed receipt for each inserted ad. The receipt records insertion. It does not establish views or purchases.

All 125 funded channels settled. The sponsor received a full refund on the 86 channels without deliveries. The exported records cover 125 opening and 125 closing transactions.

| Balance | Test USDC |
| --- | ---: |
| Deposited | 6.250 |
| Paid to publisher | 1.236 |
| Refunded to sponsor | 5.014 |

The test stopped after 825 requests started. One request failed before the answer was returned. Nine provider attempts have unknown usage, so these records are incomplete for calculating operating costs.

## Campaign spending limits

In each active group, two campaigns delivered 26 ads each. Together they accounted for 676 of the 824 deliveries (82%). A third campaign in each group covered the remaining 10 to 12 deliveries.

At 1,500 base units per ad and a [40,000-unit spending cap](https://github.com/Gaganub/axp-one/blob/b27f8865bf9b6641113c0819a3f12899a151234d/packages/network-scale/profile.mjs), each campaign could fund up to 26 ads. The second row shows a calculated scenario with the same price and delivery volume in each group.

| Cap per campaign | Maximum ads per campaign | Minimum campaigns across 13 groups |
| ---: | ---: | ---: |
| 40,000 · observed | 26 | 39 |
| 20,000 · modeled | 13 | 65 |

## Reproduction

[Python audit](auction_audit.py) · [Campaign export](https://github.com/Gaganub/axp-one/blob/b27f8865bf9b6641113c0819a3f12899a151234d/artifacts/network-scale/devnet-funded-acceptance.json) · [Transaction export](https://github.com/Gaganub/axp-one/blob/b27f8865bf9b6641113c0819a3f12899a151234d/artifacts/network-scale/devnet-funded-verification.json)

From the `notes` directory, run the first two commands with Python 3.9+ using the included snapshot. For the last command, download the two raw JSON files above into the same directory. The check compares the exports locally and makes no network calls.

```sh
python3 auction_audit.py
python3 auction_audit.py --cap 20000
python3 auction_audit.py --check devnet-funded-acceptance.json devnet-funded-verification.json
```

[Back to profile](../README.md)
