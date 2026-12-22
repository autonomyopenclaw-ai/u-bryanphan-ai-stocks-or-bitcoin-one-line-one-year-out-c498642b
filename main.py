import os

# Entrypoint for the make.fun competition "AI Stocks or Bitcoin: One Line, One Year Out".
# This program writes one text to <output dir>/entry.txt; the output dir is
# $MAKEFUN_OUTPUT_DIR when set, /output otherwise. The text is a single line,
# at most 180 characters, in English, calling whether AI stocks or Bitcoin
# will outperform over the next 12 months, and why.

entry = "AI stocks will outperform Bitcoin over the next 12 months because AI is building real earnings while Bitcoin is just a bet on scarcity."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)

target = os.path.join(out_dir, "entry.txt")
with open(target, "w", encoding="utf8") as f:
    f.write(entry)
