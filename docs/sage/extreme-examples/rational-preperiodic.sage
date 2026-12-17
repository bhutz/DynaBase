# Dynabase (https://dynabase.org): Summary of Extreme Examples, rational preperiodic points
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

K.<a> = NumberField(t^2 - t - 8)  # 2.2.33.1
P.<x,y> = ProjectiveSpace(K, 1)
# Stoll2008, Hutz2013, Doyle2014, Doyle2018
dynabase_systems.append([DynamicalSystem([x^2 - 71/48*y^2, y^2], domain=P), '1.b63253c2.79c27641.1'])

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

K.<a> = NumberField(t^2 - t - 4)  # 2.2.17.1
P.<x,y> = ProjectiveSpace(K, 1)
# Doyle2014, Doyle2018
dynabase_systems.append([DynamicalSystem([x^2 + ((-1/2*a - 13/16))*y^2, y^2], domain=P), '1.746227db.7d7b25f5.1'])

print("Dynabase: 60 dynamical systems in dynabase_systems")
