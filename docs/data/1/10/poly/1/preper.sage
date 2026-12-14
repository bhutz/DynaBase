# Dynabase (https://dynabase.org): Dimension 1, degree 10 polynomials over QQ, Rational Preperiodic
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
dynabase_systems.append([DynamicalSystem([x^10 + 5*x^9*y - 210*x^8*y^2 - 870*x^7*y^3 + 15393*x^6*y^4 + 49245*x^5*y^5 - 450640*x^4*y^6 - 984380*x^3*y^7 + 4064256*x^2*y^8 + 4564800*x*y^9 - 1814400*y^10, 1814400*y^10], domain=P), '1.a06633eb.d4953481.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([x^10 - 243715*x^8*y^2 + 20072638563*x^6*y^4 - 643387822195585*x^4*y^6 + 7735064808206280736*x^2*y^8 + 325275916820357063151360*y^10, -1137454540721601822720*y^10], domain=P), '1.3558f3bb.4923b587.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([213*x^10 + 5765*x^9*y + 48150*x^8*y^2 + 48090*x^7*y^3 - 1073331*x^6*y^4 - 4287675*x^5*y^5 - 7305000*x^4*y^6 - 16651940*x^3*y^7 + 28288368*x^2*y^8 + 80760960*x*y^9 - 39916800*y^10, -39916800*y^10], domain=P), '1.02c516f2.1129ac7d.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([67*x^10 - 1185*x^9*y - 12630*x^8*y^2 + 120510*x^7*y^3 + 726411*x^6*y^4 - 4158945*x^5*y^5 - 16678120*x^4*y^6 + 51628740*x^3*y^7 + 135714672*x^2*y^8 - 127422720*x*y^9 - 119750400*y^10, 39916800*y^10], domain=P), '1.f83671d3.82035c41.1'])
# Hutz2026
dynabase_systems.append([DynamicalSystem([74*x^10 - 238*x^9*y - 52401*x^8*y^2 - 618552*x^7*y^3 - 699552*x^6*y^4 + 17285898*x^5*y^5 + 37024291*x^4*y^6 - 138284468*x^3*y^7 - 36272412*x^2*y^8 - 8112240*x*y^9 - 129729600*y^10, -129729600*y^10], domain=P), '1.8492f5e2.72686618.1'])
# Hutz2026
dynabase_systems.append([DynamicalSystem([848*x^10 + 7920*x^9*y - 15400*x^8*y^2 - 154440*x^7*y^3 + 94149*x^6*y^4 + 980595*x^5*y^5 - 255200*x^4*y^6 - 2280960*x^3*y^7 + 353353*x^2*y^8 + 1550835*x*y^9 - 177750*y^10, 207900*y^10], domain=P), '1.9328d09b.6f10924a.1'])
# FN1997
dynabase_systems.append([DynamicalSystem([x^10, y^10], domain=P), '1.500c00a0.a04b9cb7.1'])
# FN1997
dynabase_systems.append([DynamicalSystem([x^10 + x*y^9, y^10], domain=P), '1.32c02398.5289177c.1'])
# FN1997
dynabase_systems.append([DynamicalSystem([x^10 + x^4*y^6, y^10], domain=P), '1.b73ae813.561abc2a.1'])
# Hutz2026
dynabase_systems.append([DynamicalSystem([947*x^10 + 20309*x^9*y + 46086*x^8*y^2 - 1515126*x^7*y^3 - 7507773*x^6*y^4 + 38688741*x^5*y^5 + 224543044*x^4*y^6 - 432649604*x^3*y^7 - 2094260544*x^2*y^8 + 1753715520*x*y^9 + 1556755200*y^10, 518918400*y^10], domain=P), '1.34c5ac75.f7fe78c0.1'])

print("Dynabase: 10 dynamical systems in dynabase_systems")
