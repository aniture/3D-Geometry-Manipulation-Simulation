import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D  # noqa: F401
from geom3d.transform import compose_transform, euler_to_quat, apply_transform
from geom3d.mesh import cube_mesh
def plot_tris(ax, verts, faces):
    for f in faces:
        tri = verts[f]
        xs, ys, zs = tri[:,0], tri[:,1], tri[:,2]
        xs = np.append(xs, xs[0]); ys = np.append(ys, ys[0]); zs = np.append(zs, zs[0])
        ax.plot(xs, ys, zs, linewidth=0.8)
def main(frames=180):
    verts, faces = cube_mesh(1.0)
    fig = plt.figure()
    ax = fig.add_subplot(111, projection='3d')
    for i in range(frames):
        ax.cla()
        roll = 0.0
        pitch = np.deg2rad(i * 2.0)
        yaw = np.deg2rad(i * 1.0)
        q = euler_to_quat(roll, pitch, yaw)
        M = compose_transform(translation=[0,0,0], rotation_quat=q, scale=[1,1,1])
        v = apply_transform(M, verts)
        plot_tris(ax, v, faces)
        ax.set_xlim(-1.5, 1.5); ax.set_ylim(-1.5, 1.5); ax.set_zlim(-1.5, 1.5)
        ax.set_title("Rotating Cube (geom3d)")
        plt.pause(0.01)
    plt.show()
if __name__ == "__main__":
    main()
