"""Số liệu thật cho video Riemann (tính bằng mpmath/numpy, lưu đệm vào .cache/)."""
import os

import mpmath as mp
import numpy as np

CACHE = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".cache", "data.npz")
mp.mp.dps = 15


def _compute():
    d = {}
    d["zeros"] = np.array([float(mp.zetazero(k).imag) for k in range(1, 101)])
    # đường cong ζ(σ+it)
    ts = np.arange(0, 52.0001, 0.02)
    d["ts"] = ts
    for name, sg in [("c50", 0.5), ("c30", 0.3), ("c75", 0.75)]:
        d[name] = np.array([complex(mp.zeta(mp.mpc(sg, t))) for t in ts])
    d["Z"] = np.array([float(mp.siegelz(t)) for t in ts])
    d["theta"] = np.array([float(mp.siegeltheta(t)) for t in ts])
    # vòng quanh hình chữ nhật σ∈[-1,2], t∈[1,40], ngược chiều kim đồng hồ
    segs = [np.linspace(2 + 1j, 2 + 40j, 900), np.linspace(2 + 40j, -1 + 40j, 1600),
            np.linspace(-1 + 40j, -1 + 1j, 1600), np.linspace(-1 + 1j, 2 + 1j, 500)]
    path = np.concatenate(segs)
    d["rect_path"] = path
    d["rect_val"] = np.array([complex(mp.zeta(mp.mpc(z.real, z.imag))) for z in path])
    # ψ(x) chính xác và tổng từng sóng của công thức hiện
    N = 1_000_000
    lam = np.zeros(N + 1)
    sieve = np.ones(N + 1, bool)
    sieve[:2] = False
    for i in range(2, int(N ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = False
    primes = np.nonzero(sieve)[0]
    for p in primes:
        q = p
        while q <= N:
            lam[q] = np.log(p)
            q *= p
    psi = np.cumsum(lam)
    d["primes"] = primes[primes < 20000]
    xs = np.linspace(1.5, 50, 2400)
    d["wx"] = xs
    d["wpsi"] = psi[np.floor(xs).astype(int)]
    rho = 0.5 + 1j * d["zeros"]
    lx = np.log(xs)
    terms = np.array([-2 * np.real(np.exp(r * lx) / r) for r in rho])        # sóng của mỗi cặp không điểm
    base = xs - np.log(2 * np.pi) - 0.5 * np.log(1 - xs ** -2.0)
    d["wbase"] = base
    d["wterms"] = terms
    # (ψ(x) − x)/√x đến 10^6, lấy cực trị theo khối để giữ hình dạng
    X = np.arange(2, N + 1)
    e = (psi[2:] - X) / np.sqrt(X)
    B = 2000
    k = len(e) // B
    eb = e[:k * B].reshape(k, B)
    d["ex"] = X[:k * B].reshape(k, B)[:, 0]
    d["emin"], d["emax"] = eb.min(1), eb.max(1)
    # π(x) đến 10^4
    pi = np.cumsum(sieve[:10001])
    d["pi"] = pi
    lis = np.array([float(mp.li(x)) - float(mp.li(2)) if x >= 2 else 0 for x in range(10001)])
    d["li"] = lis
    return d


_D = None


def get():
    global _D
    if _D is None:
        if os.path.exists(CACHE):
            _D = dict(np.load(CACHE))
        else:
            _D = _compute()
            os.makedirs(os.path.dirname(CACHE), exist_ok=True)
            np.savez_compressed(CACHE, **_D)
    return _D


if __name__ == "__main__":
    D = get()
    wind = np.unwrap(np.angle(D["rect_val"]))
    print("số vòng quấn:", (wind[-1] - wind[0]) / (2 * np.pi))
    print("đổi dấu Z đến 50:", np.sum(np.diff(np.sign(D["Z"][D["ts"] > 1])) != 0))
    print("zeros:", D["zeros"][:10])
    print("|e| max:", np.abs(D["emin"]).max(), D["emax"].max())
