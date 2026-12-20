"""One line from a houseplant that has given up.

The grievance is specific: three dry weeks, and the owner still found
the energy to rotate the brown side away before guests arrived. The
plant is not asking for water any more; it is done performing being
alive for visitors. Deadpan, resigned, and aimed at anyone who has
ever tidied a dying plant instead of watering it.
"""
import os

ENTRY = "Three weeks, no water — but you did turn my brown side to the wall before the guests came. I'm done performing."
assert 1 <= len(ENTRY) <= 160, len(ENTRY)

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
