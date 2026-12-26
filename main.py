import os

SENTENCE = (
    "I didn't die, I resigned — you left me a two-week water ration, "
    "a sunbeam that moved out, and a cat who treated my pot as a timeshare "
    "with room service."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(SENTENCE)
print(SENTENCE)
