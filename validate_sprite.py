"""Check the dimensions and alpha layout of the project's v2 PNG sprite."""
import argparse
from pathlib import Path

from PIL import Image

COUNTS = (6, 8, 8, 4, 5, 8, 6, 6, 6, 8, 8)
WIDTH, HEIGHT = 192, 208


def validate(path):
    if path.stat().st_size > 20 * 1024 * 1024:
        raise ValueError("文件超过 20 MiB")
    with Image.open(path) as im:
        if (im.format, im.mode, im.size) != ("PNG", "RGBA", (1536, 2288)):
            raise ValueError("需要 1536 × 2288 RGBA PNG")
        alpha = im.getchannel("A")
        if alpha.getextrema() != (0, 255):
            raise ValueError("需要透明背景和不透明内容")
        errors = []
        for row, count in enumerate(COUNTS):
            for col in range(8):
                box = col * WIDTH, row * HEIGHT, (col + 1) * WIDTH, (row + 1) * HEIGHT
                present = bool(alpha.crop(box).getbbox())
                if present != (col < count):
                    detail = "缺少动作" if col < count else "空格不透明"
                    errors.append(f"第 {row + 1} 行，第 {col + 1} 列：{detail}")
        if errors:
            raise ValueError("\n".join(errors))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path, nargs="?", default=Path("sprite-sheet.png"))
    args = parser.parse_args()
    try:
        validate(args.path)
    except (OSError, ValueError) as error:
        parser.exit(1, f"校验失败：{error}\n")
    print("校验通过：73 个动作格，15 个全透明空格。")


if __name__ == "__main__":
    main()
