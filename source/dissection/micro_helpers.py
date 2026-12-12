"""Small geometry helpers shared by the drawn magnified models (closed meshes, any units)."""
import numpy as np

class M:
    def __init__(s): s.V = []; s.F = []
    def add(s, V, F): o = len(s.V); s.V += [list(map(float, v)) for v in V]; s.F += [int(i) + o for i in F]
    def out(s, k): return {'v': (np.array(s.V) * k).round(9).ravel().tolist(), 't': s.F}

def tube(P, r, sides=8):
    P = np.asarray(P, float); n = len(P); T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True)
    a = np.array([0, 1.0, 0]) if abs(T[0][1]) < 0.9 else np.array([1.0, 0, 0]); N = np.cross(T[0], a); N /= np.linalg.norm(N); V, F = [], []
    rr = np.broadcast_to(np.asarray(r, float), (n,))
    for i in range(n):
        if i: N = N - T[i] * np.dot(N, T[i]); N /= np.linalg.norm(N)
        B = np.cross(T[i], N)
        for k in range(sides): ang = 2 * np.pi * k / sides; V.append(P[i] + rr[i] * (np.cos(ang) * N + np.sin(ang) * B))
    for i in range(n - 1):
        for k in range(sides): x, y = i * sides + k, i * sides + (k + 1) % sides; F += [x, x + sides, y, y, x + sides, y + sides]
    c0 = len(V); V.append(P[0]); c1 = len(V); V.append(P[-1]); e = (n - 1) * sides
    for k in range(sides): F += [c0, (k + 1) % sides, k, c1, e + k, e + (k + 1) % sides]
    return np.array(V), F

def ell(c, r, nu=10, nv=14, axis=None):
    V = []
    for i in range(nu + 1):
        th = np.pi * i / nu
        for k in range(nv): ph = 2 * np.pi * k / nv; V.append([r[0] * np.sin(th) * np.cos(ph), r[1] * np.cos(th), r[2] * np.sin(th) * np.sin(ph)])
    V = np.array(V)
    if axis is not None:   # rotate the ellipsoid's y axis onto 'axis'
        a = np.asarray(axis, float); a /= np.linalg.norm(a); y = np.array([0, 1.0, 0]); v = np.cross(y, a); s = np.linalg.norm(v); c_ = np.dot(y, a)
        if s > 1e-8:
            K = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]]); R = np.eye(3) + K + K @ K * ((1 - c_) / s ** 2); V = V @ R.T
        elif c_ < 0: V = -V
    V = V + np.asarray(c, float); F = []
    for i in range(nu):
        for k in range(nv): a_, b_ = i * nv + k, i * nv + (k + 1) % nv; F += [a_, b_, a_ + nv, b_, b_ + nv, a_ + nv]
    return V, F

def prism(poly, y0, y1):
    """vertical prism over a 2D polygon (x, z), closed"""
    poly = np.asarray(poly, float); m = len(poly)
    V = [[x, y0, z] for x, z in poly] + [[x, y1, z] for x, z in poly]; F = []
    for k in range(m):
        a, b = k, (k + 1) % m; F += [a, b, a + m, b, b + m, a + m]
    c0 = len(V); V.append([*[poly[:, 0].mean()], y0, poly[:, 1].mean()]); c1 = len(V); V.append([poly[:, 0].mean(), y1, poly[:, 1].mean()])
    for k in range(m): F += [c0, (k + 1) % m, k, c1, m + k, m + (k + 1) % m]
    return np.array(V), F
