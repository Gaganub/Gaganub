"""Gagan Umesh Biradar | Profile and illustrative timing example. Python 3.9+."""
from math import lcm


class GaganBiradar:
    def __init__(self):
        self.location = "Bengaluru, India · Active in Bengaluru and Singapore"
        self.role = (
            "Application Engineer at Space Energy Systems Private Limited "
            "(deputed to URSC, ISRO · Gaganyaan G1)"
        )
        self.responsibilities = (
            "Avionics test software and battery management and monitoring applications",
            "Business & Executive Operations in the Founder’s Office",
        )
        self.projects = {
            "axp.one": "https://github.com/Gaganub/axp-one",
            "Slot AMM": "https://github.com/Gaganub/Slot-Solana-Automated-Market-Maker-AMM-",
        }
        self.ai_work = (
            "AI Engineering Contributor at Mercor (Nov 2026–present) "
            "working on AI model evaluation and building my own AWS and n8n agents"
        )
        self.venture = (
            "Independent startup scout for VCs and family offices "
            "in Bengaluru and Singapore, focused on deep tech and enterprise AI"
        )
        self.studies = [
            "M.Sc. Financial Engineering · WorldQuant University "
            "(distance learning alongside full-time work)",
            "Corporate Finance and Valuation · CFI (self-paced)",
            "B.E. Information Science and Engineering · SDMCET "
            "(First Class with Distinction)",
        ]

me = GaganBiradar()
print(f"{me.role} | {me.responsibilities[1]}")

# LEOS communication target, axp.one design target, nominal Solana slot (ms).
periods = (32, 200, 400)
cycle = lcm(*periods)

def shared_boundaries(slot_delay):
    offsets = (0, 0, slot_delay)
    return [
        t for t in range(1, cycle + 1)
        if all((t - d) % p == 0 for p, d in zip(periods, offsets))
    ]

assert [cycle // p for p in periods] == [25, 4, 2]
assert shared_boundaries(0) == [800]
assert shared_boundaries(8) == []
print(f"Intervals per {cycle} ms: {[cycle // p for p in periods]}")
