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
dynabase_systems.append([DynamicalSystem([5*x^13 - 195*x^12*y + 4381*x^11*y^2 - 67353*x^10*y^3 + 474045*x^9*y^4 + 1216215*x^8*y^5 - 33087197*x^7*y^6 + 79634841*x^6*y^7 + 594869990*x^5*y^8 - 2104408020*x^4*y^9 - 3618609384*x^3*y^10 + 11364155712*x^2*y^11 + 6169858560*x*y^12 - 6227020800*y^13, -3113510400*y^13], domain=P), '1.33b8aaba.c03bd45d.1'])

print("Dynabase: 1 dynamical system in dynabase_systems")
