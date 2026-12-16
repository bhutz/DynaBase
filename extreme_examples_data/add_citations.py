# ****************************************************************************
#       Copyright (C) 2023 Ben Hutz <benjamin.hutz@slu.edu>
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#                  https://www.gnu.org/licenses/
# ****************************************************************************

# run on its own: sage -c 'load("extreme_examples_data/add_citations.py")'   (from the repo root)
import os
import sys
# the repository: set by the driver, otherwise the working directory
DYNABASE_ROOT = os.environ.get('DYNABASE_ROOT') or os.getcwd()
if not os.path.isfile(os.path.join(DYNABASE_ROOT, 'connect.py')):
    raise RuntimeError(DYNABASE_ROOT + ' is not the Dynabase repository: run from its root, or set DYNABASE_ROOT')
load_attach_path(DYNABASE_ROOT)
sys.path.append(DYNABASE_ROOT)

###################################
###connect to database

load("connect.py")

#returns
# my_session - database connection
# my_cursor - cursor to my_session

path_to_log = os.path.join(DYNABASE_ROOT, "citations_log.txt")
log_file = open(path_to_log, 'w', 1)

from citations.citations_helper import add_citation

#########################


bibliography=[]
bibliography.append(['AMT2020', ['Jacqueline Anderson', 'Michelle Manes', 'Bella Tobin'], 'Open Book Ser.', 2020,\
    'Jacqueline Anderson, Michelle Manes, and Bella Tobin. Cubic post-critically finite polynomials defined over Q. In ANTS XIV - Proceedings of the Fourteenth Algorithmic Number Theory Symposium, volume 4 of Open Book Ser., pages 23--38. Math. Sci. Publ., Berkeley, CA, 2020.',\
    'MR4235104'])
bibliography.append(['BCE2015', ['Jérémy Blanc', 'Jung Kyu Canci', 'Noam D. Elkies'], 'Int. Math. Res. Not. IMRN', 2015,\
    'Jérémy Blanc, Jung Kyu Canci, and Noam D. Elkies. Moduli spaces of quadratic rational maps with a marked periodic point of small order. Int. Math. Res. Not. IMRN, 2015(23):12459--12489, 2015.',\
    'MR3431627'])
bibliography.append(['BCHKW2014', ['Robert L. Benedetto', 'Ruqian Chen', 'Trevor Hyde', 'Yordanka Kovacheva', 'Colin White'],\
    'Exp. Math.', 2014,\
    'Robert L. Benedetto, Ruqian Chen, Trevor Hyde, Yordanka Kovacheva, and Colin White. Small dynamical heights for quadratic polynomials and rational functions. Exp. Math., 23(4):433--447, 2014.',\
    'MR3277939'])
bibliography.append(['Benedetto2009',['Robert Benedetto', 'Ben Dickman', 'Sasha Joseph', 'Ben Krause', 'Dan Rubin', 'Xinwen Zhou'],\
    'Involve', 2009,\
    'Robert Benedetto, Ben Dickman, Sasha Joseph, Ben Krause, Dan Rubin, and Xinwen Zhou. Computing points of small height for cubic polynomials. Involve, 2:37--64, 2009.',\
    'MR2501344'])
bibliography.append(['BM2012', ['Nils Bruin', 'Alex Molnar'], 'LMS J. Comput. Math.', 2012,\
    'Nils Bruin, Alex Molnar. Minimal models for rational functions in a dynamical setting. LMS J. Comput. Math. 15 (2012) 400--417.',\
    'MR3015733'])
bibliography.append(['BS2026', ['Hasan Bilgili', 'Mohammad Sadek'], 'arXiv preprint', 2026,\
    'Hasan Bilgili and Mohammad Sadek. Rational preperiodic points of quadratic rational maps over Q with nonabelian automorphism groups. arXiv:2603.06203, 2026.',\
    None])
bibliography.append(['Chang2006', ['Jianming Chang'], 'J. Math. Anal. Appl.', 2006,\
    'Jianming Chang. Polynomials without repelling periodic point of given period. J. Math. Anal. Appl., 324:1--13, 2006.',\
    'MR2262451'])
bibliography.append(['CV2017', ['Jung Kyu Canci', 'Solomon Vishkautsan'], 'Int. J. Number Theory', 2017,\
    'Jung Kyu Canci and Solomon Vishkautsan. Quadratic maps with a periodic critical point of period 2. Int. J. Number Theory, 13(6):1393--1417, 2017.',\
    'MR3656200'])
bibliography.append(['DoHy2025', ['John R. Doyle', 'Trevor Hyde'], 'Trans. Amer. Math. Soc.', 2025,\
    'John R. Doyle and Trevor Hyde. Polynomials with many rational preperiodic points. Trans. Amer. Math. Soc., 378(8):5981--6011, 2025.',\
    'MR4929863'])
bibliography.append(['DoHi2025', ['John R. Doyle', 'Wade Hindes'], 'arXiv preprint', 2025,\
    'John R. Doyle and Wade Hindes. Preperiodic integers for x^d+c in large degree. arXiv:2510.14067, 2025.',\
    None])
bibliography.append(['Dickson1958', ['Leonard Eugene Dickson'], 'Dover Publications', 1958,\
    'Leonard Eugene Dickson. Linear Groups: With an Exposition of the Galois Field Theory. Dover Publications, New York, 1958.',\
    'MR0104735'])
bibliography.append(['Doyle2014', ['John R. Doyle', 'Xander Faber', 'David Krumm'], 'New York J. Math.', 2014,\
    'John R. Doyle, Xander Faber, and David Krumm. Preperiodic points for quadratic polynomials over quadratic fields. New York J. Math., 20:507--605, 2014.',\
    'MR3218788'])
bibliography.append(['Doyle2018', ['John R. Doyle'], 'Math. Z.', 2018,\
    'John R. Doyle. Preperiodic points for quadratic polynomials with small cycles over quadratic fields. Math. Z., 289(1-2):729--786, 2018.',\
    'MR3803810'])
bibliography.append(['Doyle2020', ['John R. Doyle'], 'Acta Arith.', 2020,\
    'John R. Doyle. Preperiodic points for quadratic polynomials over cyclotomic quadratic fields. Acta Arith., 196(3):219--268, 2020.',\
    'MR4161298'])
bibliography.append(['dFH2018', ['Joao Alberto de Faria', 'Benjamin Hutz'], 'J. Algebra Appl.', 2018,\
    'Joao Alberto de Faria and Benjamin Hutz. Automorphism groups and invariant theory on PN. J. Algebra Appl., 17:1850162, 38 pp., 2018.',\
    'MR3846410'])
bibliography.append(['FMV2015', ['Xander Faber', 'Michelle Manes', 'Bianca Viray'], 'J. Algebra', 2015,\
    'Xander Faber, Michelle Manes, and Bianca Viray. Computing conjugating sets and automorphism groups of rational functions. J. Algebra, 423:1161--1190, 2015.',\
    'MR3283753'])
bibliography.append(['FN1997', ['Masayo Fujimura', 'Kiyoko Nishizawa'], 'Proceedings of ISSAC 1997', 1997,\
    'Masayo Fujimura and Kiyoko Nishizawa. Moduli spaces and symmetry loci of polynomial maps. In Proceedings of the 1997 International Symposium on Symbolic and Algebraic Computation (Kihei, HI), pages 342--348. ACM, New York, 1997.',\
    'MR1810003'])
bibliography.append(['Fraser2024',['Benjamin Fraser'], 'PhD thesis, York University', 2024,\
    'Benjamin Fraser. On PCF polynomials. PhD thesis, York University, Toronto, 2024.',\
    None])
bibliography.append(['GHJSX2021', ['Brandon Gontmacher', 'Benjamin Hutz', 'Grayson Jorgenson', 'Srinjoy Srimani', 'Simon Xu'], 'New York J. Math.', 2021,\
    'Brandon Gontmacher, Benjamin Hutz, Grayson Jorgenson, Srinjoy Srimani, and Simon Xu. Automorphism loci for degree 3 and degree 4 endomorphisms of the projective line. New York J. Math., 27:1613--1702, 2021.',\
    'MR4359208'])
bibliography.append(['GHK2023',['Thomas Gauthier', 'Benjamin Hutz', 'Scott Kaschner'], 'Conform. Geom. Dyn.', 2023,\
    'Thomas Gauthier, Benjamin Hutz, and Scott Kaschner. Symmetrization of rational maps: arithmetic properties and families of Lattes maps of Pk. Conform. Geom. Dyn., 27:98--117, 2023.',\
    'MR4548508'])
bibliography.append(['Hutz2015', ['Benjamin Hutz'], 'Math. Comp.', 2015,\
    'Benjamin Hutz. Determination of all rational preperiodic points for morphisms of PN. Math. Comp., 84(291):289--308, 2015.',\
    'MR3266961'])
bibliography.append(['Hutz2013', ['Benjamin Hutz', 'Patrick Ingram'], 'Rocky Mountain J. Math.', 2013,\
    "Benjamin Hutz and Patrick Ingram. On Poonen's conjecture concerning rational preperiodic points of quadratic maps. Rocky Mountain J. Math., 43(1):193--204, 2013.",\
    'MR3065461'])
bibliography.append(['Hutz2026', ['Benjamin Hutz'], 'arXiv preprint', 2026,\
    'Benjamin Hutz. A genetic algorithm for generating extreme examples in arithmetic dynamics. arXiv:2601.11482, 2026.',\
    None])
bibliography.append(['Ingram2012', ['Patrick Ingram'], 'Int. Math. Res. Not. IMRN', 2012,\
    'Patrick Ingram. A finiteness result for post-critically finite polynomials. Int. Math. Res. Not. IMRN, 2012(3):524--543, 2012.',\
    'MR2885981'])
bibliography.append(['Lukas2014', ['David Lukas', 'Michelle Manes', 'Diane Yap'], 'LMS J. Comput. Math.', 2014,\
    'David Lukas, Michelle Manes, and Diane Yap. A census of quadratic post-critically finite rational functions defined over Q. LMS J. Comput. Math., 17(A):314--329, 2014.',\
    'MR3240812'])
bibliography.append(['Manes2008', ['Michelle Manes'], 'Proc. Lond. Math. Soc. (3)', 2008,\
    'Michelle Manes. Q-rational cycles for degree-2 rational maps having an automorphism. Proc. Lond. Math. Soc. (3), 96:669--696, 2008.',\
    'MR2407816'])
bibliography.append(['Miasnikov2017', ['Nikita Miasnikov', 'Brian Stout', 'Phillip Williams'], 'Acta Arith.', 2017,\
    'Nikita Miasnikov, Brian Stout, and Phillip Williams. Automorphism loci for the moduli space of rational maps. Acta Arith., 180:267--296, 2017.',\
    'MR3709645'])
bibliography.append(['Milnor1993', ['John Milnor'], 'Experiment. Math.', 1993,\
    'John Milnor. Geometry and dynamics of quadratic rational maps. With an appendix by the author and Lei Tan. Experiment. Math., 2(1):37--83, 1993.',\
    'MR1246482'])
bibliography.append(['Morton1992', ['Patrick Morton'], 'Acta Arith.', 1992,\
    'Patrick Morton. Arithmetic properties of periodic points of quadratic maps. Acta Arith., 62(4):343--372, 1992.',\
    'MR1199627'])
bibliography.append(['Poonen1998', ['Bjorn Poonen'], 'Math. Z.', 1998,\
    'Bjorn Poonen. The classificiation of rational preperiodic points of quadratic polynomials over Q: a refined conjecture. Math. Z., 228(1):11--29, 1998.',\
    'MR1617987'])
bibliography.append(['Smith2026', ['Gareth Smith'], None, 2026,\
    'Gareth Smith, Submitted Examples, Dynabase submission form, 2026, https://github.com/listlesssalmon/arithmetic-dynamics',\
    None])
bibliography.append(['Stoll2008', ['Michael Stoll'], 'LMS J. Comput. Math.', 2008,\
    'Michael Stoll. Rational 6-cycles under iteration of quadratic polynomials. LMS J. Comput. Math., 11:367--380, 2008.',\
    'MR2465796'])
bibliography.append(['Vishkautsan2019', ['Solomon Vishkautsan'], 'J. Théor. Nombres Bordeaux', 2019,\
    'Solomon Vishkautsan. Quadratic rational functions with a rational periodic critical point of period 3. With an appendix by Michael Stoll. J. Théor. Nombres Bordeaux, 31(1):49--79, 2019.',\
    'MR3994719'])
bibliography.append(['Vishkautsan2026', ['Solomon Vishkautsan'], None, 2026,\
    'Solomon Vishkautsan, personal communication Sept 2026',\
    None])
bibliography.append(['WR1994', ['Ralph Walde', 'Paula Russo'], 'Amer. Math. Monthly', 1994,\
    'Ralph Walde and Paula Russo. Rational periodic points of the quadratic function Qc(x) = x^2 + c. Amer. Math. Monthly, 101(4):318--331, 1994.',\
    'MR1270956'])


for row in bibliography:
    label, authors, journal, year, citation, mathscinet = row
    is_new, citation_id = add_citation(label, authors, journal, year, citation, mathscinet,
        my_cursor, log_file=log_file)

my_session.commit()
log_file.close()
my_session.close()
