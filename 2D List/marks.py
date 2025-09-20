import random

mainmarks = [random.randint(0, 100) for i in range(20)]

lowmarks = [m for m in mainmarks if m <= 30]
midmarks = [m for m in mainmarks if 31 <= m <= 69]
highmarks = [m for m in mainmarks if m >= 70]

seperator = "\n· · ────────────────────────────────────── ·✶· ────────────────────────────────────── · ·\n"

print(
    seperator,
    "All Marks:", mainmarks,
    seperator,
    "Marks <= 30:", lowmarks,
    seperator,
    "Marks 31-69:", midmarks,
    seperator,
    "Marks >= 70:", highmarks,
    seperator
)