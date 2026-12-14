# Dynabase (https://dynabase.org): Summary of Extreme Examples, long rational tails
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

K = QQ
P.<x,y> = ProjectiveSpace(K, 1)
# WR1994, Poonen1998, Ingram2012, Doyle2014, Lukas2014, Doyle2018, Doyle2020, Smith2026
dynabase_systems.append([DynamicalSystem([x^2 - 2*y^2, y^2], domain=P), '1.1e4552d5.ef32d183.1'])
# Benedetto2009, Hutz2026, Smith2026
dynabase_systems.append([DynamicalSystem([x^3 + 3*x^2*y - 10*x*y^2 - 6*y^3, 6*y^3], domain=P), '1.b8af95a9.624cfacf.1'])
# Hutz2026
dynabase_systems.append([DynamicalSystem([7*x^4 + 6*x^3*y - 67*x^2*y^2 - 186*x*y^3 + 120*y^4, 120*y^4], domain=P), '1.4c2ad5bb.1fa09beb.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([12*x^5 - 245*x^4*y + 1550*x^3*y^2 - 2695*x^2*y^3 - 1982*x*y^4 - 1680*y^5, -840*y^5], domain=P), '1.e01dd7f7.eb36600d.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([x^6 - 33*x^5*y - 185*x^4*y^2 + 1485*x^3*y^3 + 2704*x^2*y^4 - 14052*x*y^5, 5040*y^6], domain=P), '1.cfd7a618.93238189.1'])
# Hutz2026
dynabase_systems.append([DynamicalSystem([2*x^7 - 35*x^6*y + 161*x^5*y^2 + 70*x^4*y^3 - 1477*x^3*y^4 + 2485*x^2*y^5 - 3726*x*y^6, 2520*y^7], domain=P), '1.25f8aeab.4609f6ef.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([37*x^8 - 652*x^7*y + 2218*x^6*y^2 + 14936*x^5*y^3 - 74267*x^4*y^4 - 105148*x^3*y^5 + 495372*x^2*y^6 + 393264*x*y^7 - 483840*y^8, -120960*y^8], domain=P), '1.dc8008e8.4b434fd2.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([343*x^9 - 1521*x^8*y - 26913*x^7*y^2 + 95571*x^6*y^3 + 679602*x^5*y^4 - 1712214*x^4*y^5 - 5583592*x^3*y^6 + 8535564*x^2*y^7 + 1868760*x*y^8 - 9979200*y^9, 4989600*y^9], domain=P), '1.1da94bcb.2a309758.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([67*x^10 - 1185*x^9*y - 12630*x^8*y^2 + 120510*x^7*y^3 + 726411*x^6*y^4 - 4158945*x^5*y^5 - 16678120*x^4*y^6 + 51628740*x^3*y^7 + 135714672*x^2*y^8 - 127422720*x*y^9 - 119750400*y^10, 39916800*y^10], domain=P), '1.f83671d3.82035c41.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([69*x^11 - 4452*x^10*y + 75695*x^9*y^2 - 274320*x^8*y^3 - 3343713*x^7*y^4 + 23067324*x^6*y^5 + 42074145*x^5*y^6 - 460132680*x^4*y^7 - 189853556*x^3*y^8 + 3051894528*x^2*y^9 + 410506560*x*y^10 - 1317254400*y^11, 518918400*y^11], domain=P), '1.8ddc6957.ee4b92e6.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([2935*x^12 - 50754*x^11*y - 33979*x^10*y^2 + 4295280*x^9*y^3 - 10087275*x^8*y^4 - 128541402*x^7*y^5 + 384246203*x^6*y^6 + 1654769820*x^5*y^7 - 4561562060*x^4*y^8 - 8516863344*x^3*y^9 + 16641475776*x^2*y^10 + 10099900800*x*y^11 - 9340531200*y^12, -3113510400*y^12], domain=P), '1.6688c282.c32c7f86.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([98*x^13 - 1131*x^12*y - 25064*x^11*y^2 + 151437*x^10*y^3 + 2074644*x^9*y^4 - 7540533*x^8*y^5 - 73591232*x^7*y^6 + 171385071*x^6*y^7 + 1122562298*x^5*y^8 - 1748897436*x^4*y^9 - 5273164104*x^3*y^10 + 7811923392*x^2*y^11 - 14458919040*x*y^12 - 18681062400*y^13, 6227020800*y^13], domain=P), '1.22657d60.a334f499.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([7*x^14 - 822*x^13*y + 42137*x^12*y^2 - 1237122*x^11*y^3 + 22871211*x^10*y^4 - 273731766*x^9*y^5 + 2054203811*x^8*y^6 - 7978584966*x^7*y^7 - 6450637358*x^6*y^8 + 257345273988*x^5*y^9 - 1418593470048*x^4*y^10 + 3893395592688*x^3*y^11 - 5420528868960*x^2*y^12 + 3136900003200*x*y^13, 31135104000*y^14], domain=P), '1.17a41b88.425b2d64.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([3867*x^15 - 547435*x^14*y + 34983935*x^13*y^2 - 1334102245*x^12*y^3 + 33814174429*x^11*y^4 - 600487491415*x^10*y^5 + 7673883531105*x^9*y^6 - 71356807525535*x^8*y^7 + 482501911028116*x^7*y^8 - 2345782553838290*x^6*y^9 + 8010247448719460*x^5*y^10 - 18462775727759720*x^4*y^11 + 26872986307847088*x^3*y^12 - 21872034105183360*x^2*y^13 + 7475439627936000*x*y^14 - 140792940288000*y^15, -7410154752000*y^15], domain=P), '1.67aa3d34.0dd766bd.1'])
# BCHKW2014
dynabase_systems.append([DynamicalSystem([264*x^2 + 291*x*y - 285*y^2, -121*x^2 + 268*x*y + 285*y^2], domain=P), '1.e1302513.eb5bf8e4.1'])
# Hutz2026
dynabase_systems.append([DynamicalSystem([40*x^3 - 61*x^2*y - 83*x*y^2 + 90*y^3, -40*x^3 + 15*x^2*y - 5*x*y^2 + 30*y^3], domain=P), '1.47754fb3.5023eca7.1'])
# Hutz2026
dynabase_systems.append([DynamicalSystem([222*x^4 + 85*x^3*y - 369*x^2*y^2 - 298*x*y^3 - 60*y^4, 4*x^4 + 258*x^3*y + 93*x^2*y^2 - 185*x*y^3 - 30*y^4], domain=P), '1.c7d197d4.c41d521c.1'])
# dFH2018
dynabase_systems.append([DynamicalSystem([y^6, x^6], domain=P), '1.43808372.c2bd952a.1'])

K.<a> = NumberField(t^2 - t - 4)  # 2.2.17.1
P.<x,y> = ProjectiveSpace(K, 1)
# Doyle2014, Doyle2018
dynabase_systems.append([DynamicalSystem([x^2 + ((-1/2*a - 13/16))*y^2, y^2], domain=P), '1.746227db.7d7b25f5.1'])

K.<a> = NumberField(t^2 - t + 1)  # 2.0.3.1
P.<x,y> = ProjectiveSpace(K, 1)
# DoHi2025
dynabase_systems.append([DynamicalSystem([x^4 + y^4, y^4], domain=P), '1.ae35600b.b0c27808.1'])
# DoHi2025
dynabase_systems.append([DynamicalSystem([x^6 + ((a - 1))*y^6, y^6], domain=P), '1.9781d019.d2e02e20.1'])

print("Dynabase: 21 dynamical systems in dynabase_systems")
