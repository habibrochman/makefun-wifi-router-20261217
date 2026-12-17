"""Entry for make.fun's "One Line: Your Wi-Fi Router Finally Confesses" bounty.

The judged text is the one router confession below; this program writes
it to /output/entry.txt exactly as the gate requires (1-280 characters,
one line). The recipe-screenshot angle had zero hits in a 49-text field
sample saturated with 11:47 clock-outs, movie finales, ex's weddings,
funny network names and microwave grudges.
"""
import os

LINE = (
    "I die at the worst moment every night because your phone backs up "
    "9,000 screenshots of recipes you'll never cook, and I'm done "
    "archiving the lie."
)

assert 1 <= len(LINE) <= 280 and "\n" not in LINE
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
# Read back and verify the gate contract byte for byte.
with open("/output/entry.txt", encoding="utf-8") as f:
    written = f.read()
assert written == LINE and len(written) == 145
