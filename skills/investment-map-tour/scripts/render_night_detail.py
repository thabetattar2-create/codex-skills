"""Rebuild the Hama tour's western night plate from its two source images."""
import argparse
import json
from pathlib import Path

import cv2 as cv
import numpy as np


def read_image(path, mode):
    image = cv.imdecode(np.fromfile(path, np.uint8), mode)
    if image is None:
        raise ValueError(f"Could not decode image: {path}")
    return image


def compose(day, night, registration):
    ref_w, ref_h = registration["reference_wh"]
    native_h, native_w = day.shape
    if [native_w, native_h] != registration["native_wh"]:
        raise ValueError("The daylight plate does not match the native size in the registration.")
    matrix = np.asarray(registration["H"], np.float64)
    aligned = cv.resize(night, (ref_w, ref_h), interpolation=cv.INTER_CUBIC)
    aligned = cv.warpPerspective(aligned, matrix, (ref_w, ref_h), borderMode=cv.BORDER_REPLICATE)
    light = aligned.astype(np.float32)
    light *= np.float64(registration["gain"])
    diffuse = cv.GaussianBlur(light, (0, 0), 1.2)
    light = diffuse + .68 * (light - diffuse)

    luminance = day.astype(np.float32)
    sigma = max(1, 2.05 * native_w / ref_w)
    detail = np.clip(.22 * (luminance - cv.GaussianBlur(luminance, (0, 0), sigma)), -14, 17)
    result = np.empty((native_h, native_w, 3), np.uint8)
    for channel in range(3):
        enlarged = cv.resize(light[:, :, channel], (native_w, native_h), interpolation=cv.INTER_CUBIC)
        result[:, :, channel] = np.rint(np.clip(enlarged + detail, 0, 255)).astype(np.uint8)

    values = np.arange(256, dtype=np.float32)
    midtone = np.minimum(1, (values / 26) ** 2) * np.exp(-((values - 49) / 40) ** 2)
    lut = np.stack([np.clip(np.rint(values + strength * midtone), 0, 255)
                    for strength in (1.5, 5, 8)], axis=1).astype(np.uint8).reshape(256, 1, 3)
    return cv.LUT(result, lut)


def main():
    sample = Path(__file__).resolve().parents[1] / "references" / "west-plate"
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="Output .png or .jpg")
    parser.add_argument("--day", type=Path, default=sample / "day.jpg")
    parser.add_argument("--night", type=Path, default=sample / "night.png")
    parser.add_argument("--registration", type=Path, default=sample / "registration.json",
                        help="Measured transform, calibrated exposure and both reference dimensions")
    args = parser.parse_args()
    extension = args.output.suffix.lower()
    if extension not in (".png", ".jpg", ".jpeg"):
        parser.error("Choose a .jpg or .png output.")
    if args.output.resolve() in (args.day.resolve(), args.night.resolve()):
        parser.error("Choose an output separate from the two inputs.")
    calibration = json.loads(args.registration.read_text(encoding="utf-8-sig"))
    output = compose(read_image(args.day, cv.IMREAD_GRAYSCALE),
                     read_image(args.night, cv.IMREAD_COLOR), calibration)
    ok, encoded = cv.imencode(extension, output, [cv.IMWRITE_JPEG_QUALITY, 96]
                              if extension != ".png" else [])
    if not ok:
        raise RuntimeError("Could not encode the result.")
    encoded.tofile(args.output)
    print(f"{args.output} ({output.shape[1]} x {output.shape[0]})")


if __name__ == "__main__":
    main()
