import os

WORD = "Defenestration"

def emit(text):
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")

emit(WORD)
print(WORD)

# Gate self-check: the whole entry is exactly one word.
assert len(WORD.split()) == 1
