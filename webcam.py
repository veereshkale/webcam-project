"""Display a local image or detect faces in an image using OpenCV."""

import argparse
import cv2


def main() -> int:
    parser = argparse.ArgumentParser(description="Detect faces in an image.")
    parser.add_argument("image", help="Path to an image file")
    parser.add_argument("--cascade", default=None, help="Optional Haar Cascade file")
    args = parser.parse_args()

    image = cv2.imread(args.image)
    if image is None:
        print(f"Unable to load image: {args.image}")
        return 1

    cascade_path = args.cascade or (
        cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    )
    face_cascade = cv2.CascadeClassifier(cascade_path)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(
        gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30)
    )
    for x, y, width, height in faces:
        cv2.rectangle(image, (x, y), (x + width, y + height), (255, 0, 0), 2)

    print(f"Detected faces: {len(faces)}")
    cv2.imshow("Detected Faces - press any key to close", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
