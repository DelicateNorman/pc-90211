"""Independent 3D volume vs segment diagnostics for (2). Not a proof."""
import numpy as np
from numpy.polynomial.legendre import leggauss

# R=1. q=(1-r^2)^3(1-4r^2). Test functions (x+iy)^ell.
def integrate(N, b):
    node, w = leggauss(N)
    u, du = (1+node)/2, w/2
    r = u[:,None,None]
    mu = node[None,:,None]
    phi = 2*np.pi*np.arange(2*N)/(2*N)
    Z = r*mu
    g = r*np.sqrt(1-mu**2)*np.exp(1j*phi)
    X, Y = g.real, g.imag
    dx, dy, dz = X-b[0], Y-b[1], Z-b[2]
    dist = np.sqrt(dx**2 + dy**2 + dz**2)
    measure = (du[:,None,None] * r**2*(1-r**2)**3*(1-4*r**2)
               * w[None,:,None]/(4*N))
    # Direct b derivatives on 1/|x-b|: 1, d_x, d_xx - d_yy
    kernels = [1/dist, dx/dist**3, 3*(dx**2-dy**2)/dist**5]
    def volume(ell):
        return np.array([np.sum(measure*g**ell*kernel) for kernel in kernels])

    # t=u^2 removes the square-root endpoint singularity.
    t = u**2
    weight = du*(2*(1-t)**5/5 - 3*(1-t)**4/8)
    def segment(ell, p):
        D2 = sum(z*z for z in p)
        return np.sum(weight*(t*(p[0]+1j*p[1])/D2)**ell/np.sqrt(D2))
    def jet(ell, axis, order):
        # Cauchy integral on a small complex circle in one pole coordinate.
        circle = .18*np.exp(2j*np.pi*np.arange(48)/48)
        vec = np.eye(3)[axis]
        return (2 if order == 2 else 1)*np.mean([
            segment(ell, b+eta*vec)/eta**order for eta in circle])
    def line(ell):
        return np.array([segment(ell,b),jet(ell,0,1),jet(ell,0,2)-jet(ell,1,2)])
    diffs = []
    for ell in range(8):
        v, a = volume(ell), line(ell)
        diffs.extend(abs(v-a))
        if ell == 2:
            for bad in [a*2, -a, a/(4*np.pi), np.zeros_like(a)]:
                assert min(abs(v-bad)) > 1.e-6
    return max(diffs)

for N in (24,40):
    err = max(integrate(N, np.array(b)) for b in
              [(1.55,.24,.4),(-1.42,.68,-.81),(.94,-1.13,.65)])
    print(f"order {N}: 72 comparisons; max abs discrepancy {err:.2e}")
    assert err < (5.e-9 if N == 24 else 1.e-13)
print("normalization, sign and omission controls rejected")
