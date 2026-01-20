from pathlib import Path
from transparent_background import Remover
from PIL import Image

RAW_DIR = Path(__file__).resolve().parents[1] / "assets" / "raw"
OUT_DIR = Path(__file__).resolve().parents[1] / "assets" / "processed_v2"
SUPPORTED = {".png", ".jpg", ".jpeg", ".webp"}


def remove_backgrounds() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    images = [p for p in RAW_DIR.iterdir() if p.suffix.lower() in SUPPORTED]

    if not images:
        print("No images found in assets/raw")
        return

    remover = Remover()

    for img_path in images:
        out_path = OUT_DIR / f"{img_path.stem}_transparent.png"
        img = Image.open(img_path).convert("RGBA")
        result = remover.process(img, type='rgba')
        result.save(out_path)
        print(f"Saved: {out_path}")


if __name__ == "__main__":
    remove_backgrounds()
