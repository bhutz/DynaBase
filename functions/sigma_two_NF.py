"""
sigma_invariants(2) of a map on P^1 over QQ or a number field, proven correct and much
faster than Sage's resultant in high degree.

``sigma_two_NF(F)`` returns exactly ``F.sigma_invariants(2)`` (type 'point', not formal):
the same list, so the same label hash. It computes the 2-cycle multiplier polynomial Q
modulo primes that split completely in K, with a proven number of primes, and returns
Graeffe(sigma_1 polynomial) * Q^2. When the method does not apply it calls Sage.

AUTHORS:

- (2026-12): developed by Claude Opus 5.5 and confirmed by Ben Hutz

"""

# ****************************************************************************
#       Copyright (C) 2026 Ben Hutz <benjamin.hutz@slu.edu>
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#                  https://www.gnu.org/licenses/
# ****************************************************************************

# Notation: F = (F0 : F1) of degree d, scaled to have coefficients in ZZ[a] (a = K.gen(), a root
# of the monic integral polynomial T: normalized fields are polredabs-reduced), A1(z) = F0(z,1),
# B1(z) = F1(z,1), A2/B2 = f^2, P2 = A2 - z B2, fix1 = A1 - z B1, Phi = P2/fix1 (the affine
# 2-periodic points, degree n = d^2 - d), N1 = A2' - z B2', k = n/2,
# Q(w) = prod over the 2-cycles of (w - multiplier) (monic, in K[w]).
#
# Why the reconstructed Q is right (each step is checked in the code):
#  (1) at a 2-periodic point r, A2(r) = r B2(r), so (f^2)'(r) = N1(r)/B2(r).
#  (2) Denominators (the pole order lemma: (Res F)^(d-1) Q has coefficients
#      in O_K, so D = |N(Res F)|^(d-1) clears
#      them. E O_K is in ZZ[a] for E = |disc T|, so every power-basis component x of a
#      coefficient of Q is (integer)/(D E).
#  (3) |sigma(coefficient i of Q)| <= e_i(|multipliers|) at every complex embedding sigma, from
#      certified ball enclosures of the roots of sigma(Phi); components through the inverse of
#      the Vandermonde matrix of the embeddings of a (also balls). This bounds the numerator.
#      The root balls: approximations from anywhere (Aberth in double precision, PARI), then
#      disks |w - z| <= n |Phi(z)/Phi'(z)|, Phi and Phi' in balls through f (each contains a
#      root, as Phi'/Phi = sum 1/(z - r)); n pairwise disjoint ones hold one root each.
#  (4) at each prime p used, for each root rho of T mod p (a degree 1 prime P = (p, a - rho)):
#      good reduction, degrees kept, Phi mod P squarefree and prime to fix1 and to B1, B2. Then
#      the roots of Phi mod P are all the period 2 points of f mod P, distinct and affine, paired
#      by f; s = z f(z) + t(z + f(z)) is constant on pairs and, when 1, s, ..., s^(k-1) are
#      independent, they span the functions constant on pairs; nu = N1/B2 is constant on pairs
#      (chain rule), so charpoly(X) = prod over pairs (w - nu), whose square is
#      prod_r (w - nu(r)) = (Q mod P)^2. Monic polynomials over GF(p), p odd, with equal
#      squares are equal: charpoly(X) = Q mod P.
#  (5) N(Res F) is an integer known mod each prime used for it, with a certified bound on its
#      size (Hadamard): CRT past twice the bound determines it.
#  (6) with M = the product of the primes > 2 * Nb * D, PARI's bestappr(Mod(x, M), D) returns
#      the unique fraction n/q with |n| < M/(2 D), q <= D congruent to x: the true value.
# Infinity: if a root of Phi_2* is at infinity, F is conjugated by z -> c + 1/z first
# (sigma invariants are conjugation invariant).
#
# The random t in step (4) and the choice of primes only affect the running time.

import time

from sage.all import (ZZ, QQ, GF, PolynomialRing, matrix, lcm, CRT_list, prod, pari,
                      previous_prime, ComplexBallField, RealBallField)

PRIME_START = 2**26          # GF(p) matrices below ~2^26.5 use the fast double-precision code
RB = RealBallField(64)


class _BadPrime(Exception):
    pass


def _field_info(K):
    """(r, T): r = [K:QQ], T = K's defining polynomial over ZZ (None for QQ)."""
    if K is QQ:
        return 1, None
    T = K.defining_polynomial()
    if not T.is_monic() or any(c.denominator() != 1 for c in T.list()):
        raise ValueError('defining polynomial must be monic and integral')
    return K.degree(), T.change_ring(ZZ)


def _rational_parts(K, c, r):
    """c in K as [n_0, ..., n_{r-1}], den: c = sum n_l a^l / den, n_l integers."""
    L = [QQ(c)] if K is QQ else [QQ(t) for t in c.list()]
    den = lcm([t.denominator() for t in L])
    return [ZZ(t * den) for t in L], den


def _split_primes(T, r, start=PRIME_START):
    """Yield (p, roots): primes below start at which T splits into r distinct linear factors."""
    p = start
    while True:
        p = previous_prime(p)
        if T is None:
            yield p, [None]
            continue
        roots = T.change_ring(GF(p)).roots(multiplicities=False)
        if len(roots) == r:
            yield p, roots


def _reduce(parts, p, rho):
    """The reduction of an element (from _rational_parts) mod the prime (p, a - rho)."""
    nums, den = parts
    Fp = GF(p)
    if den % p == 0:
        raise _BadPrime()
    if rho is None:
        return Fp(nums[0]) / Fp(den)
    v = Fp(0)
    for n in reversed(nums):
        v = v * rho + Fp(n)
    return v / Fp(den)


def _iterate2(A1, B1, d):
    """Affine numerator and denominator of f^2 from those of f (homogeneous composition)."""
    R = A1.parent()
    a = A1.padded_list(d + 1)
    b = B1.padded_list(d + 1)
    pA = [R(1)]
    pB = [R(1)]
    for i in range(d):
        pA.append(pA[-1] * A1)
        pB.append(pB[-1] * B1)
    A2 = sum(a[i] * pA[i] * pB[d - i] for i in range(d + 1))
    B2 = sum(b[i] * pA[i] * pB[d - i] for i in range(d + 1))
    return A2, B2


def _graeffe(chi):
    """prod (w - mu^2) from chi = prod (w - mu)."""
    Rw = chi.parent()
    w = Rw.gen()
    c = chi.list()
    E = Rw(c[0::2])
    O = Rw(c[1::2])
    G = E ** 2 - w * O ** 2
    return G * G.leading_coefficient() ** -1


def _vandermonde_inverse(roots, Fp):
    r = len(roots)
    return matrix(Fp, [[rho ** l for l in range(r)] for rho in roots]).inverse()


def _conjugate_off_infinity(F):
    """
    (G, c): G = F conjugated by z -> c + 1/z, for the first c in 0, 1, -1, 2, -2, ... that
    is not fixed by f^2. Then G's infinity (which corresponds to F's c) is not of period 1
    or 2, so every fixed point and 2-cycle of G is affine.
    """
    K = F.base_ring()
    Pd = F.domain()
    c = ZZ(0)
    while True:
        Q = Pd(K(c), K(1))
        if F(F(Q)) != Q:
            break
        c = -c if c > 0 else -c + 1
    M = matrix(K, [[c, 1], [1, 0]])      # (x : y) -> (c x + y : x), so M(infinity) = (c : 1)
    return F.conjugate(M), c


def _log2_upper(x):
    """An upper bound for log2 of a positive real ball (an RBF element), as a Python float."""
    return float((x.log() / RB(2).log()).upper())


def _embeddings(K, T, r, CB):
    """The complex embeddings of a, as balls (None for QQ)."""
    if K is QQ:
        return [None]
    roots = T.change_ring(QQ).roots(CB, multiplicities=False)
    if len(roots) != r:
        raise ValueError('could not isolate the roots of the defining polynomial')
    return roots


def _embed(c, beta, pw, CB):
    if beta is None:
        return CB(QQ(c))
    return sum(CB(q) * pw[l] for l, q in enumerate(c.list()))


def _aberth(cA, cB, d, n, log_rho, maxit=2000):
    """
    Approximations (Python complex numbers) of the n roots of Phi = (A2 - z B2)/(A1 - z B1), for
    A1, B1 with complex coefficients cA, cB (constant term first): the Aberth iteration in
    double precision, with Phi/Phi' through the map, never Phi's badly conditioned monomial
    form. Only approximations, which _isolate validates. None if it does not converge.
    """
    import numpy as np
    from numpy.polynomial import polynomial as npoly
    cA = np.array(cA, dtype=complex)
    cB = np.array(cB, dtype=complex)
    dcA = npoly.polyder(cA)
    dcB = npoly.polyder(cB)
    idx = np.arange(d + 1)

    def newton_ratio(z):
        a = npoly.polyval(z, cA)
        b = npoly.polyval(z, cB)
        da = npoly.polyval(z, dcA) if len(dcA) else 0 * z
        db = npoly.polyval(z, dcB) if len(dcB) else 0 * z
        fix = a - z * b
        dfix = da - b - z * db
        # Phi/Phi' = P2 fix/(P2' fix - P2 fix') is unchanged by scaling a, b, a', b', fix,
        # fix' by one factor (P2 is homogeneous of degree d in (a, b)): avoids overflow
        s = np.maximum(np.abs(a), np.abs(b))
        s = np.where(s > 0, s, 1.0)
        a, b, da, db, fix, dfix = a / s, b / s, da / s, db / s, fix / s, dfix / s
        pa = a[None, :] ** idx[:, None]          # pa[i] = a^i
        pbr = (b[None, :] ** idx[:, None])[::-1]  # pbr[i] = b^(d-i)
        A2 = (cA[:, None] * pa * pbr).sum(0)
        B2 = (cB[:, None] * pa * pbr).sum(0)
        AX = (idx[1:, None] * cA[1:, None] * pa[:-1] * pbr[1:]).sum(0)
        BX = (idx[1:, None] * cB[1:, None] * pa[:-1] * pbr[1:]).sum(0)
        AY = ((d - idx[:-1])[:, None] * cA[:-1, None] * pa[:-1] * pbr[1:]).sum(0)
        BY = ((d - idx[:-1])[:, None] * cB[:-1, None] * pa[:-1] * pbr[1:]).sum(0)
        P2 = A2 - z * B2
        dP2 = AX * da + AY * db - B2 - z * (BX * da + BY * db)
        return P2 * fix / (dP2 * fix - P2 * dfix)

    rho = float(np.exp(log_rho)) if np.isfinite(log_rho) else 1.0
    z = rho * np.exp(2j * np.pi * (np.arange(n) + 0.25) / n)
    rng = np.random.default_rng(1)
    restarts = 0
    with np.errstate(all='ignore'):
        for it in range(maxit):
            N = newton_ratio(z)
            D = z[:, None] - z[None, :]
            np.fill_diagonal(D, np.inf)
            w = N / (1 - N * (1.0 / D).sum(1))
            bad = ~np.isfinite(w)
            if bad.any():
                # overflow, or a pole hit: restart those approximations on the circle
                restarts += 1
                if restarts > 50:
                    return None
                w[bad] = 0
                z[bad] = rho * np.exp(2j * np.pi * rng.random(bad.sum()))
            z = z - w
            if not bad.any() and np.all(np.abs(w) <= 1e-14 * np.maximum(1.0, np.abs(z))):
                return [complex(u) for u in z]
    return None


def _phi_evaluator(a1c, b1c, d, a1, b1, da1, db1):
    """
    A function u -> (balls containing Phi(u), Phi'(u)), or None when fix1(u) may vanish,
    with Phi = P2/fix1 and f^2 by composition (chain rule): far better conditioned than
    Phi's monomial form. a1c, b1c: the coefficient balls of A1, B1; a1, ..., db1: A1, B1 and
    their derivatives over the ball field.
    """
    def value_and_derivative(u):
        a, b = a1(u), b1(u)
        da, db = da1(u), db1(u)
        fix = a - u * b
        if fix.contains_zero():
            return None
        dfix = da - b - u * db
        pa = [a.parent()(1)]
        pb = [a.parent()(1)]
        for i in range(d):
            pa.append(pa[-1] * a)
            pb.append(pb[-1] * b)
        A2 = sum(a1c[i] * pa[i] * pb[d - i] for i in range(d + 1))
        B2 = sum(b1c[i] * pa[i] * pb[d - i] for i in range(d + 1))
        AX = sum(i * a1c[i] * pa[i - 1] * pb[d - i] for i in range(1, d + 1))
        AY = sum((d - i) * a1c[i] * pa[i] * pb[d - i - 1] for i in range(d))
        BX = sum(i * b1c[i] * pa[i - 1] * pb[d - i] for i in range(1, d + 1))
        BY = sum((d - i) * b1c[i] * pa[i] * pb[d - i - 1] for i in range(d))
        P2 = A2 - u * B2
        dP2 = (AX * da + AY * db) - B2 - u * (BX * da + BY * db)
        return P2 / fix, (dP2 * fix - P2 * dfix) / fix ** 2
    return value_and_derivative


def _isolate(n, CB, value_and_derivative, approx):
    """
    (balls, bad): n balls, each containing exactly one root of P (the true polynomial, of
    degree n, that value_and_derivative evaluates), from approximations approx (any points
    will do); or None and the indices of the approximations whose disks are not isolated.
    For any z, the disk |w - z| <= n |P(z)/P'(z)| contains a root, since
    P'(z)/P(z) = sum_k 1/(z - r_k); so n pairwise disjoint such disks contain exactly one root
    each. (The inclusion FLINT/Arb's acb_poly_validate_roots uses.)
    """
    RBp = CB.base()
    z = [CB(CB(u).mid()) for u in approx]            # exact centers
    rads = []
    bad = set()
    for j, zj in enumerate(z):
        vd = value_and_derivative(zj)
        if vd is None or vd[1].contains_zero():
            bad.add(j)
            rads.append(None)
        else:
            rads.append((vd[0] / vd[1]).abs().upper() * n)
    # pairwise disjoint, |z_j - z_k| > r_j + r_k; sweep over the real parts (floats, with slack
    # for their rounding: only to skip pairs, the test itself is in balls)
    good = [j for j in range(n) if rads[j] is not None]
    xs = {j: float(z[j].real().mid()) for j in good}
    order = sorted(good, key=lambda j: xs[j])
    rmax = float(max(rads[j] for j in good)) if good else 0.0
    for i in range(len(order)):
        j = order[i]
        for l in range(i + 1, len(order)):
            k = order[l]
            if xs[k] - xs[j] > 1.01 * (float(rads[j]) + rmax) + 2.0 ** -50 * (abs(xs[j]) + abs(xs[k])) + 1e-300:
                break           # z_k and the rest are too far right to meet disk j
            if not ((z[j] - z[k]).abs() > RBp(rads[j]) + RBp(rads[k])):
                bad.update((j, k))
    if bad:
        return None, bad
    return [zj.add_error(r) for zj, r in zip(z, rads)], bad     # add_error rounds the radius up


def _aberth_local(z, bad, CB, vd, prec, maxit=200):
    """
    Aberth steps at this precision for the approximations z[j], j in bad (the rest fixed):
    their repulsion separates approximations that collapsed onto one root of a cluster in
    double precision, which Newton steps cannot. Only approximations.
    """
    import cmath
    tol = -(3 * prec) // 4
    z = list(z)
    bad = sorted(bad)
    for i, j in enumerate(bad):          # tiny distinct offsets, so no two coincide
        u = complex(z[j].mid())
        z[j] = CB((z[j] + CB(cmath.exp(2j * cmath.pi * (i + 0.5) / len(bad)) * 2.0 ** -30 * max(1.0, abs(u)))).mid())
    for it in range(maxit):
        done = True
        for j in bad:
            e = vd(z[j])
            if e is None or e[1].contains_zero():
                done = False
                continue
            N = e[0] / e[1]
            S = sum(1 / (z[j] - z[k]) for k in range(len(z)) if k != j and not (z[j] - z[k]).is_zero())
            w = N / (1 - N * S)
            if not (w.real().is_finite() and w.imag().is_finite()):
                done = False
                continue
            if w.abs().mid().log2() > tol + max(0, z[j].abs().mid().log2()):
                done = False
            z[j] = CB((z[j] - w).mid())
        if done:
            break
    return z


def _certify(approx, n, CB, vd, prec):
    """Balls around the n roots from approximations: Newton refinement, then up to 4 rounds of
    local Aberth steps on the disks that are not isolated; None if that fails."""
    z = _refine(approx, CB, vd, prec)
    for rnd in range(5):
        roots, bad = _isolate(n, CB, vd, z)
        if roots is not None or rnd == 4:
            return roots
        z = _aberth_local(z, bad, CB, vd, prec)


def _refine(approx, CB, vd, prec, maxit=12):
    """
    Newton steps in balls at this precision, from approximations approx, until every step is
    below 2^(-3 prec/4) (relative), at most maxit times: the exact centers _isolate needs, so
    its disks shrink with the precision. Only approximations; a failed step keeps the point.
    """
    tol = -(3 * prec) // 4                         # log2 of the relative tolerance
    z = [CB(CB(u).mid()) for u in approx]
    for it in range(maxit):
        done = True
        for j, u in enumerate(z):
            e = vd(u)
            if e is None or e[1].contains_zero():
                continue
            step = e[0] / e[1]
            if step.abs().mid().log2() > tol + max(0, u.abs().mid().log2()):
                done = False
            z[j] = CB((u - step).mid())
        if done:
            break
    return z


def _roots(Pj, CB, prec, d, a1c, b1c, polys, cache, key, stats):
    """
    Certified balls, one around each root of Pj (Phi at one embedding), or None (then more
    precision). Approximations from Aberth (double precision; the last certified centers are
    cached per embedding for the next precision), certified by _certify; if that fails below
    1024 bits, None (more precision); else PARI's polroots, then Sage's own ball roots.
    """
    n = Pj.degree()
    vd = _phi_evaluator(a1c, b1c, d, *polys)
    if key not in cache:
        t0 = time.time()
        lc, c0 = Pj.leading_coefficient(), Pj[0]
        log_rho = 0.0 if c0.contains_zero() or lc.contains_zero() else (
            float(c0.abs().mid().log()) - float(lc.abs().mid().log())) / n
        cache[key] = _aberth([complex(c.mid()) for c in a1c], [complex(c.mid()) for c in b1c],
                             d, n, log_rho)
        stats['aberth s'] = stats.get('aberth s', 0) + time.time() - t0
    if cache[key] is not None:
        roots = _certify(cache[key], n, CB, vd, prec)
        if roots is not None:
            cache[key] = [u.mid() for u in roots]
            return roots
        if prec < 1024:
            return None               # more precision first: the fallbacks are much slower
    stats.setdefault('root fallbacks', []).append((prec, 'pari'))
    approx = pari([pari(c.mid()) for c in Pj.list()]).Polrev().polroots(precision=prec)
    approx = [CB(pari(u).real().sage(), pari(u).imag().sage()) for u in approx]
    roots = _certify(approx, n, CB, vd, prec)
    if roots is not None:
        cache[key] = [u.mid() for u in roots]
        return roots
    stats['root fallbacks'].append((prec, 'sage'))
    try:
        return Pj.roots(multiplicities=False)          # certified isolation, or ValueError
    except ValueError:
        return None


def _archimedean_bounds(K, T, r, Phi, k, A1, B1, d, stats):
    """
    Certified upper bounds, as log2 values:
      coeff - |sigma(c_i)| for every coefficient c_i of Q and every embedding sigma
      resF  - |N(Res F)|   (Hadamard bound of the Sylvester matrix of A1, B1)
      vinv  - max over l of the l1 norm of row l of the inverse Vandermonde matrix (0 for QQ)
    At a root u of Phi (a 2-periodic point, v = f(u) affine and B1(u), B1(v) nonzero):
      multiplier = f'(u) f'(v), which loses much less precision than N1(u)/B2(u).
    Complex conjugate embeddings give the same absolute values, so each pair is done once.
    """
    prec = 128
    cache = {}                   # Aberth approximations, per embedding
    while prec <= 2 ** 15:
        CB = ComplexBallField(prec)
        try:
            embs = _embeddings(K, T, r, CB)
        except ValueError:
            prec *= 2
            continue
        weights = [1] * len(embs)
        if K is not QQ:
            r1 = T.change_ring(QQ).number_of_real_roots()
            real = [b for b in embs if b.imag().contains_zero()]
            upper = [b for b in embs if b.imag() > 0]
            if len(real) == r1 and 2 * len(upper) == r - r1:
                embs = real + upper
                weights = [1] * len(real) + [2] * len(upper)
        coeff = 0.0
        resF = 0.0
        ok = True
        Rc = PolynomialRing(CB, 'z')
        dA1 = A1.derivative()
        dB1 = B1.derivative()
        for ei, (beta, wt) in enumerate(zip(embs, weights)):
            pw = None if beta is None else [beta ** l for l in range(r)]
            emb = lambda poly: Rc([_embed(c, beta, pw, CB) for c in poly.list()])
            Pj = emb(Phi)
            a1, b1, da1, db1 = emb(A1), emb(B1), emb(dA1), emb(dB1)
            a1c = [_embed(c, beta, pw, CB) for c in A1.padded_list(d + 1)]
            b1c = [_embed(c, beta, pw, CB) for c in B1.padded_list(d + 1)]
            t0 = time.time()
            roots = _roots(Pj, CB, prec, d, a1c, b1c, (a1, b1, da1, db1), cache, ei, stats)
            stats['roots s'] = stats.get('roots s', 0) + time.time() - t0
            if roots is None or len(roots) != Phi.degree():
                ok = False
                break

            def fprime(u):
                bu = b1(u)
                return (da1(u) * bu - a1(u) * db1(u)) / bu ** 2

            nus = [fprime(u) * fprime(a1(u) / b1(u)) for u in roots]
            if any(not (v.real().is_finite() and v.imag().is_finite()) for v in nus) or any(
                    v.abs().rad() > v.abs().upper() * 2.0 ** -6 + 2.0 ** -40 for v in nus):
                ok = False         # too wide: more precision
                break
            # each multiplier occurs twice (both points of a cycle); the sorted upper bounds
            # dominate the sorted true values, so the 1st, 3rd, 5th, ... bound the k values
            ups = sorted((QQ(v.abs().upper().exact_rational()) for v in nus), reverse=True)[0::2]
            if len(ups) != k:
                raise RuntimeError('wrong number of 2-cycles')
            Rw = PolynomialRing(QQ, 'w')
            E_poly = prod(Rw([u, 1]) for u in ups)          # coefficients e_i(ups)
            coeff = max(coeff, _log2_upper(RB(max(E_poly.list()))))
            ga = sum(_embed(c, beta, pw, CB).abs() ** 2 for c in A1.padded_list(d + 1))
            gb = sum(_embed(c, beta, pw, CB).abs() ** 2 for c in B1.padded_list(d + 1))
            resF += wt * d * 0.5 * (_log2_upper(RB(ga.upper())) + _log2_upper(RB(gb.upper())))
        if not ok:
            prec *= 2
            continue
        vinv = 0.0
        if K is not QQ:
            allembs = _embeddings(K, T, r, CB)
            V = matrix(CB, [[beta ** l for l in range(r)] for beta in allembs])
            Vi = V.inverse()
            vinv = max(_log2_upper(RB(sum(Vi[l, j].abs() for j in range(r)).upper())) for l in range(r))
        stats['ball prec'] = prec
        return coeff, resF, vinv
    raise RuntimeError('could not certify the multipliers')


def _cheap(A1p, B1p, d, deg_fix, n):
    """f^2 and Phi mod P, or _BadPrime if a degree drops."""
    R = A1p.parent()
    z = R.gen()
    A2, B2 = _iterate2(A1p, B1p, d)
    fix1 = A1p - z * B1p
    if fix1.degree() != deg_fix:
        raise _BadPrime()
    Phi, rem = (A2 - z * B2).quo_rem(fix1)
    if rem != 0 or Phi.degree() != n:
        raise _BadPrime()
    return A2, B2, fix1, Phi


def _res_F(G, H, d):
    """Res_{d,d}(G, H) over GF(p), G of degree d: lc(G)^d prod H(roots of G)."""
    if G.degree() != d:
        raise _BadPrime()
    if H == 0:
        return G.base_ring()(0)
    return G.leading_coefficient() ** (d - H.degree()) * G.resultant(H)


def _structure(B1p, B2, fix1, Phi):
    """Phi mod P squarefree and prime to fix1, B1, B2 (step (4)); returns Phi made monic."""
    Phi = Phi.monic()
    if Phi.gcd(Phi.derivative()) != 1 or Phi.gcd(fix1) != 1:
        raise _BadPrime()
    if B1p.gcd(Phi) != 1 or B2.gcd(Phi) != 1:
        raise _BadPrime()
    return Phi


def _kernel(A1p, B1p, A2, B2, fix1, Phi, d, k):
    """Q mod P (constant term first) from the invariant subalgebra; _BadPrime if a check fails."""
    R = A1p.parent()
    Fp = R.base_ring()
    z = R.gen()
    n2 = 2 * k
    Phi = _structure(B1p, B2, fix1, Phi)
    phi = (A1p % Phi) * B1p.inverse_mod(Phi) % Phi
    nu = ((A2.derivative() - z * B2.derivative()) % Phi) * (B2 % Phi).inverse_mod(Phi) % Phi
    for attempt in range(4):
        t = Fp.random_element()
        s = (z * phi + t * (z + phi)) % Phi
        S_rows = []
        V_rows = []
        h = R(1)
        for i in range(k):
            S_rows.append(h.padded_list(n2))
            V_rows.append(((nu * h) % Phi).padded_list(n2))
            h = (h * s) % Phi
        S = matrix(Fp, S_rows)
        piv = S.pivots()
        if len(piv) < k:
            continue
        V = matrix(Fp, V_rows)
        X = V.matrix_from_columns(piv) * S.matrix_from_columns(piv).inverse()
        if X * S != V:
            raise _BadPrime()          # cannot happen when the checks above pass
        return X.charpoly('w').list()
    raise _BadPrime()


def _symmetric_crt(residues, primes):
    M = prod(primes)
    v = CRT_list(residues, primes)
    return v - M if 2 * v > M else v


def sigma_two_NF(F, sigma_1=None, stats=None, max_bad=12):
    """
    F.sigma_invariants(2) (type 'point', not formal): the same list, by the proven
    split-prime cycle method above. Falls back to Sage when the method does not apply:
    Phi_2* not squarefree (e.g. a fixed point of multiplier -1), degree < 2, a base field
    whose defining polynomial is not monic and integral, or multipliers that cannot be
    certified. Both are proven correct; Sage is just much slower in high degree.

    sigma_1 - F.sigma_invariants(1), if the caller already has it.
    stats - a dict, filled with the method used and timings.
    """
    if stats is None:
        stats = {}
    K = F.base_ring()
    d = F.degree()
    try:
        r, T = _field_info(K)
    except (ValueError, AttributeError, TypeError):
        r = None
    if r is None or d < 2:
        stats['method'] = 'sage (not a number field map of degree >= 2 in normal form)'
        return F.sigma_invariants(2)
    return _sigma_two(F, K, d, r, T, sigma_1, stats, max_bad, False)


def _sigma_two(F, K, d, r, T, sigma_1, stats, max_bad, conjugated):
    t_start = time.time()
    x, y = F[0].parent().gens()
    A1c = [K(F[0].coefficient({x: i, y: d - i})) for i in range(d + 1)]
    B1c = [K(F[1].coefficient({x: i, y: d - i})) for i in range(d + 1)]
    # scale to coefficients in Z[a]
    den = lcm([_rational_parts(K, c, r)[1] for c in A1c + B1c])
    A1c = [c * den for c in A1c]
    B1c = [c * den for c in B1c]
    Rz = PolynomialRing(K, 'z')
    z = Rz.gen()
    A1 = Rz(A1c)
    B1 = Rz(B1c)
    fix1 = A1 - z * B1
    deg_fix = fix1.degree()
    A2, B2 = _iterate2(A1, B1, d)
    P2 = A2 - z * B2
    n = d ** 2 - d
    k = n // 2
    if P2.degree() - deg_fix != n:
        # a root of Phi_2* at infinity: infinity in a 2-cycle, or a fixed point of
        # multiplier -1 there
        if conjugated:
            stats['method'] = 'sage (infinity still of period 2 after conjugation)'
            return F.sigma_invariants(2)
        G, c = _conjugate_off_infinity(F)
        stats['conjugated by'] = 'z -> %s + 1/z' % c
        return _sigma_two(G, K, d, r, T, sigma_1, stats, max_bad, True)
    Phi, rem = P2.quo_rem(fix1)
    if rem != 0 or Phi.degree() != n:
        raise RuntimeError('fix1 does not divide P2')
    G_is_A = (A1.degree() == d)
    if not G_is_A and B1.degree() != d:
        raise ValueError('not a morphism of degree d')
    parts_A = [_rational_parts(K, c, r) for c in A1c]
    parts_B = [_rational_parts(K, c, r) for c in B1c]

    def reduce_at(p, rho, Rp):
        A1p = Rp([_reduce(c, p, rho) for c in parts_A])
        B1p = Rp([_reduce(c, p, rho) for c in parts_B])
        A2p, B2p, fix1p, Phip = _cheap(A1p, B1p, d, deg_fix, n)
        return A1p, B1p, A2p, B2p, fix1p, Phip

    def res_F(A1p, B1p):
        return _res_F(A1p, B1p, d) if G_is_A else _res_F(B1p, A1p, d)

    # one prime where every check of step (4) passes shows that Phi is squarefree over K and
    # prime to fix1 (so the multipliers can be certified); none in the first few: Sage instead
    bad = 0
    for p, roots in _split_primes(T, r):
        Rp = PolynomialRing(GF(p), 'z')
        try:
            for rho in roots:
                A1p, B1p, A2p, B2p, fix1p, Phip = reduce_at(p, rho, Rp)
                if res_F(A1p, B1p) == 0:
                    raise _BadPrime()
                _structure(B1p, B2p, fix1p, Phip)
            break
        except (_BadPrime, ZeroDivisionError, ArithmeticError):
            bad += 1
            if bad > max_bad:
                stats['method'] = 'sage (cycle method does not apply)'
                return F.sigma_invariants(2)
    t0 = time.time()
    try:
        lc_coeff, lc_resF, lc_vinv = _archimedean_bounds(K, T, r, Phi, k, A1, B1, d, stats)
    except RuntimeError:
        stats['method'] = 'sage (multipliers not certified)'
        return F.sigma_invariants(2)
    stats['balls s'] = round(time.time() - t0, 1)
    E = abs(T.discriminant()) if r > 1 else ZZ(1)

    # phase 1: N(Res F), from cheap residues (step (5))
    need1 = lc_resF + 2
    pr1, resR = [], []
    bits1 = 0
    t0 = time.time()
    for p, roots in _split_primes(T, r):
        Fp = GF(p)
        Rp = PolynomialRing(Fp, 'z')
        try:
            nr = Fp(1)
            for rho in roots:
                A1p = Rp([_reduce(c, p, rho) for c in parts_A])
                B1p = Rp([_reduce(c, p, rho) for c in parts_B])
                nr *= res_F(A1p, B1p)
        except (_BadPrime, ZeroDivisionError, ArithmeticError):
            continue
        pr1.append(p)
        resR.append(ZZ(nr))
        bits1 += p.nbits() - 1          # a lower bound for log2(p)
        if bits1 > need1:
            break
    NRes = abs(_symmetric_crt(resR, pr1))
    if NRes == 0:
        raise RuntimeError('N(Res F) is 0: not possible for a morphism')
    Db = NRes ** (d - 1)                # step (2)
    stats['N(Res F) bits'] = NRes.nbits()
    stats['phase1 s'] = round(time.time() - t0, 1)

    # phase 2: Q mod each prime, enough of them for the proven bound (step (6));
    # integer upper bounds for log2 (nbits), plus 2 bits for rounding in the float bounds
    log_Db = Db.nbits()
    log_Nb = log_Db + ZZ(E).nbits() + lc_vinv + lc_coeff
    need2 = 1 + log_Nb + log_Db + 2
    stats['needed bits'] = int(need2) + 1
    pr2, res2 = [], []
    bits2 = 0
    t0 = time.time()
    for p, roots in _split_primes(T, r):
        Fp = GF(p)
        Rp = PolynomialRing(Fp, 'z')
        try:
            per_root = []
            for rho in roots:
                A1p, B1p, A2p, B2p, fix1p, Phip = reduce_at(p, rho, Rp)
                if res_F(A1p, B1p) == 0:
                    raise _BadPrime()                       # bad reduction at P
                per_root.append(_kernel(A1p, B1p, A2p, B2p, fix1p, Phip, d, k))
        except (_BadPrime, ZeroDivisionError, ArithmeticError):
            bad += 1
            continue
        if r == 1:
            res2.append([[ZZ(c)] for c in per_root[0][:k]])
        else:
            Vinv = _vandermonde_inverse(roots, Fp)
            res = []
            for i in range(k):
                vals = matrix(Fp, r, 1, [per_root[j][i] for j in range(r)])
                res.append([ZZ(t) for t in (Vinv * vals).list()])
            res2.append(res)
        pr2.append(p)
        bits2 += p.nbits() - 1
        if bits2 > need2:
            break
    stats['phase2 s'] = round(time.time() - t0, 1)
    stats['primes'] = len(pr2)
    stats['bad primes'] = bad

    # reconstruction: E*x = n/q with q <= Db, |n| <= Nb, unique since M > 2 Nb Db
    M = prod(pr2)
    Eq = ZZ(E)
    coeffs = []
    for i in range(k):
        comps = []
        for l in range(r):
            v = CRT_list([res[i][l] for res in res2], pr2)
            v = Eq * v % M
            q = pari.bestappr(pari.Mod(v, M), Db)
            if q.type() == 't_VEC':
                raise RuntimeError('reconstruction failed (a bug: the bound should guarantee it)')
            comps.append(QQ(q) / Eq)
        coeffs.append(K(comps[0]) if r == 1 else sum(comps[l] * K.gen() ** l for l in range(r)))

    Rw = PolynomialRing(K, 'w')
    Q = Rw(coeffs + [1])
    s1 = sigma_1 if sigma_1 is not None and not conjugated else F.sigma_invariants(1)
    chi = Rw(list(reversed([K(1)] + [(-1) ** (i + 1) * K(s1[i]) for i in range(len(s1))])))
    total = _graeffe(chi) * Q ** 2
    c = total.list()
    m = len(c) - 1
    stats['method'] = 'proven cycle'
    stats['total s'] = round(time.time() - t_start, 1)
    return [(-1) ** j * c[m - j] for j in range(1, m + 1)]
