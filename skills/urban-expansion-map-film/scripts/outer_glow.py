"""A brief outward perimeter pulse for registered map animation (NumPy + OpenCV).

Use prepare(contour_xy) once per area. Render the base map and polygon for time t,
then call apply(frame_bgr, field, seconds_after_closure,
                 scale=map_to_screen_pixels, top_left=(view_x, view_y)).
For fixed screen coordinates use scale=1 and top_left=(0, 0).
Draw lettering and dimension lines afterwards. Input is a simple exterior ring.
"""
from dataclasses import dataclass

import cv2
import numpy as np


@dataclass
class Field:
    origin: np.ndarray
    distance: np.ndarray


def prepare(contour_xy, margin=100):
    """Create a map-coordinate distance field around one closed exterior outline.

    Use a margin at least as wide as the visible pulse at the smallest zoom.
    margin and contour coordinates are in registered base-map pixels.
    """
    contour = np.asarray(contour_xy, dtype=np.float32)
    if contour.ndim != 2 or contour.shape[1] != 2 or len(contour) < 3:
        raise ValueError("Expected an Nx2 exterior outline with at least three points")
    if not np.isfinite(contour).all() or cv2.contourArea(contour) == 0 or margin <= 0:
        raise ValueError("Expected a finite nondegenerate outline and a positive margin")
    low = np.floor(contour.min(axis=0) - margin)
    width, height = np.ceil(contour.max(axis=0) + margin - low).astype(int) + 1
    exterior = np.full((height, width), 255, np.uint8)
    boundary = np.rint((contour - low) * 16).astype(np.int32)
    cv2.fillPoly(exterior, [boundary], 0, shift=4)
    distances = cv2.distanceTransform(exterior, cv2.DIST_L2, cv2.DIST_MASK_PRECISE)
    return Field(low, distances)


def _smooth(value):
    x = min(1., max(0., value))
    return x*x*(3.-2.*x)


def apply(frame_bgr, field, elapsed, *, scale=1., top_left=(0., 0.),
          duration=2/3, style_scale=None):
    """Screen-blend one outward light crest, in place, from outline closure.

    style_scale defaults to image height / 1080. Set it explicitly for a detail
    cropped out of a larger frame. A fresh base frame is expected at each t.
    """
    if duration <= 0 or scale <= 0:
        raise ValueError("Duration and map-to-screen scale must be positive")
    if elapsed <= 0 or elapsed >= duration:
        return
    if frame_bgr.dtype != np.uint8 or frame_bgr.ndim != 3 or frame_bgr.shape[2] != 3:
        raise ValueError("Expected an 8-bit BGR frame")
    height, width = frame_bgr.shape[:2]
    style = height/1080 if style_scale is None else style_scale
    if style <= 0:
        raise ValueError("Style scale must be positive")
    origin = (field.origin - np.asarray(top_left)) * scale
    x0, y0 = np.maximum(0, np.floor(origin).astype(int))
    x1, y1 = np.minimum([width, height],
                        np.ceil(origin + np.array(field.distance.shape[::-1]) * scale).astype(int))
    if x0 >= x1 or y0 >= y1:
        return
    transform = np.float32([[scale, 0, origin[0] - x0],
                            [0, scale, origin[1] - y0]])
    distance = cv2.warpAffine(field.distance, transform, (x1-x0, y1-y0),
                              flags=cv2.INTER_LINEAR, borderValue=100000.)
    distance *= scale / style
    phase = elapsed / duration
    amplitude = _smooth(phase/.105) * (1.-_smooth((phase-.18)/.82))**1.3
    radius = 1.8 + 20.*(1.-(1.-phase)**1.9)
    crest = np.exp(-.5*((distance-radius)/(1.15+phase*1.8))**2)
    halo = np.exp(-distance/(4.8+phase*6.6))
    intensity = amplitude*(.90*crest+.52*halo)*np.clip(distance/1.1, 0, 1)
    light = np.rint(np.minimum(255, intensity[..., None]*[47, 131, 198])).astype(np.uint8)
    ground = frame_bgr[y0:y1, x0:x1]
    dark = cv2.multiply(cv2.bitwise_not(ground), cv2.bitwise_not(light), scale=1/255.)
    cv2.bitwise_not(dark, dst=ground)
