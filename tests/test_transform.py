import numpy as np
from geom3d.transform import compose_transform, invert_transform, apply_transform, euler_to_quat
def test_compose_and_invert_identity():
    q = euler_to_quat(0,0,0)
    M = compose_transform(translation=[0,0,0], rotation_quat=q, scale=[1,1,1])
    Minv = invert_transform(M)
    I = M @ Minv
    assert np.allclose(I, np.eye(4), atol=1e-7)
def test_apply_translation():
    M = compose_transform(translation=[1,2,3])
    pts = np.array([[0,0,0],[1,0,0]], dtype=float)
    out = apply_transform(M, pts)
    assert np.allclose(out[0], [1,2,3])
    assert np.allclose(out[1], [2,2,3])
