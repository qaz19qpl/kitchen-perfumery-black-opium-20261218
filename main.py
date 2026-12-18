import os

ENTRY = """Midnight Counter, inspired by Black Opium: 30g batch (~35ml)
0.1g scale; FO=fragrance oil, EO=essential oil, perfume-grade.
Top: pear FO 0.4g, pink pepper EO 0.1g.
Heart: black coffee FO 0.8g, jasmine FO 0.6g, orange blossom FO 0.5g.
Base: vanilla FO 1.1g, patchouli EO 0.2g, cedarwood EO 0.3g.
Perfumer's alcohol (95% ethanol) 26.0g. Fragrance 4.0g total (~13%).
1. Weigh base, heart, then top oils into a clean 50ml amber bottle;
swirl, label with the date.
2. Add alcohol slowly, cap, shake 30 seconds until clear.
3. Macerate cool/dark 2 weeks, shaking daily in week 1; cure 1-2
weeks more. Test on a strip weekly; if cloudy, chill overnight and
coffee-filter.
4. Decant to a spray bottle, leaving headspace.
Safety: stay under each supplier's IFRA/allergen leave-on limit (use
the lowest). Patch-test one spray inside the elbow; wait 24-48h, stop
if it itches/burns/reddens. Never wear oils undiluted; avoid eyes and
broken skin; do not ingest. Flammable: keep from flames/children.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
