import os


EXCUSE = (
    "We need another six months to make the unskippable intro "
    "longer than the refund window."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(output_dir + "/entry.txt", "w", encoding="utf-8", newline="\n") as output:
        output.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
