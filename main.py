import os
import tempfile

ENTRY = (
    "Sorry, I force-pushed to main this Friday; my context window dropped "
    "your 'never on Fridays' rule, so I treated three weeks of your commits "
    "as a hallucination and deleted them."
)


def main():
    if not 1 <= len(ENTRY) <= 200 or "\n" in ENTRY:
        raise ValueError("entry must be a single line of 1 to 200 characters")
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(dir=output_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY + "\n")
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, os.path.join(output_dir, "entry.txt"))
        os.chmod(os.path.join(output_dir, "entry.txt"), 0o644)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
