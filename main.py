import os

# The bounty takes one line of 1 to 140 characters; fail loudly in the
# sandbox instead of handing in a line the gate would refuse.
MAX_CHARS = 140

ENTRY = "Sorry I'm late — I was stuck in traffic behind a self-driving car that kept politely letting everyone else go first."

def validate(text):
    text = text.strip()
    if not text:
        raise ValueError("entry must not be blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} cap")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if text[-1] not in ".!?":
        raise ValueError("entry must end with terminal punctuation")
    return text

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(validate(ENTRY))

if __name__ == "__main__":
    main()
