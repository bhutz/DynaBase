# Dynabase (https://dynabase.org): Dimension 1, degree 9 polynomials over QQ, Rational Preperiodic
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
dynabase_systems.append([DynamicalSystem([16*x^9 - 696*x^7*y^2 + 9849*x^5*y^4 - 49219*x^3*y^6 + 57060*x*y^8 - 5670*y^9, 11340*y^9], domain=P), '1.cd5461f2.e933e62b.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([16*x^9 - 82920*x^7*y^2 + 139725633*x^5*y^4 - 84133715830*x^3*y^6 + 11430243433701*x*y^8, -1066106386800*y^9], domain=P), '1.d36816fe.cba63c5a.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([17*x^9 - 16*x^8*y - 22542*x^7*y^2 + 21216*x^6*y^3 + 9414753*x^5*y^4 - 8860944*x^4*y^5 - 1236819428*x^3*y^6 + 1164065344*x^2*y^7 + 4798080000*x*y^8 - 23888793600*y^9, -20583763200*y^9], domain=P), '1.6ebab264.891a24a8.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([10576*x^9 - 387480*x^7*y^2 + 4059237*x^5*y^4 - 10355365*x^3*y^6 - 12786408*x*y^8, 6486480*y^9], domain=P), '1.68bc17ef.5c06668d.1'])
# Hutz2026
dynabase_systems.append([DynamicalSystem([272*x^9 + 384*x^8*y - 4536*x^7*y^2 - 4704*x^6*y^3 + 26481*x^5*y^4 + 17976*x^4*y^5 - 60269*x^3*y^6 - 19326*x^2*y^7 + 36162*x*y^8 - 3780*y^9, -7560*y^9], domain=P), '1.0f6ec33a.fefd096b.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([343*x^9 - 1521*x^8*y - 26913*x^7*y^2 + 95571*x^6*y^3 + 679602*x^5*y^4 - 1712214*x^4*y^5 - 5583592*x^3*y^6 + 8535564*x^2*y^7 + 1868760*x*y^8 - 9979200*y^9, 4989600*y^9], domain=P), '1.1da94bcb.2a309758.1'])
# Hutz2026
dynabase_systems.append([DynamicalSystem([16*x^9 - 160*x^8*y + 520*x^7*y^2 - 224*x^6*y^3 - 1799*x^5*y^4 + 2170*x^4*y^5 - 135*x^3*y^6 + 1994*x^2*y^7 + 3918*x*y^8 - 7560*y^9, -2520*y^9], domain=P), '1.bde3b2b5.fd8f0170.1'])
# Hutz2026
dynabase_systems.append([DynamicalSystem([19*x^9 - 326*x^8*y + 1027*x^7*y^2 + 8440*x^6*y^3 - 43145*x^5*y^4 - 57044*x^4*y^5 + 370923*x^3*y^6 + 215250*x^2*y^7 - 162504*x*y^8 - 332640*y^9, 332640*y^9], domain=P), '1.295e4546.0fec5b9e.1'])
# FN1997
dynabase_systems.append([DynamicalSystem([x^9, y^9], domain=P), '1.790bef87.083b88f1.1'])
# FN1997, dFH2018
dynabase_systems.append([DynamicalSystem([x^9 + x*y^8, y^9], domain=P), '1.f4ddead6.588b0522.1'])
# Hutz2026
dynabase_systems.append([DynamicalSystem([2393*x^9 + 34641*x^8*y - 118608*x^7*y^2 - 2930256*x^6*y^3 + 203847*x^5*y^4 + 79332939*x^4*y^5 + 31916368*x^3*y^6 - 685395324*x^2*y^7 - 71694000*x*y^8 + 129729600*y^9, 129729600*y^9], domain=P), '1.a845382f.865ec852.1'])

print("Dynabase: 11 dynamical systems in dynabase_systems")
