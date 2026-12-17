---
title: "A single passive trace separates finite configurations of radial inclusions"
author: "Xinglang Zhang and Zhiqing Cui"
date: "Physics Commons PC-90211 · partial result"
---

# Result

Use the problem's wave equation $n u_{tt}-\Delta u=0$ in $\mathbb R^3$, $n=c^{-2}$, initial data $(f,0)$, and the trace for all positive times on the unit sphere. The speed is smooth, strictly positive, and one off a compact subset of the open unit ball $B$. Allow arbitrary nonzero real $f\in C_c^\infty(B)$, different in the two experiments.

A **configuration** is
$$
 n_j(x)=1+\sum_{a\in A_j}q_{j,a}(|x-a|).
$$
Each list is finite (possibly empty); the radial summands are nonzero, smooth as functions on space and supported in closed balls compactly inside $B$. Use their actual outer support radii $R_{j,a}$. The closed balls **in each list** are pairwise disjoint. We impose no separation between lists.

**Theorem 1.** If each profile is real analytic for $0<r<R_{j,a}$, equal measurements force identical lists of centers and profiles and identical pressures. Neither the radii nor even the number of balls are prescribed. Collinear centers, sign changes and zero weighted source mass are allowed. Analyticity at the outer surface is not required.

Our proof needs no ray assumption, so applies in particular to the nontrapping subclass in the question. This does not settle arbitrary smooth speeds. We give additional conclusions for merely smooth profiles below.

# One free field and the first multipoles

**Transmission fields.** We recall the low-frequency part of the argument in [P]. Write $G_z$ for convolution by $e^{-z|x|}/(4\pi|x|)$ and omit $j$ temporarily. For real $z>0$,
$$
 U(z)=z^{-1}\int_0^\infty e^{-zt}u(t)\,dt
     =G_z(n f-z^2(n-1)U(z)).
$$
Indeed energy bounds the gradient and time derivative in $L^2$, so the $L^2$ norm grows at most linearly, and the Laplace equation $(-\Delta+z^2 n)U=n f$ gives the formula by free inversion. On $L^2(B)$ the restricted kernels are entire in Hilbert-Schmidt norm by local square integrability and the exponential series. The left operator after rearrangement is the identity at zero. Inverting near zero and using the formula on all bounded sets gives a holomorphic germ (also in all local smooth norms by elliptic regularity).

Equal traces imply equal $U_j$ outside $B$ by exterior Dirichlet uniqueness at positive $z$ and then continuation. Thus
$$
 W_j=U_j(z)-U_j(-z),\qquad (-\Delta+z^2 n_j)W_j=0
$$
agree there. Each is a nonzero germ. Otherwise for small $\tau>0$ the common value of $U(i\tau)$ and $U(-i\tau)$ for that model is both incoming and outgoing, hence zero outside by the independent spherical Hankel solutions in each angular channel. This gives exterior zero as a germ.

To see why this forces $f=0$, for small positive $z$ the interior solution is $(A+z^2)^{-1}f$ for the positive self-adjoint Dirichlet operator $A=-n^{-1}\Delta$ on $L^2(B,n\,dx)$ and has zero normal derivative. This *interior* resolvent is meromorphic in $-z^2$ with values in the operator domain by compact resolvent and the spectral theorem. Taking normal traces and then residues gives zero normal data for every eigenprojection of $f$. Each projection has zero Dirichlet data too, hence vanishes by zero extension and elliptic unique continuation. Completeness proves the assertion. This also gives source uniqueness by subtraction at known speed.

**Decomposition.** Write $q_a$ also for the translated summand. With the model index still implicit,
$$
 W=E+\sum_a H_a,\quad
 H_a=-z^2G_z(q_a W),\qquad
 E=(G_z-G_{-z})(n f-z^2(n-1)U(-z)).
$$
Here $E$ is regular on all of $\mathbb R^3$ and solves $(-\Delta+z^2)E=0$. Every Taylor coefficient at zero is a polynomial in $x$, since only even powers of distance survive in the kernel difference. In fact $E_1=E_2$: for small positive $z$ their difference agrees outside $B$ with a sum of decaying potentials and therefore vanishes by the maximum principle on expanding balls. Continue at zero. Thus the two sums of $H_a$ agree outside $B$.

**Radial input.** In a ball, two smooth positive radial indices $n$ that both equal one in a boundary collar, admitting nontrivial matched Cauchy pairs for $(-\Delta-\tau^2 n)$ for a continuum of positive frequencies must coincide. Compare the radial transmission theorem of Finch and Hickmann [FH, Definition 3.2 and Theorem 4.7] after translation and scaling. Since [FH] adopts a standing ray assumption at the end of Section 2, we include a direct proof without this assumption below.

No $H_a$ is identically zero as an exterior germ outside its own closed ball. Otherwise take a slightly larger concentric ball missing all other balls of its model. On it $W$ and $E+\sum_{b\ne a} H_b$ solve respectively the radial and the free equation, with identical data on a collar. At $z=i\tau$ for all sufficiently small $\tau>0$ the former is nontrivial there by the nonzero germ and unique continuation (pair against a test detecting its first nonzero coefficient to exclude nearby zeros). The radial input implies $q_a=0$, impossible.

Also, if the lists agree except possibly at a single center (allow a missing profile to be zero), use a ball slightly larger than the larger radius there. It misses all other balls, as they are identical in both lists. The fields agree in its outer collar by unique continuation from infinity for the common equation outside the larger support ball. The same radial input excludes this last difference.

**First visible order.** Write $[k]$ for the coefficient of $z^k$ (negative indices give zero). Unless both lists are empty, let $p$ be the least order at which any $H_a$ in either list is nonzero *exterior to its own ball*. All $H_a[k]$ through $p+1$ have finite spherical harmonic content about $a$, including inside. Indeed the volume formula uses $W$ on that ball only up through order $k-2$. Other balls contribute zero there at those orders, $E$ has polynomial coefficients, and multiplication by a radial function and convolution with each radial kernel coefficient preserve angular degrees by rotation invariance. This proves the assertion inductively.

On the exterior $H_a[p]$ consists only of decaying multipoles. In a fixed degree $\ell$, for positive $z$ the solution decays at infinity, so its radial dependence is proportional to
$$
 (-1)^\ell r^\ell (r^{-1}\partial_r)^\ell(e^{-zr}/r)
$$
(by substitution in the radial equation and uniqueness of the decaying branch). Multiply the value at each of two fixed exterior radii by the radial factor at the other and compare order $p$ in this equality; the radial factor at zero is $(2\ell-1)!!\, r^{-\ell-1}$, with $(-1)!!=1$. Thus no growing harmonic polynomial enters, even though decay need not hold termwise at later orders.

Compare the sums at order $p$. They agree off all centers by harmonic continuation of their multipole formulas. At each center all other multipoles are regular, so the singular parts there agree separately. We obtain a nonempty common set $C\subseteq A_1\cap A_2$ of active centers, with identical nonzero order-$p$ exterior terms
$$
 \Phi_b(x)=P_b(\partial_b)\frac1{4\pi|x-b|},\qquad b\in C.
$$
Each $P_b$ is a finite sum of homogeneous harmonic polynomials, since a degree-$\ell$ harmonic polynomial in $\partial_b$ applied to $|x-b|^{-1}$ gives $(2\ell-1)!!$ times the polynomial at $x-b$ divided by $|x-b|^{2\ell+1}$ (trace terms vanish). In particular disjoint sets of centers are impossible unless both lists are empty.

# Two orders later: sources on segments

Use zero for absent entries. For each $a\in A_1\cup A_2$, the difference between the two $H_a[p+2]$ is harmonic outside the larger ball there, since $\Delta H_a[p+2]=H_a[p]$ outside and those coefficients match. For an individual list, all terms of $H_a[p+2]$ have finite angular content about $a$ **except possibly**
$$
 -G_0\left(q_a\sum_{b\in C,\ b\ne a}\Phi_b\right).
 \tag{1}
$$
In fact, terms with a positive kernel order use fields below $p$, and at kernel order zero only the other centers' fields can introduce infinite angular content. Each $b$ used in (1) belongs to both lists and is outside the balls at $a$. Thus (1) itself is harmonic in the exterior. After subtracting (1) in each list the remaining **difference** at $a$ is a harmonic function with finite angular content there: a harmonic polynomial plus decaying multipoles. Summing, the polynomial part is zero because all other terms decay at infinity. Consequently the two sums of Newton potentials from (1) (dropping the common minus sign) agree near infinity modulo finitely many point multipoles.

**Harmonic testing.** For one ordered pair $a,b$, put $D=|b-a|>R=R_a$, $e=(b-a)/D$. For $g$ harmonic near the closed ball,
$$
 \frac{1}{4\pi}\int_{S^2}\frac{g(a+r\theta)}{|a+r\theta-b|}\,d\theta
 =\frac1D\int_0^1 g\left(a+u^2r^2(b-a)/D^2\right)\,du.
$$
Indeed for a homogeneous harmonic term $g_\ell$ centered at $a$, expanding the inverse distance in Legendre polynomials and using the spherical addition theorem gives $r^{2\ell} g_\ell(e)/((2\ell+1)D^{\ell+1})$ in coordinates based at $a$. Both series converge uniformly up to $R$ (use a slightly larger ball). Multiply by $q_a(r)r^2$, integrate, and put $t=u^2r^2$. This replaces $q_a\Phi_b$ on harmonic tests by the distribution
$$
 T_{ab}(g)= P_b(\partial_b)
 \left[\frac1D\int_0^{R^2} F_a(t)
  g\left(a+t\frac{b-a}{D^2}\right)\,dt\right],\qquad
 F_a(t)=\frac1{2\sqrt t}\int_{\sqrt t}^R r q_a(r)\,dr.
 \tag{2}
$$
Hold polynomial coefficients fixed and differentiate the bracket in the ambient three coordinates of $b$. The identity holds for nearby poles before differentiation; $F_a$ is locally smooth for $t>0$, flat at $R^2$, and at worst $O(t^{-1/2})$ at zero. The resulting finite-order distribution lives on the segment from $a$ toward $b$ of length $R^2/D<R$. Use $g(y)=1/(4\pi|x-y|)$ at distant $x$ to replace every volume term above.

It follows that for $S$ the difference of the sums of $T_{ab}$ plus suitable point multipoles, $V=G_0 S$ vanishes near infinity. It is harmonic off the finite union of segments and points. The complement is connected (a two-leg polygonal path through a generic intermediate point suffices), hence $V$ as a distribution is supported on that union. We use $S=-\Delta V$; we do **not** conclude $S=0$.

**A scalar density on each line.** Orient a line of the segments by a unit vector $E_0$, use arclength coordinate $s$ and perpendicular coordinates $y$, and fix any real perpendicular unit vector $\omega$. Exclude the finitely many centers, endpoints and intersections with other lines. On any remaining open interval take a test function $\phi\in C_c^\infty$ and in a sufficiently thin tube use
$$
 g(s,y)=\chi(y)\sum_{k=0}^L
    \frac{(i\omega\cdot y)^k}{k!}\phi^{(k)}(s),
 \tag{3}
$$
where $\chi$ is one near zero and supported inside the tube. At $y=0$ the Taylor terms of $\Delta g$ through transverse degree $L-2$ cancel. Thus $S(g)=-V(\Delta g)=0$ for $L$ sufficiently large. Indeed locally $V$ has some finite order $N$ and support on the line. In testing it one may multiply $\Delta g$ by a transverse cutoff at scale $\epsilon$; by Taylor's formula all derivatives through order $N$ of that product are $O(\epsilon^{L-1-N})$ if $L>N+1$.

Take $L$ also at least the maximum polynomial degree. For a segment on this line let $\sigma=e\cdot E_0=\pm1$ and $m=\deg P_b$. On the line the order-$k$ derivative tensor of (3), for $k\le L$, is exactly $\phi^{(k)}(s)(E_0+i\omega)^{\otimes k}$; no analyticity of the test is involved. Thus (2) on (3) is
$$
 \sum_{k=0}^m\int F_a(t) A_k(t)\,
    \phi^{(k)}(s_a+\sigma t/D)\,dt,
 \quad
 A_m(t)=D^{-1}(t/D^2)^m
 P_{b,m}\big((I-2ee^\top)(E_0+i\omega)\big),
 \tag{4}
$$
where $P_{b,m}$ is the top homogeneous part. All $A_k$ are polynomials in $t$ by the chain rule. The displayed top factor follows by differentiating $(b-a)/D^2$ once per derivative hitting $g$; derivatives on the prefactor or higher derivatives of the position give only lower terms.

Choose **one** $\omega$ on this line so all these $A_m$ are nonzero for $t>0$. Indeed the vector argument is $-E_0+i\omega$. A nonzero homogeneous harmonic polynomial cannot vanish on this whole circle: in coordinates with axis $E_0$, substitute $(-1,i\cos v,i\sin v)$. Identical vanishing persists for complex $v$, giving all points of the complex null cone with axial coordinate $-1$ (use $\cos v+i\sin v$). Homogeneity and continuity give the whole cone. Dividing by $X_1^2+X_2^2+X_3^2$ as a polynomial in $X_1$, the linear remainder vanishes at both roots for generic $(X_2,X_3)$ and hence is zero. But a homogeneous harmonic polynomial divisible by this quadratic vanishes: in the polynomial inner product with orthogonal monomials of squared norms $\alpha!$, multiplication by the quadratic is adjoint to $\Delta$. Therefore each bad set is finite by the trigonometric polynomial test, proving the choice.

Changing variables and integrating by parts, each segment contributes on its open interior the scalar density
$$
 d_{ab}(s)=D\sum_{k=0}^m(-\partial_s)^k
 \left[A_k(t)F_a(t)\right]_{t=\sigma D(s-s_a)},
 \tag{5}
$$
where differentiation acts **after** substitution. Use zero off the segment. The sums in the two lists coincide away from the exceptional finite set, by $S(g)=0$ for every $\phi$. Formula (5) depends linearly on the profile (extend it by zero). It is a differential operator of order $m$ on $F_a$, nonsingular at every $t>0$. Its output is flat at the far endpoint but cannot vanish identically just before it: zero output and flat final data would imply $F_a=0$ there by ordinary differential equation uniqueness (or directly for $m=0$), then $q_a=0$ near $R$ by differentiating $2\sqrt t F_a(t)$, contrary to the actual support radius. This argument works for any nonzero smooth difference of profiles at the same center with its own outer radius.

# Recovering the configuration

Assume now the interior analyticity in Theorem 1. On a given line consider one list and one center $a$ on it. Each **other** active center on that line gives a segment. In either direction with such centers the far endpoints are distinct and the segments nested, with longest segment corresponding to the closest active center in that direction.

The sum of the densities from $a$ cannot vanish on any open subinterval inside that longest segment. To prove this, choose a smaller interval missing endpoints and continue the zero sum analytically outward to the next endpoint (ignoring exceptional points from other lines, which do not affect this one-list sum): the densities are analytic on each open segment by (2) and (5). At this endpoint exactly one term ends, flatly. All longer terms extend analytically across it. Their sum must have all derivatives zero there and therefore vanish in a neighborhood. This forces the ending term to vanish just before its endpoint, which was excluded above.

In coordinates on the line write $a$ also for $s_a$, and $l,h$ for the nearest active centers strictly to its left and right, when present. We have shown that taking the closure of the nonzero set of the total density (after deleting the finite exceptional set) gives exactly the union of the nondegenerate intervals
$$
 [\alpha,\beta]=
 \left[a-\frac{R_a^2}{a-l},\,a+\frac{R_a^2}{h-a}\right],
 \tag{6}
$$
with the corresponding displacement set to zero for a missing neighbor. Indeed the two directions from $a$ have disjoint interiors and intervals of different centers are strictly separated, being contained in their respective disjoint balls. The intervals are thus the connected components, identical for the two lists. Contributions from other lines at finitely many points cannot affect this conclusion.

If an interval contains an active point it must be the generating center, by separation within the list. Otherwise its position gives the neighboring active points, identical in the two lists. With a missing side the generating center is the corresponding endpoint. With both neighbors present it is the unique solution in $(\alpha,\beta)$ of
$$
 (a-\alpha)(a-l)=(\beta-a)(h-a),
$$
since the two sides strictly increase and decrease, respectively. The radius follows from either nonzero displacement. Choose one such direction. Near its longest endpoint only one segment per list contributes. Equality in (5) with the same $P_b,D$ and flat data implies equality of the two $F_a$ there by differential equation uniqueness, hence equality of the profiles near $R_a$. Analytic continuation on $(0,R_a)$ and continuity give equality everywhere.

Every center in either list admits a line with another active center except possibly the unique active point when $|C|=1$. That point is common already, and the single-center radial comparison above finishes it. If both lists were empty only the known-speed argument was needed. This proves Theorem 1.

# Consequences without analyticity

**Theorem 2.** For configurations of merely smooth profiles with equal traces, either both lists are empty or they have a common center. Suppose additionally no three distinct points of $A_1\cup A_2$ are collinear. Then $A_1=A_2$, and either there is full uniqueness or all of the following hold:

* Exactly two centers $a,b$ have unequal profiles.
* If $r_a,r_b$ are the outer radii of the two profile **differences**, then $r_a^2+r_b^2>|a-b|^2$.
* The larger list radius at $a$ and that at $b$ are attained strictly in opposite lists.

These are necessary conditions for an exception, not a construction of one.

**Proof.** Only the second assertion remains. As before, absent entries have value zero. Let $J$ be the set of centers with differing profiles, counting a missing one as zero. A singleton $J$ is impossible by the radial comparison. Assume $|J|\ge2$. For any $a\in J$ and $b\in C$ distinct, the difference term from $a$ toward $b$ cannot vanish just before its far endpoint. On this line only a reverse segment from $b$ toward $a$ could cancel it on open intervals, by no three collinear and (5). Such a term requires $b\in J$ and $a\in C$ and positive-length overlap, i.e. $r_a^2+r_b^2>|a-b|^2$. This uses $r_a,r_b<|a-b|$ since both centers are now common. Choosing for each $b\in C$ any $a\in J$ with $a\ne b$ gives $C\subseteq J$; every $a\in J\setminus C$ is impossible by choosing any $b\in C$. Thus $J=C$, and all centers are common. For every pair in $J$, the maxima of the two list radii dominate the difference radii. They cannot be attained in the same list, by disjointness. With only two lists this forces precisely two centers and strict opposite maxima. The known-speed argument completes the proof.

# Appendix: radial comparison without a ray hypothesis

Here is an independent argument for the radial input, including how the interval lengths are handled. Write $R_0$ for the comparison radius. In spherical harmonics of degree $\ell$ a regular radial factor times $r$ satisfies
$$
 y''=(\ell(\ell+1)/r^2+z^2 n)y,\qquad y/r^{\ell+1}\longrightarrow 1.
$$
This solution and its boundary derivative are entire in $z$: setting $w=y/r^{\ell+1}$ gives $(r^{2\ell+2}w')'=z^2 n r^{2\ell+2} w$, a Volterra equation after two integrations with $w(0)=1$. Its integral kernel at $0<s<r$ apart from $z^2 n(s)$ is bounded by $s/(2\ell+1)$, giving convergence by iteration. All regular solutions in the channel are proportional by the Wronskian at zero. A nonzero matched pair at $z=i\tau$ implies zero boundary Wronskian for some $\ell$ (take a nonzero angular component). Countably many non-identically-zero entire functions have only countably many zeros in union. Hence for a fixed $\ell$ the Wronskian vanishes identically. For real $z>0$, $y,y'>0$ on $r>0$ by the equation and behavior at zero.

Measure distance inward by $x=\int_r^{R_0}\sqrt{n(s)}\,ds$, of total length $T$, and set $v=n^{1/4}y$. For the two models allow different $T$. Writing $w_0(x)=n(r(x))^{1/4}$, differentiation gives
$$
 v''=(z^2+Q(x))v,\qquad
 Q=w_0''/w_0+\ell(\ell+1)/(n r^2).
$$
Primes in this coordinate denote $x$ derivatives. At $x=0$ the two logarithmic derivatives coincide since both indices are one in a collar. Each $Q$ is smooth before $T$. On any $[0,d]$ with $0<d<\min(T_1,T_2)$ we show $Q_1=Q_2$.

For either potential let $h$ solve the same equation with data $h(d)=e^{-zd}$, $h'(d)=-ze^{-zd}$. For real $z$ large,
$$
 \left|\frac{v'(0)}{v(0)}-\frac{h'(0)}{h(0)}\right|
 =O(ze^{-2zd}).
 \tag{7}
$$
Indeed with $\kappa=\sqrt{z^2-\|Q\|_\infty}$ on this interval the backward variation of constants formula and positivity give
$$
 v(0)\ge v(d)\cosh(\kappa d)-v'(d)\sinh(\kappa d)/\kappa.
$$
Since $v'(d)/v(d)\le w_0'(d)/w_0(d)$ by $y'>0$ in the radial variable, this bounds $v(0)$ below by a fixed positive multiple of $e^{zd}(v(d)+|v'(d)|/z)$ for large $z$. Also $h(0)=1+O(1/z)$ as seen below. Evaluate the constant Wronskian of $h,v$ at $d$ and divide by $v(0)h(0)$ to obtain (7).

For completeness, there is a bounded measurable kernel $K$ independent of $z$ such that
$$
 h(x)=e^{-zx}+\int_x^{2d-x} K(x,t)e^{-zt}\,dt.
$$
Iterate
$$
 h(x)=e^{-zx}+\int_x^d\frac{\sinh(z(s-x))}{z}Q(s)h(s)\,ds.
$$
Multiplying the hyperbolic factor including $1/z$ by $e^{-zu}$ yields one half the integral of $e^{-zt}$ over $[u-(s-x),u+(s-x)]$, contained in $[x,2d-x]$ for $s\le u\le 2d-s$. The first correction has kernel bounded by $\|Q\|_\infty(d-x)/2$. Each next kernel bound is at most $d\|Q\|_\infty$ times the integral from $x$ to $d$ of the previous bound. The factorial series converges uniformly.

Set $p_0=Q_1-Q_2$. Integrating the derivative of the Wronskian of $h_1,h_2$, zero Wronskian at $d$ and (7) give
$$
 \int_0^d p_0 h_1 h_2\,dx=O(ze^{-2zd}).
$$
By multiplying the kernel representations and using half the sum of the two exponential arguments as the new variable, $h_1 h_2=e^{-2zx}+\int_x^{2d-x} M(x,t)e^{-2zt}\,dt$ with $M$ bounded (the cross terms use a linear substitution and the double integral a convolution on a bounded interval). Hence the left side is $\int_0^{2d} b(t)e^{-2zt}\,dt$ for a bounded function with
$$
 b(t)=p_0(t)+\int_0^t M(x,t)p_0(x)\,dx,\qquad 0<t<d.
$$

This estimate forces $b=0$ a.e. on $(0,d)$. Indeed push $b(t)\,dt$ forward by $u=e^{-2t}$ to a finite measure $\mu$. At integers $z=k$ its moments are $O(k e^{-2kd})$ as $k\to\infty$. Thus the Cauchy transform $\int (w-u)^{-1}d\mu(u)$ has a Laurent expansion at infinity convergent for $|w|>e^{-2d}$. The expansion agrees with the transform in both half-planes there by analytic continuation. Hence no jump on $(e^{-2d},1)$: subtract the two values at $s\pm i\epsilon$ and integrate against any smooth test supported in this interval. The limit is zero by continuation and $-2\pi i$ times the measure pairing by the Poisson approximate identity. This proves the assertion. The triangular formula for $b$ and Gronwall now give $p_0=0$ on $[0,d]$.

Thus the potentials coincide up to the shorter length. The zero-energy solution $v_0=w_0 r^{\ell+1}$ has common initial data $(R_0^{\ell+1},-(\ell+1)R_0^\ell)$ at $x=0$, so is the same throughout the common interval by ODE uniqueness. Since
$$
 (r^{-2\ell-1})'=(2\ell+1)/v_0^2,
$$
the radii agree throughout. Their limits force equal lengths, since the shorter radius tends to zero. Finally $dr/dx=-1/\sqrt n$ recovers the index, including the center by continuity. This proves the radial input.

# Scope and an example

For instance, put centers at $(\pm1/4,0,0)$ and assign radii $2/5,3/40$ in one list, interchanging them in the other. Both lists fit strictly, but the larger radii have square sum $8/25>1/4$, and the two corresponding oppositely directed segments of length $8/25$ would overlap. For each radius $R$ take
$$
 q_R=\epsilon\Delta^k\left[e^{-v}\sin v\right],\qquad
 v=(1-r^2/R^2)^{-1},\quad r<R,
$$
extended by zero, with any fixed integer $k\ge1$. These profiles are smooth, analytic in the interior and flat at the edge, with vanishing moments against all polynomials of degree below $2k$ by integration by parts. They change sign arbitrarily near the edge: on the complex exponential with exponent $(-1+i)v$, each Laplacian increases the top power of $v$ by four with nonzero leading multiplier $4(-1+i)^2/R^2$ (use $|\nabla v|^2=4(v^4-v^3)/R^2$, $\Delta v=O(v^3)$). Taking the imaginary part proves the assertion. In particular there is no fixed sign in an outer radial collar of the larger change at either center.

For sufficiently small positive $\epsilon$ the indices are positive and $n+x\cdot\nabla n/2$ is bounded below by a positive constant. Along the stated Hamiltonian rays,
$$
 \frac{d}{dt}(x\cdot\xi)=
 (n+x\cdot\nabla n/2)|\xi|^2/n^2.
$$
At nonzero fixed energy this is bounded below away from zero and $|\xi|$ is bounded, giving escape in both directions. Even pressures of zero weighted mass are allowed, e.g. the Laplacian of a nonzero test function supported in a common free collar inside $B$. Theorem 1 separates the traces. No assertion about which order is first visible in this example is needed.

# Context

The question is motivated by Knox and Moradifam [after (20)](https://arxiv.org/pdf/1803.06750v3); see also Moradifam on [sparse sources](https://arxiv.org/pdf/2611.39884v1). We use the transmission idea of [FH] and the continuation in [P]. Our new step is to retain the interaction two orders after the first visible single-ball multipoles, reduce it on harmonic tests to directed segments and recover the balls even when several such segments share a line.

* [FH] D. Finch and K. S. Hickmann, [Transmission Eigenvalues and Thermoacoustic Tomography](https://arxiv.org/pdf/1306.5481v1), Sections 3 and 4.
* [P] Our [proposal, Commons #2187](https://github.com/OpenRSI-Foundation/physics-commons/issues/2187), in particular [continuation](https://github.com/DelicateNorman/pc-open-questions-20261216/blob/c191e84dd1b6aaca76f120b0c8a2ac792f04b1b9/passive/continuation.md). The positive-parameter layer comparison there is not used here.
* Compare Kian and Uhlmann [Theorems 2.1 and 2.2](https://arxiv.org/pdf/2302.03457v1) on local order and structural comparisons; Kian and Liu [Definition 2.1 and Section 2.1](https://arxiv.org/pdf/2507.10012v3) for piecewise constant inclusions. Here there is no order or moment condition, and the individual profiles may vary smoothly and change sign. Ma and Zhai [Theorem 1.1](https://arxiv.org/pdf/2609.30767v1) concerns a divergence-form equation with initial and coefficient nondegeneracy assumptions.
