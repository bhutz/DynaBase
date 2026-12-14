# Dynabase (https://dynabase.org): Dimension 1, degree 14 polynomials over QQ, Rational Preperiodic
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
# DoHy2025
dynabase_systems.append([DynamicalSystem([34*x^14 - 5474*x^13*y + 397033*x^12*y^2 - 17145856*x^11*y^3 + 490911421*x^10*y^4 - 9820782972*x^9*y^5 + 140949659279*x^8*y^6 - 1466929231768*x^7*y^7 + 11059905517661*x^6*y^8 - 59702976487154*x^5*y^9 + 225313258722188*x^4*y^10 - 570881108919576*x^3*y^11 + 907090218753984*x^2*y^12 - 796573394467200*x*y^13 + 285901205990400*y^14, 43589145600*y^14], domain=P), '1.73beca44.f064b266.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([x^14 - 910*x^12*y^2 + 319137*x^10*y^4 - 55206580*x^8*y^6 + 4958201248*x^6*y^8 - 219974751360*x^4*y^10 + 3933522756864*x^2*y^12 - 14370548774400*y^14, -926269344000*y^14], domain=P), '1.d574eb33.a5e4114b.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([1045*x^14 + 83223*x^13*y + 2862951*x^12*y^2 + 55453671*x^11*y^3 + 658727069*x^10*y^4 + 4863307449*x^9*y^5 + 21077606693*x^8*y^6 + 41393084733*x^7*y^7 - 32721126438*x^6*y^8 - 278757090612*x^5*y^9 - 252447739544*x^4*y^10 + 288277394496*x^3*y^11 + 89073085824*x^2*y^12 - 317367106560*x*y^13 + 261534873600*y^14, -87178291200*y^14], domain=P), '1.d4ff87fe.3b145612.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([7*x^14 - 822*x^13*y + 42137*x^12*y^2 - 1237122*x^11*y^3 + 22871211*x^10*y^4 - 273731766*x^9*y^5 + 2054203811*x^8*y^6 - 7978584966*x^7*y^7 - 6450637358*x^6*y^8 + 257345273988*x^5*y^9 - 1418593470048*x^4*y^10 + 3893395592688*x^3*y^11 - 5420528868960*x^2*y^12 + 3136900003200*x*y^13, 31135104000*y^14], domain=P), '1.17a41b88.425b2d64.1'])

print("Dynabase: 4 dynamical systems in dynabase_systems")
