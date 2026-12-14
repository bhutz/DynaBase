# Dynabase (https://dynabase.org): Dimension 1, degree 2 polynomials over QQ(&radic;41) (2.2.41.1), Rational Preperiodic
# Data version 1.0.0
# Licensed under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/): cite Dynabase
# and the data version, and the sources listed with each map.
#
# Load in Sage with load("<this file>"). It defines dynabase_systems, a list of
# [map, label] pairs in table order: the map as a DynamicalSystem over the field of
# its table row, and its Dynabase label (dimension.sigma1.sigma2.ordinal).
# Loading also (re)defines K, a, P, x, y, R, t.

R.<t> = QQ[]
dynabase_systems = []

K.<a> = NumberField(t^2 - t - 10)  # 2.2.41.1
P.<x,y> = ProjectiveSpace(K, 1)
# WR1994, Poonen1998, Hutz2013, Doyle2014, Doyle2018, Doyle2020, DoHy2025, Hutz2026, Smith2026
dynabase_systems.append([DynamicalSystem([x^2 - 29/16*y^2, y^2], domain=P), '1.2799614f.68d04ee2.1'])

print("Dynabase: 1 dynamical system in dynabase_systems")
