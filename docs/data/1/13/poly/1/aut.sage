# Dynabase (https://dynabase.org): Dimension 1, degree 13 polynomials over QQ, Automorphism Groups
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
# Smith2026
dynabase_systems.append([DynamicalSystem([11*x^13 - 5369*x^11*y^2 + 993993*x^9*y^4 - 87119747*x^7*y^6 + 3623676056*x^5*y^8 - 59960684784*x^3*y^10 + 187190576640*x*y^12, 43589145600*y^13], domain=P), '1.9293270b.59f7f444.1'])

print("Dynabase: 1 dynamical system in dynabase_systems")
