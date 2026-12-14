# Dynabase (https://dynabase.org): Dimension 1, degree 15 polynomials over QQ, Automorphism Groups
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
dynabase_systems.append([DynamicalSystem([x^15 - 875*x^13*y^2 + 303667*x^11*y^4 - 53504425*x^9*y^6 + 5092357088*x^7*y^8 - 256527980800*x^5*y^10 + 6148317855744*x^3*y^12 - 50357757542400*x*y^14, -2778808032000*y^15], domain=P), '1.05f88db9.f9b6cc24.1'])

print("Dynabase: 1 dynamical system in dynabase_systems")
