# Dynabase (https://dynabase.org): Dimension 1, degree 11 maps over QQ, Rational Preperiodic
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
dynabase_systems.append([DynamicalSystem([1696*x^11 + 549456*x^10*y - 59913760*x^9*y^2 - 30545899080*x^8*y^3 - 46659224982*x^7*y^4 + 539982377277993*x^6*y^5 + 13200661738177985*x^5*y^6 - 3713419675123018395*x^4*y^7 - 84190563014608309139*x^3*y^8 + 8166955953392164573026*x^2*y^9 + 5357578414952885259600*x*y^10, 9419545415350765094400*y^11], domain=P), '1.8c1944cf.abe0581d.1'])
# DoHy2025
dynabase_systems.append([DynamicalSystem([x^11 - 205*x^9*y^2 + 14883*x^7*y^4 - 451795*x^5*y^6 + 4987516*x^3*y^8 - 8179200*x*y^10 + 3628800*y^11, -3628800*y^11], domain=P), '1.35b81660.87971f4f.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([2656*x^11 - 95040*x^9*y^2 + 1139358*x^7*y^4 - 5335165*x^5*y^6 + 10701636*x^3*y^8 - 26683695*x*y^10, 8108100*y^11], domain=P), '1.b682aeab.70de3bdd.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([69*x^11 - 4452*x^10*y + 75695*x^9*y^2 - 274320*x^8*y^3 - 3343713*x^7*y^4 + 23067324*x^6*y^5 + 42074145*x^5*y^6 - 460132680*x^4*y^7 - 189853556*x^3*y^8 + 3051894528*x^2*y^9 + 410506560*x*y^10 - 1317254400*y^11, 518918400*y^11], domain=P), '1.8ddc6957.ee4b92e6.1'])
# Hutz2026
dynabase_systems.append([DynamicalSystem([257*x^11 + 9331*x^10*y + 120130*x^9*y^2 + 579300*x^8*y^3 - 229479*x^7*y^4 - 11442417*x^6*y^5 - 52169780*x^5*y^6 - 128719150*x^4*y^7 + 428342072*x^3*y^8 + 2215246536*x^2*y^9 - 1413900000*x*y^10 - 1037836800*y^11, -518918400*y^11], domain=P), '1.9c7f83c2.66f67e8f.1'])
# Hutz2026
dynabase_systems.append([DynamicalSystem([2076*x^11 + 66177*x^10*y + 718525*x^9*y^2 + 2134860*x^8*y^3 - 13169922*x^7*y^4 - 90177339*x^6*y^5 - 36287115*x^5*y^6 + 681611190*x^4*y^7 + 1044667796*x^3*y^8 - 853094088*x^2*y^9 - 2812145760*x*y^10 + 2075673600*y^11, -518918400*y^11], domain=P), '1.701166b8.a1adeb89.1'])
# dFH2018
dynabase_systems.append([DynamicalSystem([x^11 + 66*x^6*y^5 - 11*x*y^10, -11*x^10*y - 66*x^5*y^6 + y^11], domain=P), '1.4dbdab6d.d8496994.1'])
# Hutz2026
dynabase_systems.append([DynamicalSystem([141*x^11 + 7668*x^10*y + 166625*x^9*y^2 + 1788870*x^8*y^3 + 8878083*x^7*y^4 + 5247984*x^6*y^5 - 117838365*x^5*y^6 - 280673970*x^4*y^7 + 302054476*x^3*y^8 + 14170248*x^2*y^9 - 971638560*x*y^10 + 1037836800*y^11, 518918400*y^11], domain=P), '1.61d6c355.d0d2df8b.1'])

print("Dynabase: 8 dynamical systems in dynabase_systems")
