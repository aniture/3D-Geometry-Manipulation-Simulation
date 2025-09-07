import numpy as np
from .transform import normalize_quat
def lerp(a: np.ndarray, b: np.ndarray, t: float) -> np.ndarray:
    return (1.0 - t) * np.asarray(a, dtype=float) + t * np.asarray(b, dtype=float)
def slerp(q1: np.ndarray, q2: np.ndarray, t: float) -> np.ndarray:
    q1 = normalize_quat(q1); q2 = normalize_quat(q2)
    dot = np.dot(q1, q2)
    if dot < 0.0:
        q2 = -q2; dot = -dot
    dot = np.clip(dot, -1.0, 1.0)
    if dot > 0.9995:
        return normalize_quat(lerp(q1, q2, t))
    theta_0 = np.arccos(dot); theta = theta_0 * t
    q3 = (q2 - q1 * dot); q3 = q3 / np.linalg.norm(q3)
    return np.cos(theta) * q1 + np.sin(theta) * q3
