import numpy as np
def normalize_quat(q: np.ndarray) -> np.ndarray:
    q = np.asarray(q, dtype=float)
    return q / np.linalg.norm(q)
def quat_mul(q1: np.ndarray, q2: np.ndarray) -> np.ndarray:
    w1, x1, y1, z1 = q1
    w2, x2, y2, z2 = q2
    return np.array([
        w1*w2 - x1*x2 - y1*y2 - z1*z2,
        w1*x2 + x1*w2 + y1*z2 - z1*y2,
        w1*y2 - x1*z2 + y1*w2 + z1*x2,
        w1*z2 + x1*y2 - y1*x2 + z1*w2
    ], dtype=float)
def euler_to_quat(roll: float, pitch: float, yaw: float) -> np.ndarray:
    cr = np.cos(roll/2); sr = np.sin(roll/2)
    cp = np.cos(pitch/2); sp = np.sin(pitch/2)
    cy = np.cos(yaw/2); sy = np.sin(yaw/2)
    w = cr*cp*cy + sr*sp*sy
    x = sr*cp*cy - cr*sp*sy
    y = cr*sp*cy + sr*cp*sy
    z = cr*cp*sy - sr*sp*cy
    return normalize_quat(np.array([w, x, y, z], dtype=float))
def quat_to_matrix(q: np.ndarray) -> np.ndarray:
    w, x, y, z = normalize_quat(q)
    return np.array([
        [1-2*(y*y+z*z), 2*(x*y - z*w), 2*(x*z + y*w), 0.0],
        [2*(x*y + z*w), 1-2*(x*x+z*z), 2*(y*z - x*w), 0.0],
        [2*(x*z - y*w), 2*(y*z + x*w), 1-2*(x*x+y*y), 0.0],
        [0.0, 0.0, 0.0, 1.0]
    ], dtype=float)
def compose_transform(translation=(0,0,0), rotation_quat=(1,0,0,0), scale=(1,1,1)) -> np.ndarray:
    T = np.eye(4, dtype=float)
    T[:3, 3] = np.asarray(translation, dtype=float)
    R = quat_to_matrix(np.asarray(rotation_quat, dtype=float))
    S = np.eye(4, dtype=float)
    sx, sy, sz = scale
    S[0,0], S[1,1], S[2,2] = sx, sy, sz
    return T @ R @ S
def invert_transform(M: np.ndarray) -> np.ndarray:
    R = M[:3,:3]; t = M[:3,3]
    R_inv = np.linalg.inv(R)
    Minv = np.eye(4, dtype=float)
    Minv[:3,:3] = R_inv
    Minv[:3,3] = -R_inv @ t
    return Minv
def apply_transform(M: np.ndarray, points: np.ndarray) -> np.ndarray:
    pts = np.asarray(points, dtype=float)
    ones = np.ones((pts.shape[0], 1), dtype=float)
    hom = np.hstack([pts, ones])
    out = hom @ M.T
    return out[:, :3]
