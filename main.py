import os

ENTRY = """1. Ladle 1 litre of salty broth into a container; cool 5 minutes, label 'salty stock', freeze for a future unsalted stew.
2. Add 1 litre hot water to the pot. Stir in 300g unsalted frozen mixed vegetables and 200g cooked unsalted rice.
3. Simmer 8 minutes, stirring twice. Taste; if still sharp, swap another 250ml broth for 250ml hot water and simmer 3 minutes.
4. Stir in 1 tablespoon lemon juice and 1 teaspoon sugar. Rest 2 minutes, taste again, serve with plain bread.
Why it works: dilution truly lowers salt, acid and sweetness soften its bite, and nothing is wasted."""


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
