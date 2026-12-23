import os
from pathlib import Path


def main():
    here = Path(__file__).resolve().parent
    data = (here / "entry.jpg").read_bytes()
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.png").write_bytes(data)
    (out / "entry.jpg").write_bytes(data)


if __name__ == "__main__":
    main()
