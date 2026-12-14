# Dynabase (https://dynabase.org): Dimension 1, degree 13 polynomials over QQ, Rational Preperiodic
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
dynabase_systems.append([DynamicalSystem([192*x^13 + 215104*x^12*y - 54680976*x^11*y^2 + 1347726480*x^10*y^3 + 463538400516*x^9*y^4 - 23821611467508*x^8*y^5 - 1425243285847923*x^7*y^6 + 89207464948935115*x^6*y^7 + 1913355533151948942*x^5*y^8 - 126402553403903918346*x^4*y^9 - 1126973334185949129651*x^3*y^10 + 59381298029413150743555*x^2*y^11 + 304581444237104164630500*x*y^12 - 168567967878286981004000*y^13, -3161263807484815032000*y^13], domain=P), '1.d3037cdc.cd87ace8.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([11*x^13 - 5369*x^11*y^2 + 993993*x^9*y^4 - 87119747*x^7*y^6 + 3623676056*x^5*y^8 - 59960684784*x^3*y^10 + 187190576640*x*y^12, 43589145600*y^13], domain=P), '1.9293270b.59f7f444.1'])
# DoHy2025
dynabase_systems.append([DynamicalSystem([x^13 - 143*x^12*y + 9178*x^11*y^2 - 349206*x^10*y^3 + 8761753*x^9*y^4 - 152522799*x^8*y^5 + 1886334164*x^7*y^6 - 16681595788*x^6*y^7 + 104670816536*x^5*y^8 - 455629039008*x^4*y^9 + 1320045298208*x^3*y^10 - 2370430947456*x^2*y^11 + 2315049903360*x*y^12 - 907588281600*y^13, -518918400*y^13], domain=P), '1.04dc1fa7.d64c5ba2.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([5*x^13 - 195*x^12*y + 4381*x^11*y^2 - 67353*x^10*y^3 + 474045*x^9*y^4 + 1216215*x^8*y^5 - 33087197*x^7*y^6 + 79634841*x^6*y^7 + 594869990*x^5*y^8 - 2104408020*x^4*y^9 - 3618609384*x^3*y^10 + 11364155712*x^2*y^11 + 6169858560*x*y^12 - 6227020800*y^13, -3113510400*y^13], domain=P), '1.33b8aaba.c03bd45d.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([98*x^13 - 1131*x^12*y - 25064*x^11*y^2 + 151437*x^10*y^3 + 2074644*x^9*y^4 - 7540533*x^8*y^5 - 73591232*x^7*y^6 + 171385071*x^6*y^7 + 1122562298*x^5*y^8 - 1748897436*x^4*y^9 - 5273164104*x^3*y^10 + 7811923392*x^2*y^11 - 14458919040*x*y^12 - 18681062400*y^13, 6227020800*y^13], domain=P), '1.22657d60.a334f499.1'])
# Hutz2026
dynabase_systems.append([DynamicalSystem([860*x^13 + 61685*x^12*y + 1906138*x^11*y^2 + 33008833*x^10*y^3 + 347125350*x^9*y^4 + 2213680755*x^8*y^5 + 7633125214*x^7*y^6 + 5859546979*x^6*y^7 - 52599293890*x^5*y^8 - 171757668940*x^4*y^9 - 108558503352*x^3*y^10 + 204127005888*x^2*y^11 + 181197233280*x*y^12 + 6227020800*y^13, -6227020800*y^13], domain=P), '1.647c5692.b6e4705c.1'])
# Hutz2026
dynabase_systems.append([DynamicalSystem([8354*x^13 + 48151*x^12*y - 1206332*x^11*y^2 - 6298093*x^10*y^3 + 66314652*x^9*y^4 + 304427913*x^8*y^5 - 1745126036*x^7*y^6 - 6746939239*x^6*y^7 + 22669801274*x^5*y^8 + 67817345236*x^4*y^9 - 132792152232*x^3*y^10 - 235725166368*x^2*y^11 + 242569797120*x*y^12, 43589145600*y^13], domain=P), '1.aa7dec65.1601a353.1'])

print("Dynabase: 7 dynamical systems in dynabase_systems")
