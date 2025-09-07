import numpy as np
from .transform import apply_transform
def cube_mesh(size: float = 1.0):
    s = size / 2.0
    verts = np.array([
        [-s,-s,-s],[ s,-s,-s],[ s, s,-s],[-s, s,-s],
        [-s,-s, s],[ s,-s, s],[ s, s, s],[-s, s, s]
    ], dtype=float)
    faces = np.array([
        [0,1,2],[0,2,3],
        [4,5,6],[4,6,7],
        [0,1,5],[0,5,4],
        [2,3,7],[2,7,6],
        [1,2,6],[1,6,5],
        [3,0,4],[3,4,7]
    ], dtype=int)
    return verts, faces
def aabb(verts: np.ndarray):
    v = np.asarray(verts, dtype=float)
    return v.min(axis=0), v.max(axis=0)
def transform_mesh(M: np.ndarray, verts: np.ndarray):
    return apply_transform(M, verts)
