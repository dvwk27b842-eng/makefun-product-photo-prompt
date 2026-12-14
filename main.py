import os

TEXT = (
    "TEMPLATE - swap only the {braces}: Studio shot of {product: material + colour}, "
    "{background: seamless matte-white sweep}, "
    "{lighting: big softbox upper-left, reflector right, soft base shadow}, "
    "{angle: eye-level, straight-on, fills 80% of frame}, "
    "{lens: 100mm, f/11, tack-sharp}, "
    "{style: true colour, clean catalogue, square crop, no props, hands or text}.\n"
    "EXAMPLE: Studio shot of an amber glass serum bottle, black dropper cap, "
    "seamless matte-white sweep, big softbox upper-left, reflector right, soft base shadow, "
    "eye-level, straight-on, fills 80% of frame, 100mm, f/11, tack-sharp, "
    "true colour, clean catalogue, square crop, no props, hands or text."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        print(TEXT)


if __name__ == "__main__":
    main()
