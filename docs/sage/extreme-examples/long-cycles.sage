# Dynabase (https://dynabase.org): Summary of Extreme Examples, long rational cycles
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
# WR1994, Poonen1998, Doyle2014, Doyle2018, Doyle2020
dynabase_systems.append([DynamicalSystem([x^2 - 301/144*y^2, y^2], domain=P), '1.58d642f9.9c223710.1'])
# Benedetto2009, Hutz2026, Smith2026
dynabase_systems.append([DynamicalSystem([2*x^3 + 3*x^2*y - 11*x*y^2 - 6*y^3, 6*y^3], domain=P), '1.cd59cbfd.2bdca34d.1'])
# Hutz2026
dynabase_systems.append([DynamicalSystem([3*x^4 - 14*x^3*y - 63*x^2*y^2 + 314*x*y^3, -120*y^4], domain=P), '1.51fa5c1f.3135fa52.1'])
# Hutz2026, Smith2026
dynabase_systems.append([DynamicalSystem([172*x^5 - 280*x^4*y - 1175*x^3*y^2 + 1330*x^2*y^3 + 1843*x*y^4 - 1050*y^5, -420*y^5], domain=P), '1.3a84d6a0.f85236d4.1'])
# Hutz2026
dynabase_systems.append([DynamicalSystem([37*x^6 + 699*x^5*y + 3955*x^4*y^2 + 3345*x^3*y^3 - 24152*x^2*y^4 - 29244*x*y^5 + 5040*y^6, 5040*y^6], domain=P), '1.ba7ac639.1dcad66b.1'])
# Hutz2026, Smith2026
dynabase_systems.append([DynamicalSystem([17*x^7 - 70*x^6*y - 469*x^5*y^2 + 1610*x^4*y^3 + 3668*x^3*y^4 - 7840*x^2*y^5 - 6996*x*y^6 + 2520*y^7, 2520*y^7], domain=P), '1.9f7084a5.a8286a79.1'])
# Hutz2026
dynabase_systems.append([DynamicalSystem([4*x^8 + 21*x^7*y - 161*x^6*y^2 - 651*x^5*y^3 + 2611*x^4*y^4 + 5754*x^3*y^5 - 17574*x^2*y^6 - 10164*x*y^7 + 20160*y^8, 5040*y^8], domain=P), '1.4e61e3fb.dbd77aff.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([10576*x^9 - 387480*x^7*y^2 + 4059237*x^5*y^4 - 10355365*x^3*y^6 - 12786408*x*y^8, 6486480*y^9], domain=P), '1.68bc17ef.5c06668d.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([213*x^10 + 5765*x^9*y + 48150*x^8*y^2 + 48090*x^7*y^3 - 1073331*x^6*y^4 - 4287675*x^5*y^5 - 7305000*x^4*y^6 - 16651940*x^3*y^7 + 28288368*x^2*y^8 + 80760960*x*y^9 - 39916800*y^10, -39916800*y^10], domain=P), '1.02c516f2.1129ac7d.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([2656*x^11 - 95040*x^9*y^2 + 1139358*x^7*y^4 - 5335165*x^5*y^6 + 10701636*x^3*y^8 - 26683695*x*y^10, 8108100*y^11], domain=P), '1.b682aeab.70de3bdd.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([385*x^12 - 32124*x^11*y + 1170083*x^10*y^2 - 24475710*x^9*y^3 + 325598775*x^8*y^4 - 2882517912*x^7*y^5 + 17263350629*x^6*y^6 - 69586537110*x^5*y^7 + 183632293840*x^4*y^8 - 299236933464*x^3*y^9 + 266841983088*x^2*y^10 - 86993369280*x*y^11 - 28021593600*y^12, -3113510400*y^12], domain=P), '1.8bfd734b.5dbe9b5b.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([5*x^13 - 195*x^12*y + 4381*x^11*y^2 - 67353*x^10*y^3 + 474045*x^9*y^4 + 1216215*x^8*y^5 - 33087197*x^7*y^6 + 79634841*x^6*y^7 + 594869990*x^5*y^8 - 2104408020*x^4*y^9 - 3618609384*x^3*y^10 + 11364155712*x^2*y^11 + 6169858560*x*y^12 - 6227020800*y^13, -3113510400*y^13], domain=P), '1.33b8aaba.c03bd45d.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([1045*x^14 + 83223*x^13*y + 2862951*x^12*y^2 + 55453671*x^11*y^3 + 658727069*x^10*y^4 + 4863307449*x^9*y^5 + 21077606693*x^8*y^6 + 41393084733*x^7*y^7 - 32721126438*x^6*y^8 - 278757090612*x^5*y^9 - 252447739544*x^4*y^10 + 288277394496*x^3*y^11 + 89073085824*x^2*y^12 - 317367106560*x*y^13 + 261534873600*y^14, -87178291200*y^14], domain=P), '1.d4ff87fe.3b145612.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([2199*x^15 - 1031380*x^13*y^2 + 187692778*x^11*y^4 - 16725019740*x^9*y^6 + 760061749447*x^7*y^8 - 16831572601480*x^5*y^10 + 158477442558576*x^3*y^12 - 498076821446400*x*y^14, -59281238016000*y^15], domain=P), '1.b6296e23.d40e9c3d.1'])
# BCHKW2014
dynabase_systems.append([DynamicalSystem([380*x^2 + 913*x*y - 1878*y^2, 95*x^2 - 583*x*y - 1806*y^2], domain=P), '1.50d6ba67.3704ee8d.1'])
# Hutz2026
dynabase_systems.append([DynamicalSystem([38*x^3 + 37*x^2*y - 39*x*y^2 - 24*y^3, -8*x^3 + 7*x^2*y - 11*x*y^2 - 12*y^3], domain=P), '1.288635eb.05a208df.1'])
# Hutz2026
dynabase_systems.append([DynamicalSystem([12*x^4 + 5*x^3*y + 321*x^2*y^2 + 126*x*y^3 - 104*y^4, -18*x^4 + 6*x^3*y + 98*x^2*y^2 + 80*x*y^3 + 104*y^4], domain=P), '1.e1bc189c.600110e2.1'])
# dFH2018
dynabase_systems.append([DynamicalSystem([y^5, x^5], domain=P), '1.77659db6.f4c36872.1'])
# dFH2018
dynabase_systems.append([DynamicalSystem([y^6, x^6], domain=P), '1.43808372.c2bd952a.1'])
# dFH2018
dynabase_systems.append([DynamicalSystem([y^7, x^7], domain=P), '1.9190add3.023ff0b9.1'])
# dFH2018
dynabase_systems.append([DynamicalSystem([x^11 + 66*x^6*y^5 - 11*x*y^10, -11*x^10*y - 66*x^5*y^6 + y^11], domain=P), '1.4dbdab6d.d8496994.1'])

K.<a> = NumberField(t^2 - t - 8)  # 2.2.33.1
P.<x,y> = ProjectiveSpace(K, 1)
# Stoll2008, Hutz2013, Doyle2014, Doyle2018
dynabase_systems.append([DynamicalSystem([x^2 - 71/48*y^2, y^2], domain=P), '1.b63253c2.79c27641.1'])

K.<a> = NumberField(t^2 - t + 1)  # 2.0.3.1
P.<x,y> = ProjectiveSpace(K, 1)
# DoHi2025
dynabase_systems.append([DynamicalSystem([x^4 + y^4, y^4], domain=P), '1.ae35600b.b0c27808.1'])
# DoHi2025
dynabase_systems.append([DynamicalSystem([x^6 + ((a - 1))*y^6, y^6], domain=P), '1.9781d019.d2e02e20.1'])

print("Dynabase: 24 dynamical systems in dynabase_systems")
