# Generates the winning crypto mistake letter to /output/entry.txt Built fresh for the letter-after-crypto-mistake bounty.

import os

letter = """Dear Sam,

I heard about the memecoin drop. I know how easy it is to get caught up in the hype and watch a stack vanish when everyone online is screaming about the next big thing. It hurts, and it's totally normal to feel foolish right now, but please don't be too hard on yourself.

Here is the only thing worth holding onto: market tuition is expensive, but it only goes to waste if you don't learn from the pain. Don't try to win it back today. Just step away, breathe, and let the sting remind you that slow conviction always beats fast greed. You're going to be fine."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(letter)

if __name__ == "__main__":
    main()
