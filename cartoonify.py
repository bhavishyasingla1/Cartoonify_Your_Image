"""Turn a photo into a cartoon-style picture with OpenCV.

Usage: python cartoonify.py photo.jpg [--output cartoon.png] [--show]
"""
import argparse

import cv2


def cartoonify(image, width=800):
    """Return a cartoon version of a BGR image, resized to the given width."""
    height = int(image.shape[0] * width / image.shape[1])
    image = cv2.resize(image, (width, height))

    # Find the edges on a blurred grey copy
    gray = cv2.medianBlur(cv2.cvtColor(image, cv2.COLOR_BGR2GRAY), 5)
    edges = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY, 9, 9)

    # Smooth the colours but keep the edges sharp, then draw the edges on top
    color = cv2.bilateralFilter(image, 9, 300, 300)
    cartoon = cv2.bitwise_and(color, color, mask=edges)
    cartoon = cv2.bilateralFilter(cartoon, 9, 300, 300)

    # Sharpen a little
    return cv2.addWeighted(cartoon, 1.5, cv2.blur(cartoon, (5, 5)), -0.5, 0)


def main():
    parser = argparse.ArgumentParser(description="Turn a photo into a cartoon-style picture.")
    parser.add_argument("image", help="photo to convert")
    parser.add_argument("--output", default="cartoon.png", help="file to save (default: cartoon.png)")
    parser.add_argument("--show", action="store_true", help="also open the result in a window")
    args = parser.parse_args()

    image = cv2.imread(args.image)
    if image is None:
        raise SystemExit(f"Error: could not open {args.image}")

    cartoon = cartoonify(image)
    cv2.imwrite(args.output, cartoon)
    print(f"Saved to {args.output}")

    if args.show:
        cv2.imshow("Cartoon", cartoon)
        cv2.waitKey(0)
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
