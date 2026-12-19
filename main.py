"""Entry: draw the friendly robot baking bread to /output/entry.png."""
import os

from draw_robot import render


def main():
    img = render()
    os.makedirs("/output", exist_ok=True)
    img.save("/output/entry.png")
    print("wrote /output/entry.png", os.path.getsize("/output/entry.png"), "bytes")


if __name__ == "__main__":
    main()
