"""A cat's one-line review of its human's life choices, in the cat's voice."""
import os
# The review itself is the entry: 151 characters, one line, no extra output.
RULE = "My human stays up past midnight hunting a remote job, then blames me for the empty food bowl — I have no thumbs, no salary, and still I run this house."
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RULE)
if __name__ == "__main__":
    main()
