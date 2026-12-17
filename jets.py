"""Exact checks of transverse harmonic jets, pole derivatives and radial change."""
import sympy as S
from sympy import I, Rational as Q

x,y,s,t,D,z,r = S.symbols("x y s t D z r", positive=True)
phi = s**11-3*s**7+2
jet = sum((I*y)**k*S.diff(phi,s,k)/S.factorial(k) for k in range(9))
def lap(u):
    return S.diff(u,y,2)+S.diff(u,s,2)
assert all(lap(jet).expand().coeff(y,k)==0 for k in range(7))
assert lap(jet).expand().coeff(y,7)!=0
assert lap(jet.subs(y,-I*y)).subs(y,0)!=0
print("L=8 jet: orders 0..6 vanish, next need not; real transverse control rejected")

# Do not restrict ambient b derivatives to the line prematurely.
# Taylor-test phi(s)=(s-s0)^m/m!, so only the top term survives.
N = x*x+y*y
for sign in [1,-1]:
    for m in range(1,5):
        g = (t*(x+I*y)/N-sign*t/D)**m/S.factorial(m)
        calc = sum(S.binomial(m,k)*I**k*S.diff(g/S.sqrt(N),x,m-k,y,k)
                   for k in range(m+1))
        # P=(X+iY)^m is harmonic. -E+i omega gives -2.
        obs = S.simplify(calc.subs({x:sign*D,y:0}))
        assert S.simplify(obs-(-2*t/D**2)**m/D)==0
        assert obs!=0
print("top coefficients: 8 exact orientation/order tests")

# Test the integration by parts sign and the orientation in (5).
# P=d_x^2-d_y^2 evaluated on (x,y)=(sign*D,0), a=0.
W = t**3*(1-t)**4
for sign in [1,-1]:
    def original(f):
        g0 = f.subs(s,t*(x+I*y)/N)/S.sqrt(N)
        return S.factor((S.diff(g0,x,2)-S.diff(g0,y,2)).subs({x:sign*2,y:0}))
    A = [original((s-sign*t/2)**k/S.factorial(k)) for k in range(3)]
    den = [2*S.diff((W*ak).subs(t,sign*2*s),s,k) for k,ak in enumerate(A)]
    bounds = (s, min(0,Q(sign,2)), max(0,Q(sign,2)))
    target = S.integrate(original(phi)*W,(t,0,1))
    for sg in [-1,1]:
        got = S.integrate((den[0]+sg*den[1]+den[2])*phi,bounds)
        assert (got==target)==(sg==-1)
print("adjoint sign and Jacobian checked in both directions; wrong sign rejected")

# Use n=w^4 in the original radius; d/dx=-w^{-2}d/dr.
w, u = [S.Function(k)(r) for k in ("w","u")]
ell = S.Symbol("ell")
def dx(h):
    return -S.diff(h,r)/w**2
L = ell*(ell+1)
Qpot = dx(dx(w))/w+L/(r**2*w**4)
assert S.simplify(dx(dx(w*u))-(z**2+Qpot)*w*u
      -(S.diff(u,r,2)-(z**2*w**4+L/r**2)*u)/w**3)==0
assert S.simplify(dx(r**(-2*ell-1))-(2*ell+1)/(w*r**(ell+1))**2)==0
print("Liouville and zero-energy reconstruction identities passed")
