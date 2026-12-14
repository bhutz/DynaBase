# Dynabase (https://dynabase.org): Dimension 1, degree 15 polynomials over QQ, Rational Preperiodic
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
dynabase_systems.append([DynamicalSystem([41*x^15 - 7380*x^14*y + 604100*x^13*y^2 - 29767920*x^12*y^3 + 985137062*x^11*y^4 - 23127063960*x^10*y^5 + 396533008300*x^9*y^6 - 5035984770960*x^8*y^7 + 47529555226153*x^7*y^8 - 331368195898740*x^6*y^9 + 1680182681686600*x^5*y^10 - 6029166612225120*x^4*y^11 + 14653631890929744*x^3*y^12 - 22451626097881920*x^2*y^13 + 19048387680000000*x*y^14 - 6585448117248000*y^15, 1307674368000*y^15], domain=P), '1.470ab850.3e5a5275.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([x^15 - 875*x^13*y^2 + 303667*x^11*y^4 - 53504425*x^9*y^6 + 5092357088*x^7*y^8 - 256527980800*x^5*y^10 + 6148317855744*x^3*y^12 - 50357757542400*x*y^14, -2778808032000*y^15], domain=P), '1.05f88db9.f9b6cc24.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([2199*x^15 - 1031380*x^13*y^2 + 187692778*x^11*y^4 - 16725019740*x^9*y^6 + 760061749447*x^7*y^8 - 16831572601480*x^5*y^10 + 158477442558576*x^3*y^12 - 498076821446400*x*y^14, -59281238016000*y^15], domain=P), '1.b6296e23.d40e9c3d.1'])
# Smith2026
dynabase_systems.append([DynamicalSystem([3867*x^15 - 547435*x^14*y + 34983935*x^13*y^2 - 1334102245*x^12*y^3 + 33814174429*x^11*y^4 - 600487491415*x^10*y^5 + 7673883531105*x^9*y^6 - 71356807525535*x^8*y^7 + 482501911028116*x^7*y^8 - 2345782553838290*x^6*y^9 + 8010247448719460*x^5*y^10 - 18462775727759720*x^4*y^11 + 26872986307847088*x^3*y^12 - 21872034105183360*x^2*y^13 + 7475439627936000*x*y^14 - 140792940288000*y^15, -7410154752000*y^15], domain=P), '1.67aa3d34.0dd766bd.1'])

print("Dynabase: 4 dynamical systems in dynabase_systems")
