# Dynabase (https://dynabase.org): Dimension 1, degree 3 maps over QQ, Rational Preperiodic
# Data version 1.0.0
# Licensed under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/): cite Dynabase
# and the data version, and the sources listed with each map.
#
# Load in Sage with load("<this file>"). It defines dynabase_systems, a list of
# [map, label] pairs in table order: the map as a DynamicalSystem over the field of
# its table row, and its Dynabase label (dimension.sigma1.sigma2.ordinal).
# Loading also (re)defines K, P, x, y.

dynabase_systems = []

K = QQ
P.<x,y> = ProjectiveSpace(K, 1)
# Hutz2026
dynabase_systems.append([DynamicalSystem([130*x^2*y - 55*x*y^2 - 60*y^3, -36*x^3 - 50*x^2*y + 176*x*y^2 - 60*y^3], domain=P), '1.df73f7e3.c8b68e52.1'])
# Hutz2026
dynabase_systems.append([DynamicalSystem([12*x^3 + 94*x^2*y + 118*x*y^2 - 84*y^3, 33*x^3 + 122*x^2*y - 43*x*y^2 - 42*y^3], domain=P), '1.23310515.89828b23.1'])
# Hutz2026
dynabase_systems.append([DynamicalSystem([24*x^3 + 12*x^2*y - 39*x*y^2 + 3*y^3, 4*x^3 + 28*x^2*y - 20*x*y^2 + 6*y^3], domain=P), '1.40ab661f.7675a0d5.1'])
# Benedetto2009, DoHy2025, Smith2026
dynabase_systems.append([DynamicalSystem([2*x^3 + 3*x^2*y - 8*x*y^2 - 6*y^3, 3*y^3], domain=P), '1.a9e0d4b5.1e91cdd4.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([2*x^3 + 3*x^2*y - 8*x*y^2 - 3*y^3, -3*y^3], domain=P), '1.74b9543b.1e91cdd4.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([x^3 - 37*x*y^2, 12*y^3], domain=P), '1.9eb167bd.33420087.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([4*x^3 + 24*x^2*y + 11*x*y^2 - 18*y^3, -12*y^3], domain=P), '1.9804eaa0.33420087.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([x^3 - 73*x*y^2, 24*y^3], domain=P), '1.33e07b79.59ec3e59.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([4*x^3 + 36*x^2*y + 35*x*y^2 - 39*y^3, -24*y^3], domain=P), '1.7ad3765d.59ec3e59.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([x^3 - 169*x*y^2, 120*y^3], domain=P), '1.60cf1f41.93839f3d.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([x^3 + 15*x^2*y - 94*x*y^2 - 120*y^3, -120*y^3], domain=P), '1.d5bb2990.93839f3d.1'])
# Hutz2026
dynabase_systems.append([DynamicalSystem([180*x^3 - 564*x^2*y - 48*x*y^2 + 332*y^3, -270*x^3 + 543*x^2*y - 169*x*y^2 - 254*y^3], domain=P), '1.851044e1.1f663fe4.1'])
# Hutz2026
dynabase_systems.append([DynamicalSystem([6*x^3 + 7*x^2*y - 63*x*y^2 + 20*y^3, 9*x^3 - 62*x^2*y + 33*x*y^2 + 20*y^3], domain=P), '1.396d8710.4799bcbd.1'])
# Hutz2026
dynabase_systems.append([DynamicalSystem([6*x^3 + 8*x^2*y + 2*x*y^2 - 4*y^3, 3*x^3 + 13*x^2*y + 2*x*y^2], domain=P), '1.0cab9c65.83999d8c.1'])
# GHJSX2021
dynabase_systems.append([DynamicalSystem([4*x^3 - 16*x*y^2, -5*x^2*y + 9*y^3], domain=P), '1.cb2ddf34.1fab61ed.1'])
# GHJSX2021
dynabase_systems.append([DynamicalSystem([8*x^3 + 4*x^2*y - 17*x*y^2 - 4*y^3, -4*x^3 - 17*x^2*y + 4*x*y^2 + 8*y^3], domain=P), '1.2e48b247.1341229c.1'])
# GHJSX2021
dynabase_systems.append([DynamicalSystem([8*x^3 + 4*x^2*y - 17*x*y^2 - 4*y^3, 4*x^3 + 17*x^2*y - 4*x*y^2 - 8*y^3], domain=P), '1.e3b3304b.ef0980b0.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([x^3 - 54*x^2*y + 431*x*y^2 + 126*y^3, -210*y^3], domain=P), '1.3aaca67b.0362a069.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([x^3 - 151*x*y^2 + 30*y^3, 60*y^3], domain=P), '1.c713f014.80ec0177.1'])
# Hutz2026
dynabase_systems.append([DynamicalSystem([40*x^3 - 61*x^2*y - 83*x*y^2 + 90*y^3, -40*x^3 + 15*x^2*y - 5*x*y^2 + 30*y^3], domain=P), '1.47754fb3.5023eca7.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([x^3 - 42*x^2*y + 227*x*y^2 + 30*y^3, -120*y^3], domain=P), '1.748f6ecd.bbee7f78.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([x^3 - 33*x^2*y + 62*x*y^2, -120*y^3], domain=P), '1.db02e317.e10771c5.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([2*x^3 + 39*x^2*y + 139*x*y^2 - 150*y^3, -60*y^3], domain=P), '1.0e811329.f33848a0.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([2*x^3 + 3*x^2*y - 5*x*y^2 - 3*y^3, 3*y^3], domain=P), '1.6c31920d.23659318.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([2*x^3 - 3*x^2*y - 5*x*y^2, -3*y^3], domain=P), '1.8ed28586.c3c96ba2.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([x^3 - 31*x*y^2 + 6*y^3, 12*y^3], domain=P), '1.5fa265ca.ad865cba.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([2*x^3 + 9*x^2*y - 11*x*y^2 - 18*y^3, 12*y^3], domain=P), '1.d61ab607.6e78b9a4.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([2*x^3 + 15*x^2*y + 13*x*y^2 - 30*y^3, 30*y^3], domain=P), '1.7333bde9.be966046.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([2*x^3 + 15*x^2*y + 13*x*y^2 - 30*y^3, -30*y^3], domain=P), '1.bd418e2c.a4db7274.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([x^3 + 3*x^2*y - 88*x*y^2, 20*y^3], domain=P), '1.151edc71.3fd5de43.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([x^3 - 13*x*y^2, 6*y^3], domain=P), '1.a79bf777.e803e141.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([x^3 - 13*x*y^2, 12*y^3], domain=P), '1.f77ec7d5.96ba9243.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([x^3 + 3*x^2*y - 10*x*y^2, -12*y^3], domain=P), '1.bd47ba17.96ba9243.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([x^3 - 49*x*y^2, 24*y^3], domain=P), '1.e6e08c6b.4de3c910.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([30*x^3 + 10*x^2*y - 73*x*y^2 - 51*y^3, -51*x^3 - 73*x^2*y + 10*x*y^2 + 30*y^3], domain=P), '1.047b178d.ca430fda.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([x^3 - 289*x*y^2, 120*y^3], domain=P), '1.d3322e60.fe6b480f.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([4*x^3 + 72*x^2*y + 143*x*y^2 - 150*y^3, -120*y^3], domain=P), '1.5895b006.fe6b480f.1'])
# Hutz2026
dynabase_systems.append([DynamicalSystem([78*x^3 + 72*x^2*y - 182*x*y^2 - 28*y^3, -3*x^3 + 107*x^2*y + 100*x*y^2 - 84*y^3], domain=P), '1.e6b941cb.2c8fc55f.1'])
# GHJSX2021
dynabase_systems.append([DynamicalSystem([6*x^2*y + 4*y^3, 4*x^3 - 9*x*y^2], domain=P), '1.9e1f6a56.6602bb10.1'])
# GHJSX2021
dynabase_systems.append([DynamicalSystem([10*x^2*y - 4*y^3, -4*x^3 + 7*x*y^2], domain=P), '1.cacd465f.2e52bea6.1'])
# GHJSX2021
dynabase_systems.append([DynamicalSystem([18*x^2*y - 8*y^3, -8*x^3 + 23*x*y^2], domain=P), '1.70846b75.080a4685.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([14*x^3 - 21*x^2*y - 161*x*y^2 + 114*y^3, 60*y^3], domain=P), '1.c681ed57.ca471c76.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([x^3 + 3*x^2*y - 4*x*y^2, 6*y^3], domain=P), '1.d35164de.5a2d4a89.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([x^3 + 6*x^2*y + 5*x*y^2 - 12*y^3, -6*y^3], domain=P), '1.0af15aa5.e4860b8a.1'])
# Benedetto2009, Hutz2026, Smith2026
dynabase_systems.append([DynamicalSystem([x^3 + 3*x^2*y - 10*x*y^2 - 6*y^3, 6*y^3], domain=P), '1.b8af95a9.624cfacf.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([4*x^3 + 12*x^2*y - x*y^2 - 21*y^3, -12*y^3], domain=P), '1.9311831c.cf7ad5cc.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([2*x^3 - 9*x^2*y + x*y^2, -6*y^3], domain=P), '1.d6971cbf.b2200cbf.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([x^3 - 19*x*y^2 + 6*y^3, 12*y^3], domain=P), '1.9941e270.85003a1f.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([4*x^3 + 12*x^2*y - 61*x*y^2 - 69*y^3, 24*y^3], domain=P), '1.e0cb4159.6b4adfe7.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([x^3 - 21*x^2*y + 56*x*y^2 + 54*y^3, -30*y^3], domain=P), '1.d2313152.1db7b367.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([x^3 + 21*x^2*y + 116*x*y^2 - 84*y^3, -60*y^3], domain=P), '1.1e525da7.7d85bdbd.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([2*x^3 + 9*x^2*y - 71*x*y^2, 60*y^3], domain=P), '1.ec62e512.1527212a.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([x^3 - 9*x^2*y - 82*x*y^2 + 72*y^3, -24*y^3], domain=P), '1.ec9eaa2b.ae019b43.1'])
# Hutz2026
dynabase_systems.append([DynamicalSystem([137*x^3 + 28*x^2*y - 203*x*y^2 + 38*y^3, -9*x^3 + 139*x^2*y + 6*x*y^2 - 76*y^3], domain=P), '1.03839239.106c251a.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([14*x^3 - 27*x^2*y - 269*x*y^2 + 132*y^3, 120*y^3], domain=P), '1.2ed6fdbc.a2e298d0.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([14*x^3 + 81*x^2*y + 49*x*y^2 + 36*y^3, -60*y^3], domain=P), '1.7cabea3b.6535a273.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([2*x^3 - 21*x^2*y - 557*x*y^2 - 444*y^3, -120*y^3], domain=P), '1.7f57c8c7.848fb7b7.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([18*x^3 - 51*x^2*y - 19*x*y^2 + 50*y^3, -60*y^3], domain=P), '1.6d961621.b0049b48.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([x^3 - 169/108*x*y^2 + 2015/2916*y^3, y^3], domain=P), '1.8e07e97d.7d629a98.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([4*x^3 + 21*x^2*y - 28*x*y^2 - 30*y^3, -15*y^3], domain=P), '1.81a90a27.9b33ecf5.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([x^3 - 361/108*x*y^2 - 703/2916*y^3, y^3], domain=P), '1.64f1b8cb.10c37f0e.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([6*x^3 + 35*x^2*y - 11*x*y^2 - 30*y^3, -30*y^3], domain=P), '1.49985741.9da8e5bd.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([14*x^3 - 131*x^2*y + 139*x*y^2 + 164*y^3, -60*y^3], domain=P), '1.1e7c1791.e58817ba.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([6*x^3 + 13*x^2*y - 41*x*y^2 - 28*y^3, 10*y^3], domain=P), '1.2323b20c.c293000a.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([4*x^3 - 45*x^2*y - 169*x*y^2 + 210*y^3, 210*y^3], domain=P), '1.7b32d2a6.50bb92f2.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([x^3 + 3*x^2*y - 4*x*y^2 - 6*y^3, 3*y^3], domain=P), '1.0e0be859.9f04d392.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([x^3 + 6*x^2*y + 5*x*y^2 - 6*y^3, -6*y^3], domain=P), '1.c45dd638.d972c071.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([x^3 + 3*x^2*y - 4*x*y^2 - 6*y^3, 6*y^3], domain=P), '1.87c6ae53.890e2ac9.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([x^3 + 3*x^2*y - 4*x*y^2 - 6*y^3, -6*y^3], domain=P), '1.d8acc9af.32df6876.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([2*x^3 + 9*x^2*y + 3*x*y^2 - 9*y^3, 5*y^3], domain=P), '1.dddef542.8aeff7ce.1'])
# Benedetto2009, Hutz2026, Smith2026
dynabase_systems.append([DynamicalSystem([2*x^3 + 3*x^2*y - 11*x*y^2 - 6*y^3, 6*y^3], domain=P), '1.cd59cbfd.2bdca34d.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([2*x^3 + 3*x^2*y - 11*x*y^2, 6*y^3], domain=P), '1.dd5f9beb.84d0b34a.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([x^3 - 12*x^2*y + 11*x*y^2 + 12*y^3, -12*y^3], domain=P), '1.7c789043.8073331e.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([x^3 + 3*x^2*y - 76*x*y^2 - 78*y^3, 30*y^3], domain=P), '1.76f21757.09704162.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([2*x^3 - 15*x^2*y - 47*x*y^2, -60*y^3], domain=P), '1.63646942.8affd45b.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([2*x^3 - 15*x^2*y - 53*x*y^2, -15*y^3], domain=P), '1.6abb72e3.f196590f.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([x^3 + 3*x^2*y - 130*x*y^2 - 72*y^3, 48*y^3], domain=P), '1.7fb8bcc3.886a30f4.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([x^3 + 3*x^2*y - 4*x*y^2 - 4*y^3, -2*y^3], domain=P), '1.ec71db64.0066809e.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([x^3 - x*y^2, 24*y^3], domain=P), '1.60605974.f661ff4a.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([x^3 - x*y^2, -24*y^3], domain=P), '1.afdc6092.f661ff4a.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([x^3 - 25*x*y^2, 12*y^3], domain=P), '1.f6ace77d.6e0c8fc6.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([x^3 - 25*x*y^2, 24*y^3], domain=P), '1.ba05b5e1.4f9d87f6.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([x^3 - 34*x*y^2, 15*y^3], domain=P), '1.32d4db34.b4f711d2.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([x^3 - 12*x^2*y + 14*x*y^2 + 12*y^3, -15*y^3], domain=P), '1.a391bfe6.b4f711d2.1'])
# Hutz2026
dynabase_systems.append([DynamicalSystem([38*x^3 + 37*x^2*y - 39*x*y^2 - 24*y^3, -8*x^3 + 7*x^2*y - 11*x*y^2 - 12*y^3], domain=P), '1.288635eb.05a208df.1'])
# GHJSX2021
dynabase_systems.append([DynamicalSystem([3*x^2*y - 2*y^3, -2*x^3 + 3*x*y^2], domain=P), '1.301a2e07.20831d8d.1'])
# GHJSX2021
dynabase_systems.append([DynamicalSystem([3*x^2*y - 2*y^3, 2*x^3 - 3*x*y^2], domain=P), '1.fcc3f607.20831d8d.1'])
# GHJSX2021
dynabase_systems.append([DynamicalSystem([4*x^3 - 7*x*y^2, 2*x^2*y + y^3], domain=P), '1.83cd9ffd.18bc9b3c.1'])
# GHJSX2021
dynabase_systems.append([DynamicalSystem([5*x^3 - 5*x*y^2, -11*x^2*y + 20*y^3], domain=P), '1.5d755733.a40eaf39.1'])
# GHJSX2021
dynabase_systems.append([DynamicalSystem([x^3 + 2*x^2*y - 5*x*y^2 - 4*y^3, -x^2*y - x*y^2 + 2*y^3], domain=P), '1.d6eb442c.9a7037e4.1'])
# GHJSX2021
dynabase_systems.append([DynamicalSystem([2*x^3 - 7*x^2*y - x*y^2 + 6*y^3, 4*x^3 - 6*x^2*y - 10*x*y^2 + 6*y^3], domain=P), '1.6d8636fe.f08756bb.1'])
# GHJSX2021
dynabase_systems.append([DynamicalSystem([14*x^3 + 25*x^2*y - 31*x*y^2 - 10*y^3, 10*x^3 + 31*x^2*y - 25*x*y^2 - 14*y^3], domain=P), '1.0360ace3.4fa14039.1'])
# GHJSX2021
dynabase_systems.append([DynamicalSystem([4*x^3 + 4*x^2*y - 49*x*y^2 - 4*y^3, 4*x^3 + 49*x^2*y - 4*x*y^2 - 4*y^3], domain=P), '1.217564f3.6da5c7bc.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([8*x^3 - 33*x^2*y - 41*x*y^2 + 30*y^3, -30*y^3], domain=P), '1.2f7d1a24.90d9f6e4.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([258*x^3 + 175*x^2*y - 427*x*y^2 - 342*y^3, -342*x^3 - 427*x^2*y + 175*x*y^2 + 258*y^3], domain=P), '1.02c51850.9470e400.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([342*x^3 - 427*x^2*y - 175*x*y^2 + 258*y^3, 258*x^3 - 175*x^2*y - 427*x*y^2 + 342*y^3], domain=P), '1.d906f4f9.9470e400.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([30*x^3 + 301*x^2*y + 729*x*y^2 + 260*y^3, -60*y^3], domain=P), '1.047471f5.ac7a0444.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([2*x^3 - x^2*y - 91*x*y^2, 30*y^3], domain=P), '1.d8c3d953.0d10920d.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([70*x^3 + 33*x^2*y - 567*x*y^2 - 574*y^3, 44*y^3], domain=P), '1.ba1afc42.89f0ab50.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([7*x^3 + 441*x^2*y + 2744*x*y^2, -2640*y^3], domain=P), '1.13d2351e.2d617fbd.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([x^3 - 11881/10800*x*y^2 + 2236571/2916000*y^3, y^3], domain=P), '1.bfa07be0.30f38f18.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([6*x^3 - x^2*y - 79*x*y^2 - 6*y^3, 30*y^3], domain=P), '1.a3e263ff.c4318a81.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([6*x^3 - 91*x^2*y + 49*x*y^2 + 90*y^3, -84*y^3], domain=P), '1.cb3c46b4.b7d34a81.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([9*x^3 + 91*x^2*y - 100*y^3, -100*y^3], domain=P), '1.c17a7e87.1e3e3a67.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([2*x^3 + 3*x^2*y + x*y^2, 3*y^3], domain=P), '1.5666a87e.1d985361.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([x^3 + 3*x^2*y + 2*x*y^2 - 6*y^3, -6*y^3], domain=P), '1.55f18213.229aab61.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([x^3 - 7/4*x*y^2 + 1/4*y^3, y^3], domain=P), '1.30a66fa1.cce8c7aa.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([x^3 - 3*x^2*y - 4*x*y^2, -4*y^3], domain=P), '1.71877eb4.a78ed56b.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([x^3 + 3*x^2*y - 4*x*y^2, 12*y^3], domain=P), '1.c05e093e.52b59e97.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([x^3 + 12*x^2*y + 32*x*y^2, -15*y^3], domain=P), '1.51d7c810.f53daa91.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([x^3 - 9*x^2*y - 10*x*y^2, -12*y^3], domain=P), '1.3843fd20.387af309.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([x^3 - 12*x^2*y + 11*x*y^2 + 12*y^3, -6*y^3], domain=P), '1.a6b1f546.aed3904d.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([x^3 + 6*x^2*y - 49*x*y^2 + 6*y^3, 30*y^3], domain=P), '1.0f580613.d8d7bb52.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([x^3 - 18*x^2*y + 35*x*y^2 + 30*y^3, -24*y^3], domain=P), '1.e9735421.93293a6b.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([x^3 + 6*x^2*y - 67*x*y^2, 30*y^3], domain=P), '1.7dd05d6e.90c47663.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([x^3 + 3*x^2*y - 118*x*y^2 - 30*y^3, 30*y^3], domain=P), '1.8c34f324.ff87b2cc.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([x^3 - 15*x^2*y + 4*x*y^2 + 20*y^3, -20*y^3], domain=P), '1.719a1fdf.3f0bfdc6.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([x^3 + 18*x^2*y - 43*x*y^2 - 60*y^3, 30*y^3], domain=P), '1.50fb41f1.86a98177.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([4*x^3 + x^2*y - 4*x*y^2 + 2*y^3, -3*y^3], domain=P), '1.56f54956.845842be.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([x^3 - 8281/13068*x*y^2 + 2813993/3881196*y^3, y^3], domain=P), '1.9cb2b768.3466bcd6.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([x^3 - 4*x^2*y - 51*x*y^2 + 30*y^3, 12*y^3], domain=P), '1.97443399.e8ad05f6.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([15*x^3 - 11*x^2*y - 18*x*y^2 + 8*y^3, 6*y^3], domain=P), '1.52b702a3.1caae4d4.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([x^3 - 3364/1323*x*y^2 + 70180/250047*y^3, y^3], domain=P), '1.0506fbc0.f8d1927b.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([x^3 - 169/108*x*y^2 - 2359/2916*y^3, y^3], domain=P), '1.d1fca262.b604cf78.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([10*x^3 + 11*x^2*y - 8*x*y^2 - 9*y^3, 6*y^3], domain=P), '1.297418a4.0c903591.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([12*x^3, 17*x^2*y - 14*x*y^2 - 15*y^3], domain=P), '1.be1f6d4a.297cd432.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([2*x^3 + 5*x^2*y - 4*x*y^2 - 3*y^3, -3*y^3], domain=P), '1.2ba9d0ed.bc65c070.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([18*x^3 - 67*x^2*y - 41*x*y^2 + 90*y^3, -60*y^3], domain=P), '1.9d30eec1.66547c0f.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([174*x^3 - 53*x^2*y - 177*x*y^2 + 50*y^3, -60*y^3], domain=P), '1.a69b3388.2c36b316.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([10*x^3 - 11*x^2*y - 8*x*y^2 + 9*y^3, -18*y^3], domain=P), '1.979ae1bd.76a14830.1'])
# Benedetto2009, AMT2020
dynabase_systems.append([DynamicalSystem([x^3 - 3*x*y^2 + 2*y^3, 2*y^3], domain=P), '1.2142a8dc.f10f2f86.1'])
# Benedetto2009, AMT2020
dynabase_systems.append([DynamicalSystem([x^3 - 3*x*y^2 - 2*y^3, -2*y^3], domain=P), '1.48280c35.4e1a6268.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([x^3 + 3*x^2*y - x*y^2 - 3*y^3, 3*y^3], domain=P), '1.f14c2462.680953df.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([x^3 + 3*x^2*y - x*y^2, 3*y^3], domain=P), '1.85c067c0.6b78205b.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([2*x^3 + 3*x^2*y + x*y^2, -3*y^3], domain=P), '1.ae9136c5.bc06a773.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([2*x^3 + 3*x^2*y + x*y^2 - 3*y^3, -3*y^3], domain=P), '1.7382ad30.12658370.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([x^3 - 9/4*x*y^2 + 1/2*y^3, y^3], domain=P), '1.4b35d28b.633a1882.1'])
# Benedetto2009, Ingram2012, AMT2020
dynabase_systems.append([DynamicalSystem([x^3 - 3/4*x*y^2 + 3/4*y^3, y^3], domain=P), '1.8d1d75ce.14532702.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([2*x^3 + 9*x^2*y + x*y^2 - 6*y^3, 6*y^3], domain=P), '1.019f69a4.c8555179.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([x^3 + 6*x^2*y - 7*x*y^2 - 30*y^3, -30*y^3], domain=P), '1.e3427bb2.e2beb76d.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([2*x^3 + 6*x^2*y - 41*x*y^2, 15*y^3], domain=P), '1.4e671526.19a1b895.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([x^3 - 55*x*y^2 + 18*y^3, 24*y^3], domain=P), '1.32aa0f82.f44ebad6.1'])
# Benedetto2009, AMT2020
dynabase_systems.append([DynamicalSystem([x^3 - 3*x*y^2, -y^3], domain=P), '1.da2b6adb.6af3bd89.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([x^3 - 5*x*y^2, 2*y^3], domain=P), '1.e8f34f37.b869fe93.1'])
# GHJSX2021
dynabase_systems.append([DynamicalSystem([x^3 - x*y^2, -x^2*y + 4*y^3], domain=P), '1.0271fc91.b96ab9e0.1'])
# GHJSX2021
dynabase_systems.append([DynamicalSystem([4*x^2*y - 4*y^3, -4*x^3 + x*y^2], domain=P), '1.eef6a2cb.410f1ef9.1'])
# GHJSX2021
dynabase_systems.append([DynamicalSystem([2*x^2*y - 2*y^3, -2*x^3 + 5*x*y^2], domain=P), '1.63c2025b.0a583959.1'])
# GHJSX2021
dynabase_systems.append([DynamicalSystem([2*x^3 + 5*x^2*y - 4*x*y^2 - 7*y^3, -4*x^3 - 6*x^2*y + 12*x*y^2 + 7*y^3], domain=P), '1.89345372.bbb7204f.1'])
# GHJSX2021
dynabase_systems.append([DynamicalSystem([8*x^2*y + 4*y^3, 4*x^3 - 7*x*y^2], domain=P), '1.bbfdb589.200b5415.1'])
# GHJSX2021
dynabase_systems.append([DynamicalSystem([2*x^2*y + y^3, x^3 - 4*x*y^2], domain=P), '1.5503013d.f4fb9b2e.1'])
# GHJSX2021
dynabase_systems.append([DynamicalSystem([16*x^2*y + 10*y^3, 10*x^3 - 13*x*y^2], domain=P), '1.a5ebd0b7.6c1eb7d6.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([2*x^3 - x^2*y - 4*x*y^2 + 2*y^3, -2*y^3], domain=P), '1.8bfb876e.271addcd.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([5*x^3 + 6*x^2*y - 3*x*y^2 - 4*y^3, -4*y^3], domain=P), '1.114664d3.01bbc543.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([3*x^3 + 2*x^2*y - 5*x*y^2, 4*y^3], domain=P), '1.071341e0.873634c8.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([5*x^3 - 21*x^2*y + 16*y^3, 16*y^3], domain=P), '1.07abbb8f.9ad730e7.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([x^3 + 5*x^2*y - 2*y^3, -2*y^3], domain=P), '1.870cccb4.63b747e9.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([3*x^3 - x^2*y - 2*x*y^2, -2*y^3], domain=P), '1.0b4434c7.627a35f5.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([34*x^3 - 69*x^2*y - 82*x*y^2 + 105*y^3, 42*y^3], domain=P), '1.4329ed42.b33b092e.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([x^3 - 1/108*x*y^2 - 323/2916*y^3, y^3], domain=P), '1.652c734f.801c71b1.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([21*x^3 - 14*x^2*y - 35*x*y^2 + 12*y^3, 12*y^3], domain=P), '1.b753ccd2.2c511d42.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([x^3 - x*y^2 + 2*y^3, 2*y^3], domain=P), '1.59621430.4a780c14.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([x^3 + 3*x^2*y + 2*x*y^2 - 2*y^3, -2*y^3], domain=P), '1.8297d2a5.571fa648.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([x^3 + 3*x^2*y + 2*x*y^2, 3*y^3], domain=P), '1.8686294c.9df607e0.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([2*x^3 - 5*x*y^2 - 3*y^3, -3*y^3], domain=P), '1.c44ceb4d.cf082869.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([x^3 + 9*x^2*y + 16*x*y^2 - 6*y^3, -10*y^3], domain=P), '1.eebc2ff8.f1d610d4.1'])
# Benedetto2009, AMT2020
dynabase_systems.append([DynamicalSystem([3*x^3 - 9*x*y^2 + 2*y^3, 4*y^3], domain=P), '1.3204476a.7fdfbb3b.1'])
# Benedetto2009, AMT2020
dynabase_systems.append([DynamicalSystem([x^3 + 3*x^2*y - 4*y^3, -4*y^3], domain=P), '1.fe349f2e.400608e6.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([7*x^3 + 21*x^2*y - 4*x*y^2 - 18*y^3, 6*y^3], domain=P), '1.09c470ea.1adf0fba.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([x^3 + 3*x^2*y, 10*y^3], domain=P), '1.d8f448b3.c9115a8f.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([x^3 - 12*x*y^2 + 4*y^3, 5*y^3], domain=P), '1.9c7c5c77.82d8f347.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([x^3 - 9*x^2*y + 10*y^3, -10*y^3], domain=P), '1.c67b1a1f.27a80360.1'])
# GHJSX2021
dynabase_systems.append([DynamicalSystem([342*x^3 + y^3, 343*x^2*y], domain=P), '1.0c11f93f.bc9024d3.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([2*x^3 + x^2*y - 3*y^3, 6*y^3], domain=P), '1.bb2e5ba4.69909135.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([5*x^3 + 6*x^2*y - 3*x*y^2 - 4*y^3, 4*y^3], domain=P), '1.1d853779.034fca29.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([392*x^3 - 392*x^2*y - 45*x*y^2, -45*y^3], domain=P), '1.8814b32b.734f6a75.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([3375*x^3 - 3375*x^2*y + 392*y^3, 420*y^3], domain=P), '1.469cba2c.a1d2788b.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([x^3 - x*y^2 + y^3, y^3], domain=P), '1.a05bf936.ba882769.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([x^3 - 3*x*y^2 - 2*y^3, -y^3], domain=P), '1.6611fe6d.98a8f852.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([4*x^3 - 5*x*y^2 - 4*y^3, -4*y^3], domain=P), '1.d2ec6044.b5fa8d49.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([3*x^3 - 9*x*y^2 + 2*y^3, 2*y^3], domain=P), '1.e5a6937e.9d1e2ff7.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([x^3 + 3*x^2*y - 2*x*y^2, 2*y^3], domain=P), '1.8fa7c1b0.9cdf89a9.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([x^3 + 6*x^2*y + 13*x*y^2, -10*y^3], domain=P), '1.8a748cc1.13d3bf64.1'])
# GHJSX2021
dynabase_systems.append([DynamicalSystem([y^3, -x^3], domain=P), '1.fcc3f607.790bef87.1'])
# GHJSX2021
dynabase_systems.append([DynamicalSystem([y^3, x^3 - x*y^2], domain=P), '1.0cf9b7d5.e6c6bfb3.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([x^3 - 1/3*x*y^2 - 16/27*y^3, y^3], domain=P), '1.244c1ed5.a3cb44a5.1'])
# Benedetto2009, AMT2020
dynabase_systems.append([DynamicalSystem([x^3 - y^3, -y^3], domain=P), '1.ad88b95b.f2825a1c.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([x^3 - 3*x^2*y, -y^3], domain=P), '1.d5e44e8e.d6b0130c.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([x^3 - 2*x*y^2 + 2*y^3, y^3], domain=P), '1.79a7edb3.71476f7d.1'])
# GHJSX2021
dynabase_systems.append([DynamicalSystem([x^3 - y^3, -x^2*y], domain=P), '1.343beeba.c008598d.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([x^3 + x*y^2 + y^3, y^3], domain=P), '1.ecedbdf0.a703bcb0.1'])
# GHJSX2021
dynabase_systems.append([DynamicalSystem([39*x^2*y - 15*y^3, -15*x^3 + 13*x*y^2], domain=P), '1.3bd9b49b.218d5d8c.1'])
# GHJSX2021
dynabase_systems.append([DynamicalSystem([x^3 - 3*y^3, -3*x^2*y], domain=P), '1.fcc3f607.78dde912.1'])
# Benedetto2009
dynabase_systems.append([DynamicalSystem([x^3 + y^3, y^3], domain=P), '1.28588048.de1f547a.1'])
# Hutz2026
dynabase_systems.append([DynamicalSystem([658*x^3 - 1545*x^2*y - 3442*x*y^2 + 2025*y^3, 201*x^3 - 215*x^2*y + 541*x*y^2 - 675*y^3], domain=P), '1.3dfdcd07.d1dc886d.1'])

print("Dynabase: 194 dynamical systems in dynabase_systems")
