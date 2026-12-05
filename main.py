"""Fridge Raid Breakfast: The $5 Student Recipe — make.fun entry.

Writes a 10-minute high-protein breakfast recipe built from a
student fridge: one pan, cheap, with real measures, ordered steps
and honest protein numbers, plus a catchy name. Output goes to
/output/entry.txt.

Pure standard library, deterministic, no network. Running the program
twice produces byte-identical output.
"""

import os

# The recipe: One-Pan Dorm Shakshuka. Two eggs (~12g protein) plus
# a cheese slice (~6g) and bread (~3g) is ~21g total; tomato sauce
# keeps the eggs juicy, the bread is the spoon, and everything
# happens in one pan in 10 minutes for about $0.90. Every number is
# honest: eggs are ~6g protein each, a cheese slice ~6g, bread ~3g.
RECIPE = (
    "One-Pan Dorm Shakshuka \u2014 10 minutes, one pan, ~21g protein, ~$0.90.\n"
    "You need: 2 eggs, 1 tomato (or 3 tbsp ketchup), 1 cheese slice,\n"
    "1 bread slice, chili flakes, a splash of oil.\n"
    "1) Heat the pan, oil in.\n"
    "2) Crush the tomato in, simmer 2 minutes until saucy.\n"
    "3) Crack both eggs into the sauce, lid on, 3 minutes until the\n"
    "whites set.\n"
    "4) Lay the cheese over the eggs, toast the bread in the same pan.\n"
    "5) Eat straight from the pan \u2014 no plate, no extra washing up.\n"
    "Why it works: the sauce keeps the eggs juicy, the cheese melts\n"
    "into everything, and the bread is your spoon. Swap the tomato\n"
    "for last night's leftover salsa or sambal; swap the cheese for\n"
    "canned tuna if the fridge is bare."
)


def main():
    """Write the recipe to the output file.

    Gate checks, done at runtime so a broken entry fails loudly
    instead of submitting silently: UTF-8 text of 1-1000 characters,
    not only white space. The recipe must be cookable from a student
    fridge in 10 minutes, in one pan, with honest numbers.
    """
    assert 1 <= len(RECIPE) <= 1000, "entry length out of bounds"
    assert RECIPE.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isdir(out_dir):
        out_dir = "out"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
