import os

TEXT = """Black Opium-inspired kitchen perfume (50.0g, ~15% EDP)
Weigh (0.1g scale) into a clean dark-glass bottle:
Perfumer's alcohol (190-proof ethanol) 42.5g
Black coffee CO2 extract 2.0g
Vanilla absolute 1.8g
Jasmine absolute 0.9g
Orange blossom absolute 0.8g
Pear accord (ethyl decadienoate) 0.5g
Pink pepper essential oil 0.3g
Patchouli essential oil 0.6g
Cedarwood essential oil 0.6g
Coffee+vanilla lead, jasmine+orange blossom are the white-flower heart, pear+pink pepper the bright top, patchouli+cedar the base.
Mix: gloves on. Add alcohol, then patchouli+cedar, vanilla+coffee, jasmine+orange blossom, last pear+pink pepper. Swirl 1 min, cap tightly.
Macerate 3-4 weeks cool and dark; shake gently daily week 1, then weekly. Rest 2 days, coffee-filter if cloudy, label date/ingredients.
Safety: patch-test 1 spray inside elbow, wait 24h; stop if red/itchy. Avoid eyes, broken skin, flames; flammable, keep from children, never ingest. Check supplier IFRA limits (jasmine, pink pepper).
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
