"""Task C material-sentiment lexicon and sentence scoring, shared by
analysis/review_sentiment.py (the model) and analysis/eda.py (chart D5).
Importing it has no side effects. Plan: docs/feature-plan.md, Task C.
"""
import re

import numpy as np

MAX_REVIEWS = 20       # per product, first ones in file order (feature-plan.md)
MIN_POLAR = 3          # polar material sentences a product needs for a target

# Word lists (the one place they live; see feature-plan.md)

FABRIC = """fabric fabrics material materials cotton polyester poly spandex elastane
lycra nylon rayon viscose modal wool merino cashmere linen silk satin leather suede
denim fleece knit lining acrylic bamboo jersey chiffon mesh textile cloth""".split()
# Feel words that are about fabric on their own.
FEEL = """soft softer softest scratchy itchy itch see-through sheer stretchy breathable
pilling pilled pills silky cozy shrank shrunk shrinks faded fades""".split()
# Not in FEEL: thin thick flimsy smooth rough lightweight sturdy wrinkled static
# stiff. They also describe other things ("thin wrists", "thick socks", "sturdy
# ankle", false positives printed by the first run), so they only count in a
# sentence that already names a fabric word. They still score polarity.
POSITIVE = """soft softer softest smooth silky breathable comfortable comfy cozy durable
sturdy nice great love loved lovely good excellent perfect beautiful thick warm
lightweight stretchy happy""".split()
NEGATIVE = """scratchy itchy itch thin flimsy rough stiff cheap cheaply pilling pilled pills
shrank shrunk shrinks faded fades see-through poor bad terrible awful horrible hate
disappointed disappointing unhappy sweaty static wrinkled wrinkles tore ripped holes unraveled
snagged smells falls-apart fell-apart""".split()
NEGATORS = {"not", "no", "never", "isn't", "wasn't", "doesn't", "don't", "didn't",
            "aren't", "weren't", "nothing", "hardly", "isnt", "wasnt", "doesnt", "dont", "didnt"}

MATERIAL_WORD = re.compile(r"\b(?:" + "|".join(map(re.escape, FABRIC + FEEL)) + r")\b")
PHRASES = [(re.compile(r"\bsee[ -]?thru\b|\bsee through\b"), "see-through"),
           (re.compile(r"\b(falls?|fell) apart\b"), r"\1-apart")]
TOKEN = re.compile(r"[a-z]+(?:[-'][a-z]+)*")
SENTENCE_SPLIT = r"(?<=[.!?])\s+|<br\s*/?>|\n"
POS_SET, NEG_SET = set(POSITIVE), set(NEGATIVE)


def normalize(sentence: str) -> str:
    sentence = sentence.lower()
    for pattern, replacement in PHRASES:
        sentence = pattern.sub(replacement, sentence)
    return sentence


def polarity(sentence: str) -> int:
    """+1 / -1 / 0 for a normalized sentence. A negator within the three
    tokens before a term flips it ("not soft" counts as negative)."""
    tokens = TOKEN.findall(sentence)
    score = 0
    for i, token in enumerate(tokens):
        sign = (token in POS_SET) - (token in NEG_SET)
        if sign and NEGATORS.intersection(tokens[max(0, i - 3):i]):
            sign = -sign
        score += sign
    return int(np.sign(score))


# Self-check of the lexicon on hand-written sentences (runs on import, as before)

assert polarity(normalize("So soft and comfy")) == 1
assert polarity(normalize("The fabric is scratchy and thin")) == -1
assert polarity(normalize("The material is not soft at all")) == -1
assert polarity(normalize("Not itchy like other sweaters")) == 1
assert polarity(normalize("It is see through")) == -1
assert polarity(normalize("Fell apart after one wash")) == -1
assert MATERIAL_WORD.search(normalize("The cotton is nice"))
assert not MATERIAL_WORD.search(normalize("Arrived late and too small"))
assert not MATERIAL_WORD.search(normalize("Fortunately my wrists are thin"))
assert polarity(normalize("Not happy with the material")) == -1
