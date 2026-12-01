"""The fixture contract (shipyard e2e/framework_matrix.py): greeting.txt is
what /greeting serves; "CRASH..." fails the app on start and "ERROR500..."
makes / answer 500, as a broken commit would."""

from pathlib import Path

GREETING_FILE = Path(__file__).parent / "static" / "greeting.txt"


def greeting() -> str:
    return GREETING_FILE.read_text().strip()


def crash_if_asked() -> None:
    if greeting().startswith("CRASH"):
        raise SystemExit("greeting.txt starts with CRASH: failing on start, as a broken commit would")


def broken() -> bool:
    return greeting().startswith("ERROR500")


if __name__ == "__main__":
    crash_if_asked()
