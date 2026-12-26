import os

TEXT = (
    "Mayo 2 sourdough slices edge to edge, press a pinch of Parmesan "
    "into the outside, fill with grated cheddar and Gruyère, cover in "
    "a dry pan on low 3 minutes a side till gold, rest 1 minute, slice."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(TEXT)
    except OSError:
        print(TEXT)


if __name__ == "__main__":
    main()
