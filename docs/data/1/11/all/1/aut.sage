# Dynabase (https://dynabase.org): Dimension 1, degree 11 maps over QQ, Automorphism Groups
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
# dFH2018
dynabase_systems.append([DynamicalSystem([x^11 + 66*x^6*y^5 - 11*x*y^10, -11*x^10*y - 66*x^5*y^6 + y^11], domain=P), '1.4dbdab6d.d8496994.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([2656*x^11 - 95040*x^9*y^2 + 1139358*x^7*y^4 - 5335165*x^5*y^6 + 10701636*x^3*y^8 - 26683695*x*y^10, 8108100*y^11], domain=P), '1.b682aeab.70de3bdd.1'])

print("Dynabase: 2 dynamical systems in dynabase_systems")
