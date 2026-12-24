"""Plain-English wording shared by both apps."""
import pandas as pd
from visual_analysis import meta, similar

PAGE = 30
MOOD = {"POSITIVE": "🟢 Positive (pleasant)", "NEUTRAL": "⚪ Neutral (calm)",
        "NEGATIVE": "🟣 Negative (unpleasant)"}
ORDERS = {"Similar ones next to each other": "similarity",
          "Shuffled": "random", "Same order as the data file": "original"}
DATA = {"All measurements": "all", "Only brain-wave frequencies": "fft",
        "Everything except frequencies": "non_fft"}
INTRO = """
**What is this?** Each small picture is one short brain-wave (EEG) recording, turned from numbers into colours.
The coloured frame shows the feeling it was labelled with: 🟢 Positive  ⚪ Neutral  🟣 Negative

**Inside a picture:** 🟥 higher than average  ⬜ about average  🟦 lower than average.
It is a chart of numbers, not a photo of the brain.

**Try it:** pick a recording, then see which others look most like it.
"""

def result(sel, rep):
    top, s = similar(sel, rep, 5)
    same = int((meta.label.to_numpy()[top] == meta.label[sel]).sum())
    text = (f"### You picked {meta.id[sel]}: {MOOD[meta.label[sel]]}\n"
            f"**{same} of its 5 closest matches have the same feeling.**")
    table = pd.DataFrame({"Recording": meta.id.to_numpy()[top],
                          "Feeling": [MOOD[x] for x in meta.label.to_numpy()[top]],
                          "Similarity (100 = same pattern)": (s * 100).round().astype(int)})
    return top, text, table
