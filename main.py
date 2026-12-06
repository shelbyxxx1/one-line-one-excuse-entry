import os


INTRO = "We need another six months to make the unskippable intro "
PUNCHLINE = "longer than the refund window."
EXCUSE = INTRO + PUNCHLINE


def render():
    return EXCUSE


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as output:
        output.write(render() + "\n")


if __name__ == "__main__":
    main()
