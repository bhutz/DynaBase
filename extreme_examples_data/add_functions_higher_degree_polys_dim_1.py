# ****************************************************************************
#       Copyright (C) 2026 Ben Hutz <benjamin.hutz@slu.edu>
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#                  https://www.gnu.org/licenses/
# ****************************************************************************

# Can be run independently, but must set the environment variables to change the defaults
# of DYNABASE_CPUS, DYNABASE_TIMEOUT, DYNABASE_COMPUTE_MISSING

# Several maps in this file need special treatment for the rational preperiodic points
# Those are computed in add_functions_special_cases_dim_1.py
# The special case file is run prior to this file in the extremem_examples.sage file

import os
import sys
# the repository: set by the driver, otherwise the working directory
DYNABASE_ROOT = os.environ.get('DYNABASE_ROOT') or os.getcwd()
if not os.path.isfile(os.path.join(DYNABASE_ROOT, 'connect.py')):
    raise RuntimeError(DYNABASE_ROOT + ' is not the Dynabase repository: run from its root, or set DYNABASE_ROOT')
load_attach_path(DYNABASE_ROOT)
sys.path.append(DYNABASE_ROOT)

from functions.parallel_load import MapList, add_maps_NF
from fields.field_helpers_NF import normalize_field_NF

###################################
###connect to database

load("connect.py")

#returns
# my_session - database connection
# my_cursor - cursor to my_session

#########################

path_to_log = os.path.join(DYNABASE_ROOT, "functions_higher_degree_polys_log.txt")
log_file = open(path_to_log, 'w', 1)

# the file's maps, in order; added (and computed) together at the end
maps = MapList()

###########################################
# polynomials of degree 4 through 15, one table per degree
# Doyle-Hyde Examples
# arXiv:2201.11707 / DoHy2025
# Table 2: f(z) = N(z)/D with f([m]) in [n] for [k] = {1,...,k}, degrees 4-9
# (the d=2 and d=3 rows are in the quadratic/cubic files).
# Table 4: degrees 10-15, given only by the interpolating values
# (f(1), ..., f(d+1)); f is recovered by Lagrange interpolation.
# Entries whose rational preperiodic graph (over the entry's own field) is
# already realized by an earlier entry in the same table - same degree,
# polynomial/rational, and base field degree - are commented out and
# marked DUPLICATE, so each table holds one function per graph structure.

cites = ['DoHy2025']
P = ProjectiveSpace(QQ,1,'x,y')
x,y = P.gens()

func_list = []

# Table 2 - each N(z)/D entered as [N(x,y), D*y^d]

# d=4, m=10, n=8: f(z) = (z^4 - 22z^3 + 167z^2 - 506z + 552)/24
func_list.append(DynamicalSystem([x**4 - 22*x**3*y + 167*x**2*y**2 - 506*x*y**3 + 552*y**4, 24*y**4]))

# d=5, m=13, n=9: f(z) = (z^5 - 35z^4 + 445z^3 - 2485z^2 + 5794z - 3600)/120
func_list.append(DynamicalSystem([x**5 - 35*x**4*y + 445*x**3*y**2 - 2485*x**2*y**3 + 5794*x*y**4 - 3600*y**5, 120*y**5]))

# d=6, m=14, n=10: f(z) = (z^6 - 45z^5 + 775z^4 - 6375z^3 + 25504z^2 - 45060z + 30960)/720
func_list.append(DynamicalSystem([x**6 - 45*x**5*y + 775*x**4*y**2 - 6375*x**3*y**3 + 25504*x**2*y**4 - 45060*x*y**5 + 30960*y**6, 720*y**6]))

# d=7, m=15, n=15: f(z) = (z^7 - 56z^6 + 1246z^5 - 14000z^4 + 83629z^3 - 258104z^2 + 373764z - 151200)/5040
func_list.append(DynamicalSystem([x**7 - 56*x**6*y + 1246*x**5*y**2 - 14000*x**4*y**3 + 83629*x**3*y**4 - 258104*x**2*y**5 + 373764*x*y**6 - 151200*y**7, 5040*y**7]))

# d=8, m=16, n=16: f(z) = (z^8 - 68z^7 + 1918z^6 - 29036z^5 + 254989z^4 - 1309952z^3 + 3765012z^2 - 5343984z + 2862720)/20160
func_list.append(DynamicalSystem([x**8 - 68*x**7*y + 1918*x**6*y**2 - 29036*x**5*y**3 + 254989*x**4*y**4 - 1309952*x**3*y**5 + 3765012*x**2*y**6 - 5343984*x*y**7 + 2862720*y**8, 20160*y**8]))

# d=8, m=16, n=15: f(z) = (z^8 - 68z^7 + 1946z^6 - 30464z^5 + 282569z^4 - 1559852z^3 + 4836124z^2 - 7320336z + 4273920)/40320
func_list.append(DynamicalSystem([x**8 - 68*x**7*y + 1946*x**6*y**2 - 30464*x**5*y**3 + 282569*x**4*y**4 - 1559852*x**3*y**5 + 4836124*x**2*y**6 - 7320336*x*y**7 + 4273920*y**8, 40320*y**8]))

# d=9, m=19, n=17: f(z) = (z^9 - 90z^8 + 3426z^7 - 71820z^6 + 904449z^5 - 7002450z^4 + 32752124z^3 - 87183720z^2 + 116300160z - 55520640)/181440
func_list.append(DynamicalSystem([x**9 - 90*x**8*y + 3426*x**7*y**2 - 71820*x**6*y**3 + 904449*x**5*y**4 - 7002450*x**4*y**5 + 32752124*x**3*y**6 - 87183720*x**2*y**7 + 116300160*x*y**8 - 55520640*y**9, 181440*y**9]))

# Table 4 - (f(1), ..., f(d+1)) as printed; f by Lagrange interpolation
R = PolynomialRing(QQ, 'z')

def interpolated_system(values):
    """the dynamical system [f(x,y), y^d] on P^1 for the polynomial f of
    degree d = len(values) - 1 with f(k) = values[k-1] for k = 1, ..., d+1"""
    f = R.lagrange_polynomial([(k + 1, v) for k, v in enumerate(values)])
    d = f.degree()
    return DynamicalSystem([sum(c*x**i*y**(d - i) for i, c in enumerate(f.list())), y**d])

# d=10
func_list.append(interpolated_system([14, 6, 14, 6, 1, 6, 14, 17, 14, 10, 10]))

# d=11
func_list.append(interpolated_system([17, 1, 15, 3, 4, 14, 17, 12, 8, 9, 10, 6]))

# d=12
func_list.append(interpolated_system([17, 1, 17, 3, 4, 14, 17, 12, 6, 3, 3, 6, 12]))

# d=13
func_list.append(interpolated_system([17, 1, 17, 1, 3, 13, 16, 13, 10, 9, 9, 9, 8, 5]))

# d=14
func_list.append(interpolated_system([20, 4, 20, 4, 20, 14, 1, 8, 21, 18, 6, 6, 18, 21, 8]))

# d=15
func_list.append(interpolated_system([21, 1, 2, 20, 4, 1, 9, 10, 5, 3, 6, 11, 16, 19, 17, 12]))

maps.extend(func_list, cites)


my_session.commit()

###########################################
# Hutz Examples (genetic algorithm)
# arXiv:2601.11482 / Hutz2026, Appendix (Extended Data Set): the maps from the
# Many Preperiodic Points ("many"), Long Periodic Cycles ("cycle") and Long
# Preperiodic Tail ("tail") tables; the Small Height ratio tables are not used.
# Each map is determined by the orbit the paper lists for it: f sends each orbit
# point to the next (d+2 points for a degree d polynomial, 2d+2 for a degree d
# rational map), recovered here by interpolation. Some tables print an orbit
# without its leading 0 (the map sends 0 to the first printed point); the 0 is
# restored below. Comments give the paper's result: (tail, cycle) of the orbit,
# after the number of rational preperiodic points in the "many" table. A map
# listed in several tables appears once. Not yet checked for repeated graph
# structures - the site generator drops repeats within a table.

cites = ['Hutz2026']
P = ProjectiveSpace(QQ,1,'x,y')
x,y = P.gens()

R = PolynomialRing(QQ, 'z')

def orbit_poly_system(orbit):
    """the polynomial map of degree d = len(orbit) - 2 on P^1 sending each point
    of orbit to the next, by Lagrange interpolation"""
    f = R.lagrange_polynomial(list(zip(orbit[:-1], orbit[1:])))
    d = f.degree()
    return DynamicalSystem([sum(c*x**i*y**(d - i) for i, c in enumerate(f.list())), y**d])

func_list = []

# degree 4
# many 11 (1, 6), cycle (1, 6): orbit [0, 1, 10, 4, 8, 3]
func_list.append(orbit_poly_system([0, 1, 10, 4, 8, 3]))
# many 10 (3, 3): orbit [0, 1, 6, -3, -6, -1]
func_list.append(orbit_poly_system([0, 1, 6, -3, -6, -1]))
# cycle (1, 6): orbit [0, 1, 5, 4, 6, 2]
func_list.append(orbit_poly_system([0, 1, 5, 4, 6, 2]))
# cycle (1, 6): orbit [0, 1, 3, -1, -2, -5]
func_list.append(orbit_poly_system([0, 1, 3, -1, -2, -5]))
# cycle (0, 6): orbit [0, 1, 4, -1, -2, 3]
func_list.append(orbit_poly_system([0, 1, 4, -1, -2, 3]))
# tail (5, 1) 7: orbit [0, 1, -1, 2, -3, 4]
func_list.append(orbit_poly_system([0, 1, -1, 2, -3, 4]))
# tail (5, 1) 7: orbit [0, 1, -1, 2, -2, 3]
func_list.append(orbit_poly_system([0, 1, -1, 2, -2, 3]))
# tail (5, 1) 8: orbit [0, 1, -3, -2, 2, -5]
func_list.append(orbit_poly_system([0, 1, -3, -2, 2, -5]))
# tail (5, 1) 7: orbit [0, 1, 5, -1, 2, 9]
func_list.append(orbit_poly_system([0, 1, 5, -1, 2, 9]))

# degree 5
# many 12(1, 6): orbit [0, 1, 3, 5, -7, -9, -11]
func_list.append(orbit_poly_system([0, 1, 3, 5, -7, -9, -11]))
# many 11(1, 6): orbit [0, -1, 2, -5, 1, -4, 3]
func_list.append(orbit_poly_system([0, -1, 2, -5, 1, -4, 3]))
# many 11(5, 2): orbit [0, -1, 3, -7, -6, -4, 5]
func_list.append(orbit_poly_system([0, -1, 3, -7, -6, -4, 5]))
# many 11(3, 7): orbit [0, 1, -2, 2, -3, -1, 3]
func_list.append(orbit_poly_system([0, 1, -2, 2, -3, -1, 3]))
# many 11(4, 3): orbit [0, -1, -2, -4, -3, -5, 3]
func_list.append(orbit_poly_system([0, -1, -2, -4, -3, -5, 3]))
# cycle (0, 8): orbit [0, 1, 7, 5, -1, 3, 8]
func_list.append(orbit_poly_system([0, 1, 7, 5, -1, 3, 8]))
# cycle (0, 8): orbit [0, 1, 8, 3, 7, 6, -1]
func_list.append(orbit_poly_system([0, 1, 8, 3, 7, 6, -1]))
# cycle (0, 8): orbit [0, 1, -1, 9, 7, 3, 6]
func_list.append(orbit_poly_system([0, 1, -1, 9, 7, 3, 6]))
# tail (6, 2): orbit [0, -1, -2, 3, 5, 6, 7]
func_list.append(orbit_poly_system([0, -1, -2, 3, 5, 6, 7]))
# tail (6, 1): orbit [0, -1, 6, 4, 8, 1, 7]
func_list.append(orbit_poly_system([0, -1, 6, 4, 8, 1, 7]))
# tail (6, 1): orbit [0, 1, 3, 2, 4, -1, 6]
func_list.append(orbit_poly_system([0, 1, 3, 2, 4, -1, 6]))

# degree 6
# many 12 (5, 4): orbit [0, 1, -9, -2, -8, -3, -7, -1]
func_list.append(orbit_poly_system([0, 1, -9, -2, -8, -3, -7, -1]))
# many 12 (5, 3): orbit [0, 1, -3, -4, -5, -1, 2, -7]
func_list.append(orbit_poly_system([0, 1, -3, -4, -5, -1, 2, -7]))
# many 12 (6, 2): orbit [0, 1, 3, 8, 9, 7, 10, 6]
func_list.append(orbit_poly_system([0, 1, 3, 8, 9, 7, 10, 6]))
# many 12 (4, 4): orbit [0, -1, -6, -2, -9, -10, -3, -8]
func_list.append(orbit_poly_system([0, -1, -6, -2, -9, -10, -3, -8]))
# many 12(4, 4): orbit [0, 1, 2, 3, 5, 8, 9, 10]
func_list.append(orbit_poly_system([0, 1, 2, 3, 5, 8, 9, 10]))
# many 12 (6, 2): orbit [0, -1, -2, -5, -7, 2, -4, -9]
func_list.append(orbit_poly_system([0, -1, -2, -5, -7, 2, -4, -9]))
# many 12 (5, 3): orbit [0, -1, -4, 4, -6, 3, -3, 1]
func_list.append(orbit_poly_system([0, -1, -4, 4, -6, 3, -3, 1]))
# cycle (1, 8): orbit [0, 1, -8, -5, -1, 2, -7, -4]
func_list.append(orbit_poly_system([0, 1, -8, -5, -1, 2, -7, -4]))
# cycle (1, 8): orbit [0, -1, 4, 1, -6, -3, -5, -2]
func_list.append(orbit_poly_system([0, -1, 4, 1, -6, -3, -5, -2]))
# cycle (0, 8): orbit [0, -1, -12, -10, -3, -13, 1, -14]
func_list.append(orbit_poly_system([0, -1, -12, -10, -3, -13, 1, -14]))
# cycle (0, 8): orbit [0, -1, 1, -10, -13, -3, -14, -12]
func_list.append(orbit_poly_system([0, -1, 1, -10, -13, -3, -14, -12]))
# cycle (0, 8): orbit [0, -1, -11, -14, -13, -10, 1, -3]
func_list.append(orbit_poly_system([0, -1, -11, -14, -13, -10, 1, -3]))
# cycle (0, 8): orbit [0, -1, -11, -14, -10, 1, -13, -3]
func_list.append(orbit_poly_system([0, -1, -11, -14, -10, 1, -13, -3]))
# tail (7, 2): orbit [0, 1, 2, 7, 6, 5, 8, 9]
func_list.append(orbit_poly_system([0, 1, 2, 7, 6, 5, 8, 9]))
# tail (7, 2): orbit [0, 1, 3, 7, 4, 2, 8, 9]
func_list.append(orbit_poly_system([0, 1, 3, 7, 4, 2, 8, 9]))
# tail (7, 1): orbit [0, 1, -2, -1, 3, 4, 6, -3]
func_list.append(orbit_poly_system([0, 1, -2, -1, 3, 4, 6, -3]))
# tail (7, 1): orbit [0, 1, 3, -2, 2, -1, -3, 4]
func_list.append(orbit_poly_system([0, 1, 3, -2, 2, -1, -3, 4]))
# tail (7, 1): orbit [0, -1, 2, 6, 7, 1, 5, 8]
func_list.append(orbit_poly_system([0, -1, 2, 6, 7, 1, 5, 8]))
# tail (7, 1): orbit [0, 1, 2, 4, 6, 7, 8, -1]
func_list.append(orbit_poly_system([0, 1, 2, 4, 6, 7, 8, -1]))
# tail (7, 1): orbit [0, 1, 3, 2, 5, 4, -1, 6]
func_list.append(orbit_poly_system([0, 1, 3, 2, 5, 4, -1, 6]))

# degree 7
# many 13(9, 1), tail (9, 1): orbit [1, 2, -8, -1, -4, -6, -2, -7] (printed without its leading 0)
func_list.append(orbit_poly_system([0, 1, 2, -8, -1, -4, -6, -2, -7]))
# many 12(6, 4): orbit [-1, -6, -2, -8, -9, -4, -5, -3] (printed without its leading 0)
func_list.append(orbit_poly_system([0, -1, -6, -2, -8, -9, -4, -5, -3]))
# many 12(7, 2): orbit [-1, -2, -3, -4, -6, -9, -7, -8] (printed without its leading 0)
func_list.append(orbit_poly_system([0, -1, -2, -3, -4, -6, -9, -7, -8]))
# many 12(5, 4): orbit [-1, -9, -7, -2, -6, -5, -8, -3] (printed without its leading 0)
func_list.append(orbit_poly_system([0, -1, -9, -7, -2, -6, -5, -8, -3]))
# many 12(6, 3): orbit [-1, -5, -4, -6, -3, -8, 1, -2] (printed without its leading 0)
func_list.append(orbit_poly_system([0, -1, -5, -4, -6, -3, -8, 1, -2]))
# many 12(0, 9): orbit [-1, -6, -7, -5, -2, -8, -3, -4] (printed without its leading 0)
func_list.append(orbit_poly_system([0, -1, -6, -7, -5, -2, -8, -3, -4]))
# many 12(1, 8): orbit [-1, -6, -8, -7, -9, -4, -2, -3] (printed without its leading 0)
func_list.append(orbit_poly_system([0, -1, -6, -8, -7, -9, -4, -2, -3]))
# many 12(0, 9): orbit [-1, 1, -6, -2, -3, -7, -4, -5] (printed without its leading 0)
func_list.append(orbit_poly_system([0, -1, 1, -6, -2, -3, -7, -4, -5]))
# cycle (0, 10): orbit [-1, 1, -2, -6, -8, -5, -4, -3] (printed without its leading 0)
func_list.append(orbit_poly_system([0, -1, 1, -2, -6, -8, -5, -4, -3]))
# cycle (1, 9): orbit [1, -7, -5, -4, -8, -1, -2, -3] (printed without its leading 0)
func_list.append(orbit_poly_system([0, 1, -7, -5, -4, -8, -1, -2, -3]))
# cycle (0, 9): orbit [1, -1, -2, -6, -3, -4, 2, -5] (printed without its leading 0)
func_list.append(orbit_poly_system([0, 1, -1, -2, -6, -3, -4, 2, -5]))
# tail (9, 1): orbit [1, 3, 5, 4, 6, -1, -3, -4] (printed without its leading 0)
func_list.append(orbit_poly_system([0, 1, 3, 5, 4, 6, -1, -3, -4]))
# tail (8, 2): orbit [-1, -7, -2, -5, -9, -4, -6, -8] (printed without its leading 0)
func_list.append(orbit_poly_system([0, -1, -7, -2, -5, -9, -4, -6, -8]))
# tail (8, 2): orbit [1, -6, 2, -2, -8, -3, -5, -1] (printed without its leading 0)
func_list.append(orbit_poly_system([0, 1, -6, 2, -2, -8, -3, -5, -1]))

# degree 8
# many 12: orbit [-1, 3, 2, -2, 1, -3, -6, -4, -7] (printed without its leading 0)
func_list.append(orbit_poly_system([0, -1, 3, 2, -2, 1, -3, -6, -4, -7]))
# many 12: orbit [1, -2, -3, -1, 3, 5, 4, 7, 6] (printed without its leading 0)
func_list.append(orbit_poly_system([0, 1, -2, -3, -1, 3, 5, 4, 7, 6]))
# many 12: orbit [-1, -2, 3, 7, 6, 1, 4, 5, 2] (printed without its leading 0)
func_list.append(orbit_poly_system([0, -1, -2, 3, 7, 6, 1, 4, 5, 2]))
# many 12: orbit [1, 4, 6, 7, -1, -2, 2, 5, 8] (printed without its leading 0)
func_list.append(orbit_poly_system([0, 1, 4, 6, 7, -1, -2, 2, 5, 8]))
# many 12: orbit [-1, 4, 6, 9, 8, 2, 3, 1, 7] (printed without its leading 0)
func_list.append(orbit_poly_system([0, -1, 4, 6, 9, 8, 2, 3, 1, 7]))
# cycle (0, 11): orbit [1, 7, 5, 8, 6, 9, 4, 2, 3] (printed without its leading 0)
func_list.append(orbit_poly_system([0, 1, 7, 5, 8, 6, 9, 4, 2, 3]))
# cycle (0, 11): orbit [1, 9, 4, 8, 6, 2, 7, 5, 3] (printed without its leading 0)
func_list.append(orbit_poly_system([0, 1, 9, 4, 8, 6, 2, 7, 5, 3]))
# cycle (0, 11): orbit [1, 3, 7, 2, 5, 8, 6, 4, 9] (printed without its leading 0)
func_list.append(orbit_poly_system([0, 1, 3, 7, 2, 5, 8, 6, 4, 9]))
# cycle (0, 11): orbit [1, -1, -5, -7, -6, -9, -8, -4, -2] (printed without its leading 0)
# DUPLICATE - conjugate by z -> -z - 2 to the many 12 map [0, 1, -2, -3, -1, 3, 5, 4, 7, 6] (earlier map) - commented out
#func_list.append(orbit_poly_system([0, 1, -1, -5, -7, -6, -9, -8, -4, -2]))
# cycle (0, 11): orbit [1, -1, -2, -3, -4, -7, -6, -5, -8] (printed without its leading 0)
func_list.append(orbit_poly_system([0, 1, -1, -2, -3, -4, -7, -6, -5, -8]))
# tail (9, 2): orbit [-1, -5, -7, -3, -8, -2, -6, -4, -9] (printed without its leading 0)
func_list.append(orbit_poly_system([0, -1, -5, -7, -3, -8, -2, -6, -4, -9]))
# tail (9, 2): orbit [1, 5, -1, 8, 2, 7, 6, 4, -2] (printed without its leading 0)
func_list.append(orbit_poly_system([0, 1, 5, -1, 8, 2, 7, 6, 4, -2]))
# tail (9, 1): orbit [1, 4, 7, -1, 10, 8, 2, 11, -2] (printed without its leading 0)
func_list.append(orbit_poly_system([0, 1, 4, 7, -1, 10, 8, 2, 11, -2]))
# tail (9, 1): orbit [1, 3, 9, 2, 7, 11, 10, -1, 8] (printed without its leading 0)
func_list.append(orbit_poly_system([0, 1, 3, 9, 2, 7, 11, 10, -1, 8]))
# tail (9, 1): orbit [1, 7, 6, -1, -2, 4, 5, 2, 8] (printed without its leading 0)
func_list.append(orbit_poly_system([0, 1, 7, 6, -1, -2, 4, 5, 2, 8]))
# tail (9, 1): orbit [1, 10, -1, 6, 7, 11, 5, 4, 8] (printed without its leading 0)
func_list.append(orbit_poly_system([0, 1, 10, -1, 6, 7, 11, 5, 4, 8]))

# degree 9
# tail (10, 1): orbit [1, -1, 6, 11, 8, 9, 10, 4, 3, 2] (printed without its leading 0)
func_list.append(orbit_poly_system([0, 1, -1, 6, 11, 8, 9, 10, 4, 3, 2]))
# tail (10, 1): orbit [1, 5, 12, 4, 9, 7, 8, 11, 3, 2] (printed without its leading 0)
func_list.append(orbit_poly_system([0, 1, 5, 12, 4, 9, 7, 8, 11, 3, 2]))
# tail (10, 1): orbit [1, 5, 7, 9, 11, -1, 8, 4, 3, 10] (printed without its leading 0)
func_list.append(orbit_poly_system([0, 1, 5, 7, 9, 11, -1, 8, 4, 3, 10]))
# tail (10, 1): orbit [1, 8, 11, 4, 10, 7, 3, 6, -1, 9] (printed without its leading 0)
func_list.append(orbit_poly_system([0, 1, 8, 11, 4, 10, 7, 3, 6, -1, 9]))
# tail (10, 1): orbit [1, 5, 4, 6, -2, 7, 10, -1, 9, 2] (printed without its leading 0)
func_list.append(orbit_poly_system([0, 1, 5, 4, 6, -2, 7, 10, -1, 9, 2]))
# cycle (1, 11): orbit [1, 3, 2, 4, 8, 9, 10, 6, 7, 5] (printed without its leading 0)
func_list.append(orbit_poly_system([0, 1, 3, 2, 4, 8, 9, 10, 6, 7, 5]))
# cycle (0, 11): orbit [-1, 2, -5, -2, 4, 1, -4, 3, -3, 5] (printed without its leading 0)
# in add_functions_special_cases_dim_1.py (its default preperiodic computation takes over 30 minutes)
#func_list.append(orbit_poly_system([0, -1, 2, -5, -2, 4, 1, -4, 3, -3, 5]))
# cycle (0, 11): orbit [1, 2, -1, 3, -5, -4, -2, 4, -6, -3] (printed without its leading 0)
func_list.append(orbit_poly_system([0, 1, 2, -1, 3, -5, -4, -2, 4, -6, -3]))
# cycle (0, 11): orbit [1, 5, -5, -3, 2, -1, -4, -2, 3, 4] (printed without its leading 0)
func_list.append(orbit_poly_system([0, 1, 5, -5, -3, 2, -1, -4, -2, 3, 4]))
# cycle (0, 11): orbit [-1, -5, -6, 4, 1, -2, -4, -3, 3, 2] (printed without its leading 0)
func_list.append(orbit_poly_system([0, -1, -5, -6, 4, 1, -2, -4, -3, 3, 2]))

# degree 10
# cycle (0, 12): orbit [1, 2, 3, -6, -11, -2, -7, 4, -9, -10, -1] (printed without its leading 0)
func_list.append(orbit_poly_system([0, 1, 2, 3, -6, -11, -2, -7, 4, -9, -10, -1]))
# cycle (0, 12): orbit [-1, 1, 2, 3, -12, -3, -10, -11, -6, -9, -8] (printed without its leading 0)
func_list.append(orbit_poly_system([0, -1, 1, 2, 3, -12, -3, -10, -11, -6, -9, -8]))
# cycle (0, 12): orbit [-1, -8, -14, -4, -6, -3, -2, -9, -11, -13, -10] (printed without its leading 0)
func_list.append(orbit_poly_system([0, -1, -8, -14, -4, -6, -3, -2, -9, -11, -13, -10]))
# cycle (0, 12): orbit [-1, -9, -2, -7, -4, 1, -6, -3, 2, 3, -8] (printed without its leading 0)
func_list.append(orbit_poly_system([0, -1, -9, -2, -7, -4, 1, -6, -3, 2, 3, -8]))
# cycle (0, 12): orbit [-1, -2, 1, -10, -13, 2, -9, -4, -11, -12, -3] (printed without its leading 0)
func_list.append(orbit_poly_system([0, -1, -2, 1, -10, -13, 2, -9, -4, -11, -12, -3]))
# tail (11, 1): orbit [-1, 2, 4, -7, -5, 1, -4, -3, -8, 3, -6] (printed without its leading 0)
func_list.append(orbit_poly_system([0, -1, 2, 4, -7, -5, 1, -4, -3, -8, 3, -6]))
# tail (11, 1): orbit [-1, 3, -9, 4, -5, 5, 2, -8, -4, 1, -6] (printed without its leading 0)
func_list.append(orbit_poly_system([0, -1, 3, -9, 4, -5, 5, 2, -8, -4, 1, -6]))
# tail (11, 1): orbit [-1, -2, 2, 1, 3, -8, -9, -6, -7, -11, -10] (printed without its leading 0)
func_list.append(orbit_poly_system([0, -1, -2, 2, 1, 3, -8, -9, -6, -7, -11, -10]))
# tail (11, 1): orbit [1, -2, 2, -6, -7, 3, 5, -5, -4, 4, -1] (printed without its leading 0)
func_list.append(orbit_poly_system([0, 1, -2, 2, -6, -7, 3, 5, -5, -4, 4, -1]))
# tail (11, 1): orbit [1, -6, -1, -2, -4, 2, -3, 3, -5, -7, 4] (printed without its leading 0)
func_list.append(orbit_poly_system([0, 1, -6, -1, -2, -4, 2, -3, 3, -5, -7, 4]))

# degree 11
# cycle (0, 13): orbit [1, 7, 4, -2, 11, 6, -4, -1, 12, 9, 8, 10] (printed without its leading 0)
func_list.append(orbit_poly_system([0, 1, 7, 4, -2, 11, 6, -4, -1, 12, 9, 8, 10]))
# cycle (0, 13): orbit [1, 8, -3, 6, -1, 4, 3, 2, 7, -4, 5, -2] (printed without its leading 0)
func_list.append(orbit_poly_system([0, 1, 8, -3, 6, -1, 4, 3, 2, 7, -4, 5, -2]))
# cycle (0, 13): orbit [1, 8, 6, 3, 4, 9, 7, -1, 2, 5, 10, -2] (printed without its leading 0)
func_list.append(orbit_poly_system([0, 1, 8, 6, 3, 4, 9, 7, -1, 2, 5, 10, -2]))
# cycle (0, 13): orbit [1, 6, 2, 8, 10, 9, 5, 4, -2, 3, -1, 7] (printed without its leading 0)
func_list.append(orbit_poly_system([0, 1, 6, 2, 8, 10, 9, 5, 4, -2, 3, -1, 7]))
# tail (12, 1): orbit [-1, -5, -7, -2, -8, -11, 3, -6, 1, -10, -9, 2] (printed without its leading 0)
func_list.append(orbit_poly_system([0, -1, -5, -7, -2, -8, -11, 3, -6, 1, -10, -9, 2]))
# tail (12, 1): orbit [1, -10, 2, -6, -12, -4, -1, -3, 3, -5, -11, -9] (printed without its leading 0)
func_list.append(orbit_poly_system([0, 1, -10, 2, -6, -12, -4, -1, -3, 3, -5, -11, -9]))
# tail (12, 1): orbit [-1, -7, -2, 1, -9, -12, -6, 3, -11, -8, -10, 4] (printed without its leading 0)
func_list.append(orbit_poly_system([0, -1, -7, -2, 1, -9, -12, -6, 3, -11, -8, -10, 4]))
# tail (12, 1): orbit [-1, -8, 1, -2, -4, -9, -7, 2, -10, -11, -12, -6] (printed without its leading 0)
func_list.append(orbit_poly_system([0, -1, -8, 1, -2, -4, -9, -7, 2, -10, -11, -12, -6]))

# degree 12
# cycle (0, 14): orbit [-1, -6, 7, -7, -8, 4, 6, -3, 5, -4, 1, 3, -5] (printed without its leading 0)
func_list.append(orbit_poly_system([0, -1, -6, 7, -7, -8, 4, 6, -3, 5, -4, 1, 3, -5]))
# cycle (0, 14): orbit [1, 4, -4, 5, 7, -3, 8, 2, -6, 9, -7, -5, 6] (printed without its leading 0)
func_list.append(orbit_poly_system([0, 1, 4, -4, 5, 7, -3, 8, 2, -6, 9, -7, -5, 6]))
# cycle (0, 14): orbit [1, 10, -3, 8, 6, 4, -6, 7, -4, -5, -2, 9, -1] (printed without its leading 0)
func_list.append(orbit_poly_system([0, 1, 10, -3, 8, 6, 4, -6, 7, -4, -5, -2, 9, -1]))
# cycle (0, 14): orbit [-1, 6, -5, -7, -2, 5, -6, 4, -8, -3, 3, 7, -4] (printed without its leading 0)
func_list.append(orbit_poly_system([0, -1, 6, -5, -7, -2, 5, -6, 4, -8, -3, 3, 7, -4]))
# tail (13, 1): orbit [1, 10, 13, 3, 6, 9, 2, 5, 12, -1, 4, 11, -2] (printed without its leading 0)
func_list.append(orbit_poly_system([0, 1, 10, 13, 3, 6, 9, 2, 5, 12, -1, 4, 11, -2]))
# tail (13, 1): orbit [1, 9, -1, -6, -2, 5, 4, 8, 3, 6, -4, -7, 7] (printed without its leading 0)
func_list.append(orbit_poly_system([0, 1, 9, -1, -6, -2, 5, 4, 8, 3, 6, -4, -7, 7]))
# tail (13, 1): orbit [1, 3, -3, -5, -2, 6, 4, -4, 8, 10, 2, 5, 9] (printed without its leading 0)
func_list.append(orbit_poly_system([0, 1, 3, -3, -5, -2, 6, 4, -4, 8, 10, 2, 5, 9]))
# tail (13, 1): orbit [1, -12, -6, -15, -4, -3, -1, -8, -13, -11, -2, -5, -10] (printed without its leading 0)
func_list.append(orbit_poly_system([0, 1, -12, -6, -15, -4, -3, -1, -8, -13, -11, -2, -5, -10]))

# degree 13
# cycle (0, 15): orbit [-1, -3, -2, -13, 1, -12, -10, -11, -5, -7, -8, -6, -9, -4] (printed without its leading 0)
func_list.append(orbit_poly_system([0, -1, -3, -2, -13, 1, -12, -10, -11, -5, -7, -8, -6, -9, -4]))
# cycle (0, 15): orbit [-1, 1, 3, 10, 13, 6, 5, 11, 9, 14, 2, 4, 12, 7] (printed without its leading 0)
func_list.append(orbit_poly_system([0, -1, 1, 3, 10, 13, 6, 5, 11, 9, 14, 2, 4, 12, 7]))
# cycle (0, 15): orbit [1, -3, 2, 8, 7, -5, -4, -1, 5, 4, -2, 6, 3, 10] (printed without its leading 0)
func_list.append(orbit_poly_system([0, 1, -3, 2, 8, 7, -5, -4, -1, 5, 4, -2, 6, 3, 10]))
# cycle (0, 15): orbit [1, 9, 8, 10, 12, 6, 11, 2, 5, 4, -2, -3, 13, -1] (printed without its leading 0)
func_list.append(orbit_poly_system([0, 1, 9, 8, 10, 12, 6, 11, 2, 5, 4, -2, -3, 13, -1]))
# tail (14, 1): orbit [-1, -2, -4, -12, -14, -8, -10, -3, -5, -7, -13, -11, 1, -6] (printed without its leading 0)
func_list.append(orbit_poly_system([0, -1, -2, -4, -12, -14, -8, -10, -3, -5, -7, -13, -11, 1, -6]))
# tail (14, 1): orbit [1, 7, -3, -1, 8, 2, 3, 5, -5, 4, 10, -4, 6, -6] (printed without its leading 0)
func_list.append(orbit_poly_system([0, 1, 7, -3, -1, 8, 2, 3, 5, -5, 4, 10, -4, 6, -6]))
# tail (14, 1): orbit [1, 6, 9, 15, 2, -1, 4, 12, 10, 13, 11, 3, 14, 8] (printed without its leading 0)
func_list.append(orbit_poly_system([0, 1, 6, 9, 15, 2, -1, 4, 12, 10, 13, 11, 3, 14, 8]))

maps.extend(func_list, cites)


my_session.commit()

###########################################
# postcritically finite (PCF) quartic polynomials over QQ
# Fraser, On PCF polynomials (PhD dissertation, Fraser2024), Theorem 4.9: exactly
# 16 conjugacy classes, Table 4.1. The six bicritical classes are entered in the
# Table 4.2 form (critical points moved to 0 and 1), which the dissertation gives
# as conjugate to the Table 4.1 representatives.
# Every class is kept, even when its rational preperiodic graph repeats one
# already in the table: this is a complete classification of PCF maps (the site
# generator still shows one function per graph). A map conjugate to one already
# in the database adds no new function, only this citation.

cites = ['Fraser2024']
P = ProjectiveSpace(QQ,1,'x,y')
x,y = P.gens()

func_list = []

# unicritical: z^4
func_list.append(DynamicalSystem([x**4, y**4]))
# unicritical: -z^4 + 1
func_list.append(DynamicalSystem([-x**4 + y**4, y**4]))
# unicritical: -2z^4 + 1
func_list.append(DynamicalSystem([-2*x**4 + y**4, y**4]))
# bicritical (Table 4.2): -3z^4 + 4z^3
func_list.append(DynamicalSystem([-3*x**4 + 4*x**3*y, y**4]))
# bicritical (Table 4.2): 3z^4 - 4z^3 + 1
func_list.append(DynamicalSystem([3*x**4 - 4*x**3*y + y**4, y**4]))
# bicritical (Table 4.2): z^4 - 4/3z^3 + 4/3
func_list.append(DynamicalSystem([x**4 - QQ(4)/3*x**3*y + QQ(4)/3*y**4, y**4]))
# bicritical (Table 4.2): -z^4 + 4/3z^3 + 1
func_list.append(DynamicalSystem([-x**4 + QQ(4)/3*x**3*y + y**4, y**4]))
# bicritical (Table 4.2): 4z^4 - 16/3z^3 + 4/3
func_list.append(DynamicalSystem([4*x**4 - QQ(16)/3*x**3*y + QQ(4)/3*y**4, y**4]))
# bicritical (Table 4.2): -4z^4 + 16/3z^3
func_list.append(DynamicalSystem([-4*x**4 + QQ(16)/3*x**3*y, y**4]))
# tricritical: z^4 - 2z^2 + 1
func_list.append(DynamicalSystem([x**4 - 2*x**2*y**2 + y**4, y**4]))
# tricritical: 2z^4 - 4z^2 + 1
func_list.append(DynamicalSystem([2*x**4 - 4*x**2*y**2 + y**4, y**4]))
# tricritical: z^4 - 2z^2
func_list.append(DynamicalSystem([x**4 - 2*x**2*y**2, y**4]))
# tricritical: 1/3z^4 + 4/3z
func_list.append(DynamicalSystem([QQ(1)/3*x**4 + QQ(4)/3*x*y**3, y**4]))
# tricritical: 4z^4 - 4z^2
func_list.append(DynamicalSystem([4*x**4 - 4*x**2*y**2, y**4]))
# tricritical: 4z^4 - 4z^2 + 1
func_list.append(DynamicalSystem([4*x**4 - 4*x**2*y**2 + y**4, y**4]))
# tricritical, Chebyshev T_4: 8z^4 - 8z^2 + 1
func_list.append(DynamicalSystem([8*x**4 - 8*x**2*y**2 + y**4, y**4]))

maps.extend(func_list, cites)


###########################################
# Gontmacher-Hutz-Jorgenson-Srimani-Xu, arXiv:2007.15483 / GHJSX2021, Sections 6 and 7:
# rational preperiodic graph structures over QQ of the maps with a nontrivial
# automorphism group in degrees 3 and 4. For the families with one parameter the
# paper classifies the structures by a parametrization of the parameter; for the
# others it gives a census table labeled by parameter values. Only the structures
# not already in the database (over QQ, same degree, polynomial or not) are added,
# each once: checked in Sage on 2026-10-08 against the database graphs, isomorphism
# classes as unlabeled directed graphs. For a parametrized structure the parameter
# of smallest height found is used (t ranging over p/q with |p|, |q| <= 4, plus a
# grid with |p|, |q| <= 6); for a table structure, the paper's parameters. G_1 of the
# C_3 family (a point on the elliptic curve y^2 - y = x^3 - 1) is a = 343/342 (t = 1/7).
# Each comment gives the family, the parameter(s) and the number of rational
# preperiodic points.

cites = ['GHJSX2021']
P = ProjectiveSpace(QQ,1,'x,y')
x,y = P.gens()

def ghjsx_3_C3(a): return DynamicalSystem([x**3 + a*y**3, a*x**2*y])
def ghjsx_3_D2f(a): return DynamicalSystem([a*x**2*y + y**3, x**3 + a*x*y**2])
def ghjsx_3_D2g(a): return DynamicalSystem([a*x**2*y - y**3, x**3 - a*x*y**2])
def ghjsx_3_C2f(a, b): return DynamicalSystem([x**3 + a*x*y**2, b*x**2*y + y**3])
def ghjsx_3_C2g(a, b): return DynamicalSystem([a*x**2*y + y**3, x**3 + b*x*y**2])
def ghjsx_4_C4(k): return DynamicalSystem([x**4 + y**4, k*x**3*y])
def ghjsx_4_D3(k): return DynamicalSystem([x**4 + k*x*y**3, k*x**3*y + y**4])
def ghjsx_4_C3(k1, k2): return DynamicalSystem([x**4 + k1*x*y**3, k2*x**3*y + y**4])
def ghjsx_4_C2(k1, k2, k3): return DynamicalSystem([x**4 + k1*x**2*y**2 + y**4, k2*x**3*y + k3*x*y**3])

func_list = []

# degree 4, (z^4 + k1 z)/(k2 z^3 + 1)
func_list.append(ghjsx_4_C3(QQ(0), QQ(1)/2))  # (0, 1/2): 2 points

maps.extend(func_list, cites)


my_session.commit()

###########################################
# Doyle-Hindes Examples
# arXiv:2510.14067 / DoHi2025, Table 1 (Theorem 1.1 and its corollary): the 12 nonempty
# skeletons of PrePer(x^d + c, K) for algebraic integers c and large d. One map x^d + c
# for each, found 2026-10-12 from the conditions in the proofs (arXiv:2408.14657,
# Section 4: c built from roots of unity; (1)a from c = y - y^d): smallest field, then
# smallest d. The 12 are split by degree over the quadratic, cubic and higher degree
# polynomial files; the full list is in the higher degree file.
# All 12 (zeta_n a primitive n-th root of unity, the generator v of the field below):
#  (1)a    x^3 - 6                     QQ          (cubic file)
#  (2)b    x^2 - 1                     QQ          (quadratic file)
#  (1,1)   x^2 + 1                     Q(zeta_3)   (quadratic file)
#  (2)a    x^4 + 1                     Q(zeta_3)
#  (1)c    x^6 + zeta_3^2              Q(zeta_3)
#  (2,2)   x^7 + zeta_12^3 - zeta_12   Q(zeta_12)
#  (2,1,1) x^11 - zeta_12^3            Q(zeta_12)
#  (1)d    x^6 + zeta_3                Q(zeta_9)
#  (3)     x^7 + zeta_9^5 + zeta_9^2   Q(zeta_9)
#  (1)b    x^4 - zeta_16^4 - 1         Q(zeta_16)
#  (1)e    x^6 + zeta_3                Q(zeta_36)
#  (2)c    x^6 - 1                     Q(zeta_36)
# The first five were verified with Sage's full preperiodic computation. The last seven (fields
# of degree 4 to 12) are in add_functions_special_cases_dim_1.py: Sage's
# rational_preperiodic_graph did not finish in 30 minutes for any of them, so that file computes
# their preperiodic points completely (periods by reduction modulo primes of K, then the
# dynatomic polynomials and preimages over K), and all match the paper's Table 1.

cites = ['DoHi2025']
R = PolynomialRing(QQ, 't')
t = R.gen()
func_list = []
for poly, d, c_of in [(t**2 + t + 1, 4, lambda v: QQ(1)),  # (2)a, Q(zeta_3)
                      (t**2 + t + 1, 6, lambda v: -v - 1),  # (1)c, zeta_3^2
                      # in add_functions_special_cases_dim_1.py:
                      #(t**4 - t**2 + 1, 7, lambda v: v**3 - v),  # (2,2), Q(zeta_12)
                      #(t**4 - t**2 + 1, 11, lambda v: -v**3),  # (2,1,1)
                      #(t**6 + t**3 + 1, 6, lambda v: v**3),  # (1)d, Q(zeta_9)
                      #(t**6 + t**3 + 1, 7, lambda v: v**5 + v**2),  # (3)
                      #(t**8 + 1, 4, lambda v: -v**4 - 1),  # (1)b, Q(zeta_16)
                      #(t**12 - t**6 + 1, 6, lambda v: v**6 - 1),  # (1)e, Q(zeta_36)
                      #(t**12 - t**6 + 1, 6, lambda v: QQ(-1)),  # (2)c
                      ]:
    K0 = NumberField(poly, 'v')
    c0 = c_of(K0.gen())
    K, phi = normalize_field_NF(K0)
    P = ProjectiveSpace(K, 1, 'x,y')
    x, y = P.gens()
    func_list.append(DynamicalSystem([x**d + phi(c0)*y**d, y**d]))

maps.extend(func_list, cites)


###########################################
# Gareth Smith Examples
# Smith2026: submitted through the Dynabase comments/submission form Dec 2026.
# Polynomials over QQ with many rational preperiodic points, each entered as
# f(z) = N(z)/D -> [N(x,y), D*y^d]

cites = ['Smith2026']
P = ProjectiveSpace(QQ,1,'x,y')
x,y = P.gens()

func_list = []

# d=4, 15 points (record was 11), cycles 1, 2, max tail 2
func_list.append(DynamicalSystem([-x**4 + 46*x**3*y - 671*x**2*y**2 + 3146*x*y**3 + 120*y**4, 120*y**4]))

# d=4, 15 points (ties the map above), a different graph: 5 fixed points (incl. infinity), max tail 1;
func_list.append(DynamicalSystem([41*10080*y**4 - (x**2 - 529*y**2)*(x**2 - 1681*y**2), 10080*y**4]))

# d=5, 16 points (record was 14), cycles 1, 2, max tail 2
func_list.append(DynamicalSystem([x**5 - 125*x**3*y**2 + 3004*x*y**4, 720*y**5]))

# d=6, 19 points (record was 15), fixed points only, max tail 1
func_list.append(DynamicalSystem([2*508939200*y**6 - (x**2 - 4*y**2)*(x**2 - 5041*y**2)*(x**2 - 5329*y**2), 508939200*y**6]))

# d=8, 19 points (record was 17), fixed points only, max tail 1
func_list.append(DynamicalSystem([-x**8 + 1326*x**6*y**2 - 553809*x**4*y**4 + 72754084*x**2*y**6 - 1795752000*y**8, 60540480*y**8]))

# d=12, 25 points (record was 21), fixed points only, max tail 1
func_list.append(DynamicalSystem([-151*22480098186558684672000*y**12 - (x**2 - 22**2*y**2)*(x**2 - 61**2*y**2)*(x**2 - 86**2*y**2)*(x**2 - 127**2*y**2)*(x**2 - 140**2*y**2)*(x**2 - 151**2*y**2), 22480098186558684672000*y**12]))

# d=13, 24 points (record was 22), cycles 1, 2, max tail 3
func_list.append(DynamicalSystem([11*x**13 - 5369*x**11*y**2 + 993993*x**9*y**4 - 87119747*x**7*y**6 + 3623676056*x**5*y**8 - 59960684784*x**3*y**10 + 187190576640*x*y**12, 43589145600*y**13]))

# Gareth Smith, "Rational preperiodic points of polynomials: constructions and computations"
# (manuscript, Dec 2026; software Zenodo 10.5281/zenodo.25102151): Table 4 (many points),
# Appendix B (cycles of period d + 3) and Appendix C (tails of length d + 2 to a fixed point).
# All 42 maps checked in Sage 2026-12-11. Maps conjugate over QQ to a stored map are active,
# so the stored map gets the citation (add_function_NF finds the conjugate); the two with a
# stored graph but no conjugate are commented out as DUPLICATE. Degrees 2 and 3 are in the
# quadratic and cubic files (all conjugate to stored maps: Table 4 d=2 is function
# 12, x^2 - 29/16, d=3 is 128, Benedetto2009; cycles d=2, 3 are 12 and 86;
# tails d=2, 3 are 5 and 75).
# Comments give (points, longest cycle, longest tail), infinity included.

R = PolynomialRing(QQ, 'z')
z = R.gen()

def smith_system(f):
    """the dynamical system [F(x,y), y^d] on P^1 of the polynomial f of degree d"""
    d = f.degree()
    return DynamicalSystem([sum(c*x**i*y**(d - i) for i, c in enumerate(f.list())), y**d])

def smith_cycle_system(nodes):
    """the polynomial sending each node to the next and the last to the first"""
    n = len(nodes)
    return smith_system(R.lagrange_polynomial([(nodes[i], nodes[(i + 1) % n]) for i in range(n)]))

def smith_tail_system(nodes):
    """the polynomial sending each node to the next, the last node fixed"""
    n = len(nodes)
    return smith_system(R.lagrange_polynomial([(nodes[i], nodes[min(i + 1, n - 1)]) for i in range(n)]))

# Table 4 (many points); d = 4, 5, 6, 8, 12 are the maps above (conjugate over QQ, already cited)
# d=7: (16, 1, 1)
func_list.append(smith_system((z**7 - 1659*z**5 + 760179*z**3 - 85914361*z)/19353600))
# d=9: (20, 2, 1)
func_list.append(smith_system((-z**9 + 20730*z**7 - 139725633*z**5 + 336534863320*z**3 - 182883894939216*z)/17057702188800))
# d=10: (21, 1, 1)
func_list.append(smith_system((-z**10 + 243715*z**8 - 20072638563*z**6 + 643387822195585*z**4 - 7735064808206280736*z**2 - 325275916820357063151360)/1137454540721601822720))
# d=11: (23, 1, 1), record (was 20)
func_list.append(smith_system((53*z**11 - 23376*z**10 - 12916895*z**9 + 5697081840*z**8 + 1063849843839*z**7 - 469217999048688*z**6 - 34099554576366005*z**5 + 15039833731643994960*z**4 + 409958434834932879008*z**3 - 180814874956630018484736*z**2 - 1328184331260503807059200*z + 718750157050588688847360000)/301425453291224483020800))
# d=13: (27, 1, 1), record (was 24)
func_list.append(smith_system((-3*z**13 - 8126*z**12 + 210393*z**11 + 569884506*z**10 - 5528079009*z**9 - 14973723342378*z**8 + 66795924414579*z**7 + 180927893930956318*z**6 - 364812782386563288*z**5 - 988156223224404426096*z**4 + 756644589516359086128*z**3 + 2049497978136644644625376*z**2 - 288031904965120314028800*z - 1328202253507450172200025600)/202320883679028162048000))
# d=14: (23, 1, 2)
func_list.append(smith_system((-z**14 + 910*z**12 - 319137*z**10 + 55206580*z**8 - 4958201248*z**6 + 219974751360*z**4 - 3933522756864*z**2 + 14370548774400)/926269344000))
# d=15: (24, 2, 2)
func_list.append(smith_system((-z**15 + 875*z**13 - 303667*z**11 + 53504425*z**9 - 5092357088*z**7 + 256527980800*z**5 - 6148317855744*z**3 + 50357757542400*z)/2778808032000))

# Appendix B, cycles of period d + 3 (d = 5, 7-15) or d + 2 (d = 4, 6), as ordered nodes
# d=4: (7, 6, 0) conjugate over QQ to function 256 (Hutz2026): only adds the citation
func_list.append(smith_cycle_system([0, 5, 2, 3, 6, 1]))
# d=5: (9, 8, 0) conjugate over QQ to function 266 (Hutz2026): only adds the citation
func_list.append(smith_cycle_system([0, 2, 8, 7, 1, 3, 9, 5]))
# DUPLICATE - d=6: (9, 8, 0) graph of functions 281-284 (Hutz2026), not conjugate to them
#func_list.append(smith_cycle_system([0, 3, 4, 2, 7, 5, 8, 1]))
# d=7: (11, 10, 0) conjugate over QQ to function 300 (Hutz2026): only adds the citation
func_list.append(smith_cycle_system([0, 3, 4, 5, 1, 8, 7, 9, 6, 2]))
# d=8: (12, 11, 0) conjugate over QQ to function 307 (Hutz2026): only adds the citation
func_list.append(smith_cycle_system([0, 1, 5, 7, 6, 9, 10, 8, 4, 2, 3]))
# d=9: (14, 12, 0)
func_list.append(smith_cycle_system([2, -6, -9, -4, 7, -5, -2, 6, 9, 4, -7, 5]))
# d=10: (14, 13, 0)
func_list.append(smith_cycle_system([0, 7, 5, 3, 4, 8, 10, 11, 9, 12, 15, 6, 1]))
# d=11: (16, 14, 0)
func_list.append(smith_cycle_system([1, -3, 7, -8, -2, 5, -6, -1, 3, -7, 8, 2, -5, 6]))
# d=12: (16, 15, 0)
func_list.append(smith_cycle_system([0, 9, 13, 11, 5, 2, 3, 1, 6, 7, 14, 12, 15, 10, 4]))
# d=13: (18, 16, 0)
func_list.append(smith_cycle_system([-8, 4, 3, 1, 6, -2, -5, -7, 8, -4, -3, -1, -6, 2, 5, 7]))
# d=14: (18, 17, 0)
func_list.append(smith_cycle_system([0, 2, 5, 6, 3, 7, 4, 1, 8, 13, 10, 9, 14, 11, 12, 15, 16]))
# d=15: (20, 18, 0)
func_list.append(smith_cycle_system([-11, 2, 3, -1, -6, 4, 5, 10, -7, 11, -2, -3, 1, 6, -4, -5, -10, 7]))

# Appendix C, tails of length d + 2 (d >= 5) or d + 1 (d = 4) ending at a fixed point, as ordered nodes
# d=4: (7, 1, 5) conjugate over QQ to function 258 (Hutz2026): only adds the citation
func_list.append(smith_tail_system([3, 2, 4, 1, 5, 0]))
# d=5: (9, 1, 7)
func_list.append(smith_tail_system([0, 6, 2, 7, 1, 3, 10, 9]))
# d=6: (10, 1, 8)
func_list.append(smith_tail_system([1, 8, 5, 2, 9, 0, 3, 7, 4]))
# DUPLICATE - d=7: (11, 1, 9) graph of function 303 (Hutz2026), not conjugate to it
#func_list.append(smith_tail_system([0, 7, 2, 6, 8, 3, 4, 5, 9, 1]))
# d=8: (12, 1, 10)
func_list.append(smith_tail_system([5, 2, 3, 7, 1, 10, 4, 8, 9, 11, 0]))
# d=9: (13, 1, 11)
func_list.append(smith_tail_system([8, 2, 3, 10, 1, 12, 5, 6, 4, 11, 13, 0]))
# d=10: (14, 1, 12)
func_list.append(smith_tail_system([1, 8, 5, 11, 12, 3, 2, 7, 4, 6, 9, 13, 0]))
# d=11: (15, 1, 13)
func_list.append(smith_tail_system([1, 12, 6, 8, 13, 2, 11, 3, 14, 9, 4, 7, 15, 0]))
# d=12: (16, 1, 14)
func_list.append(smith_tail_system([5, 6, 9, 12, 14, 15, 8, 7, 4, 1, 13, 3, 10, 2, 0]))
# d=13: (17, 1, 15)
func_list.append(smith_tail_system([2, 12, 8, 5, 13, 7, 9, 3, 15, 6, 14, 11, 1, 4, 10, 0]))
# d=14: (18, 1, 16)
func_list.append(smith_tail_system([13, 10, 11, 7, 1, 14, 16, 2, 8, 3, 15, 6, 5, 12, 4, 17, 0]))
# d=15: (19, 1, 17)
func_list.append(smith_tail_system([14, 18, 12, 1, 6, 7, 8, 2, 4, 13, 5, 3, 11, 15, 16, 17, 0, 19]))

maps.extend(func_list, cites)


# Smith2026, second batch (sent 2026-12-16, from Gareth Smith): degree 7 and 9 polynomials
# over QQ, each with a rational preperiodic graph not stored for its degree over QQ.
# New most rational points for degree 7
# Comments give (points, longest cycle, longest tail), infinity included.
cites = ['Smith2026']
func_list = []
P = ProjectiveSpace(QQ, 1, 'x,y')
x, y = P.gens()
# (-3*x^7 + 14*x^6 + 798*x^5 - 3724*x^4 - 53067*x^3 + 247646*x^2 + 657072*x - 243936)/604800: (17, 1, 2), periodic 8, largest component 8
func_list.append(DynamicalSystem([-3*x**7 + 14*x**6*y + 798*x**5*y**2 - 3724*x**4*y**3 - 53067*x**3*y**4 + 247646*x**2*y**5 + 657072*x*y**6 - 243936*y**7, 604800*y**7]))
# (3*x^7 + 44*x^6 - 546*x^5 - 8008*x^4 + 24843*x^3 + 364364*x^2 - 24300*x - 4791600)/302400: (16, 1, 1), periodic 8, largest component 7
func_list.append(DynamicalSystem([3*x**7 + 44*x**6*y - 546*x**5*y**2 - 8008*x**4*y**3 + 24843*x**3*y**4 + 364364*x**2*y**5 - 24300*x*y**6 - 4791600*y**7, 302400*y**7]))
# (-8*x^7 + 119*x^6 + 1456*x^5 - 21658*x^4 - 66248*x^3 + 985439*x^2 + 871200*x - 963900)/806400: (16, 1, 1), periodic 8, largest component 7
func_list.append(DynamicalSystem([-8*x**7 + 119*x**6*y + 1456*x**5*y**2 - 21658*x**4*y**3 - 66248*x**3*y**4 + 985439*x**2*y**5 + 871200*x*y**6 - 963900*y**7, 806400*y**7]))
# (-17*x^9 + 16*x^8 + 22542*x^7 - 21216*x^6 - 9414753*x^5 + 8860944*x^4 + 1236819428*x^3 - 1164065344*x^2 - 4798080000*x + 23888793600)/20583763200: (20, 1, 2), periodic 10, largest component 10
func_list.append(DynamicalSystem([-17*x**9 + 16*x**8*y + 22542*x**7*y**2 - 21216*x**6*y**3 - 9414753*x**5*y**4 + 8860944*x**4*y**5 + 1236819428*x**3*y**6 - 1164065344*x**2*y**7 - 4798080000*x*y**8 + 23888793600*y**9, 20583763200*y**9]))

maps.extend(func_list, cites)


# add them all: computed in parallel, written in order (functions/parallel_load.py)
add_maps_NF(maps, my_session, my_cursor, log_file=log_file)


my_session.commit()
log_file.close()

#my_session.close()
