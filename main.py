import os

LINE = (
    "Annual review: the 'water Fridays' sticky note you taped to my pot "
    "in June is still there in October, older than any leaf I kept this "
    "year and the only one of us who never missed a Friday."
)


def write_entry():
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(env_dir)
    targets.append("/output")
    targets.append(os.path.join(".", "output"))
    for folder in targets:
        try:
            os.makedirs(folder, exist_ok=True)
            with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
                fh.write(LINE)
        except OSError:
            pass


if __name__ == "__main__":
    write_entry()
