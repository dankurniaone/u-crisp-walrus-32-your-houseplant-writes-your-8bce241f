import os

LINE = (
    "Rating: 1/5. Hid me behind the TV for 19 days so guests could "
    "'see the good plant,' watered the plastic one twice and praised "
    "its 'new growth'; HR approved my transfer to your mother."
)


def write_to(path):
    try:
        directory = os.path.dirname(path)
        if directory:
            os.makedirs(directory, exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except Exception:
        pass


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        write_to(os.path.join(output_dir, "entry.txt"))
    write_to("/output/entry.txt")
    write_to(os.path.join(".", "output", "entry.txt"))


if __name__ == "__main__":
    main()
