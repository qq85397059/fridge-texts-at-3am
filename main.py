"""The Fridge Texts at 3AM — writes the entry line to /output/entry.txt."""
import os

LINE = (
    "you up? it's 3am, you're staring into me again, and the tuesday "
    "chicken just asked if it lives here now. evict it."
)


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") or os.access("/", os.W_OK) else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
