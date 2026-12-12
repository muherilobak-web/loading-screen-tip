# Loading Screen Tip — one fake-helpful survival hint for adult life,
# written exactly the way a game would whisper it while you wait.
import os
import stat

TIP = 'Tip: "We should get dinner soon" is not a plan; it\'s a loading screen stuck at 99% until someone risks picking a restaurant.'


def main() -> None:
    assert 1 <= len(TIP) <= 160, "tip must be 1..160 characters"
    assert len(TIP.split()) <= 25, "tip must be at most 25 words"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(
        os.getcwd(), "output"
    )
    os.makedirs(output_dir, exist_ok=True)

    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(TIP)
    os.chmod(entry_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
