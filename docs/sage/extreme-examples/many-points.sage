# Dynabase (https://dynabase.org): Summary of Extreme Examples, many rational preperiodic points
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
dynabase_systems.append([DynamicalSystem([x^2 - 21/16*y^2, y^2], domain=P), '1.96cf3896.0738b144.1'])
# Benedetto2009, DoHy2025, Smith2026
dynabase_systems.append([DynamicalSystem([2*x^3 + 3*x^2*y - 8*x*y^2 - 6*y^3, 3*y^3], domain=P), '1.a9e0d4b5.1e91cdd4.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([x^4 + 26*x^3*y + 131*x^2*y^2 - 374*x*y^3 - 480*y^4, -120*y^4], domain=P), '1.36a67b82.f94be0d4.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([4*x^5 - 40*x^4*y + 35*x^3*y^2 + 430*x^2*y^3 - 429*x*y^4 - 270*y^5, 180*y^5], domain=P), '1.840b93a9.f82b2eed.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([4*x^6 + 12*x^5*y - 10359*x^4*y^2 - 20738*x^3*y^3 + 6710685*x^2*y^4 + 6721056*x*y^5 - 36843660*y^6, -63617400*y^6], domain=P), '1.0da27703.1eefd763.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([24*x^7 + 364*x^6*y + 714*x^5*y^2 - 8351*x^4*y^3 - 20664*x^3*y^4 + 43771*x^2*y^5 + 35046*x*y^6 + 17136*y^7, -75600*y^7], domain=P), '1.92d9a92b.3e5ffe42.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([x^8 + 88*x^7*y + 2062*x^6*y^2 - 12980*x^5*y^3 - 828011*x^4*y^4 - 1911668*x^3*y^5 + 87705468*x^2*y^6 + 222464880*x*y^7 - 367960320*y^8, -60540480*y^8], domain=P), '1.e1245aca.7ee4b7fc.1'])
# DoHy2025
dynabase_systems.append([DynamicalSystem([16*x^9 - 696*x^7*y^2 + 9849*x^5*y^4 - 49219*x^3*y^6 + 57060*x*y^8 - 5670*y^9, 11340*y^9], domain=P), '1.cd5461f2.e933e62b.1'])
# DoHy2025
dynabase_systems.append([DynamicalSystem([x^10 + 5*x^9*y - 210*x^8*y^2 - 870*x^7*y^3 + 15393*x^6*y^4 + 49245*x^5*y^5 - 450640*x^4*y^6 - 984380*x^3*y^7 + 4064256*x^2*y^8 + 4564800*x*y^9 - 1814400*y^10, 1814400*y^10], domain=P), '1.a06633eb.d4953481.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([1696*x^11 + 549456*x^10*y - 59913760*x^9*y^2 - 30545899080*x^8*y^3 - 46659224982*x^7*y^4 + 539982377277993*x^6*y^5 + 13200661738177985*x^5*y^6 - 3713419675123018395*x^4*y^7 - 84190563014608309139*x^3*y^8 + 8166955953392164573026*x^2*y^9 + 5357578414952885259600*x*y^10, 9419545415350765094400*y^11], domain=P), '1.8c1944cf.abe0581d.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([x^12 - 70131*x^10*y^2 + 1842693003*x^8*y^4 - 22265308138193*x^6*y^6 + 121604260795521096*x^4*y^8 - 252214863172119695376*x^2*y^10 + 3490505461158734823481600*y^12, -22480098186558684672000*y^12], domain=P), '1.42b016d1.85f71f92.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([192*x^13 + 215104*x^12*y - 54680976*x^11*y^2 + 1347726480*x^10*y^3 + 463538400516*x^9*y^4 - 23821611467508*x^8*y^5 - 1425243285847923*x^7*y^6 + 89207464948935115*x^6*y^7 + 1913355533151948942*x^5*y^8 - 126402553403903918346*x^4*y^9 - 1126973334185949129651*x^3*y^10 + 59381298029413150743555*x^2*y^11 + 304581444237104164630500*x*y^12 - 168567967878286981004000*y^13, -3161263807484815032000*y^13], domain=P), '1.d3037cdc.cd87ace8.1'])
# DoHy2025
dynabase_systems.append([DynamicalSystem([34*x^14 - 5474*x^13*y + 397033*x^12*y^2 - 17145856*x^11*y^3 + 490911421*x^10*y^4 - 9820782972*x^9*y^5 + 140949659279*x^8*y^6 - 1466929231768*x^7*y^7 + 11059905517661*x^6*y^8 - 59702976487154*x^5*y^9 + 225313258722188*x^4*y^10 - 570881108919576*x^3*y^11 + 907090218753984*x^2*y^12 - 796573394467200*x*y^13 + 285901205990400*y^14, 43589145600*y^14], domain=P), '1.73beca44.f064b266.1'])
# DoHy2025
dynabase_systems.append([DynamicalSystem([41*x^15 - 7380*x^14*y + 604100*x^13*y^2 - 29767920*x^12*y^3 + 985137062*x^11*y^4 - 23127063960*x^10*y^5 + 396533008300*x^9*y^6 - 5035984770960*x^8*y^7 + 47529555226153*x^7*y^8 - 331368195898740*x^6*y^9 + 1680182681686600*x^5*y^10 - 6029166612225120*x^4*y^11 + 14653631890929744*x^3*y^12 - 22451626097881920*x^2*y^13 + 19048387680000000*x*y^14 - 6585448117248000*y^15, 1307674368000*y^15], domain=P), '1.470ab850.3e5a5275.1'])
# Vishkautsan2026
dynabase_systems.append([DynamicalSystem([x^2 + 5*x*y - 6*y^2, x^2 + 3*x*y + 2*y^2], domain=P), '1.f990fc06.6562ad8f.1'])
# Hutz2026
dynabase_systems.append([DynamicalSystem([130*x^2*y - 55*x*y^2 - 60*y^3, -36*x^3 - 50*x^2*y + 176*x*y^2 - 60*y^3], domain=P), '1.df73f7e3.c8b68e52.1'])
# GHJSX2021
dynabase_systems.append([DynamicalSystem([3*x^4 - 9*x^2*y^2 + 48*y^4, 7*x^3*y - 28*x*y^3], domain=P), '1.e9a7d5d9.535c299c.1'])
# dFH2018
dynabase_systems.append([DynamicalSystem([y^5, x^5], domain=P), '1.77659db6.f4c36872.1'])
# dFH2018
dynabase_systems.append([DynamicalSystem([y^6, x^6], domain=P), '1.43808372.c2bd952a.1'])
# dFH2018
dynabase_systems.append([DynamicalSystem([y^7, x^7], domain=P), '1.9190add3.023ff0b9.1'])
# dFH2018
dynabase_systems.append([DynamicalSystem([x^11 + 66*x^6*y^5 - 11*x*y^10, -11*x^10*y - 66*x^5*y^6 + y^11], domain=P), '1.4dbdab6d.d8496994.1'])

K.<a> = NumberField(t^2 - t - 4)  # 2.2.17.1
P.<x,y> = ProjectiveSpace(K, 1)
# WR1994, Poonen1998, Doyle2014, Doyle2018, Doyle2020
dynabase_systems.append([DynamicalSystem([x^2 - 21/16*y^2, y^2], domain=P), '1.96cf3896.0738b144.1'])

K.<a> = NumberField(t^2 - t + 1)  # 2.0.3.1
P.<x,y> = ProjectiveSpace(K, 1)
# DoHi2025
dynabase_systems.append([DynamicalSystem([x^4 + y^4, y^4], domain=P), '1.ae35600b.b0c27808.1'])
# DoHi2025
dynabase_systems.append([DynamicalSystem([x^6 + ((a - 1))*y^6, y^6], domain=P), '1.9781d019.d2e02e20.1'])

print("Dynabase: 24 dynamical systems in dynabase_systems")
