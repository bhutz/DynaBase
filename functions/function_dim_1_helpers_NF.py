"""
Functions to help working with functions in dimension 1
defined over number fields.

AUTHORS:

- Ben Hutz (2023-10): initial version

"""

# ****************************************************************************
#       Copyright (C) 2023 Ben Hutz <benjamin.hutz@slu.edu>
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#                  https://www.gnu.org/licenses/
# ****************************************************************************


from copy import copy
from cypari2.handle_error import PariError
from sage.categories.function_fields import FunctionFields
from sage.dynamics.arithmetic_dynamics.generic_ds import DynamicalSystem
from sage.functions.log import exp
from sage.arith.misc import gcd
from sage.matrix.constructor import matrix
from sage.matrix.matrix_space import MatrixSpace
from sage.misc.verbose import set_verbose
from sage.rings.fraction_field import FractionField
from sage.rings.fraction_field import FractionField_generic
from sage.rings.integer_ring import ZZ
from sage.rings.number_field.number_field import NumberField
from sage.rings.polynomial.multi_polynomial_ring_base import MPolynomialRing_base
from sage.rings.polynomial.polynomial_ring import PolynomialRing_general
from sage.rings.polynomial.polynomial_ring_constructor import PolynomialRing
from sage.rings.qqbar import number_field_elements_from_algebraics
from sage.rings.qqbar import QQbar
from sage.rings.rational_field import QQ
from sage.schemes.projective.projective_space import ProjectiveSpace


import sys


###########################################
# General Functions
###########################################


from functions.function_dim_1_helpers_generic import get_coefficients
from functions.function_dim_1_helpers_generic import get_post_critical
from functions.function_dim_1_helpers_generic import choose_display_model
from functions.function_dim_1_helpers_generic import graph_to_array
from functions.function_dim_1_helpers_generic import array_to_graph
from functions.function_dim_1_helpers_generic import ChildTimeout
from functions.function_dim_1_helpers_generic import run_in_child
from functions.function_dim_1_helpers_generic import computed_once
from functions.function_dim_1_helpers_generic import computation_key
from functions.function_dim_1_helpers_generic import sigma_hash
from functions.function_dim_1_helpers_generic import build_timeout, build_compute_missing
from functions.release_files import entries_with_hashes
from functions.function_dim_1_helpers_generic import automorphism_group_structure
from functions.function_dim_1_helpers_generic import check_worker_results
from functions.sigma_two_NF import sigma_two_NF


##############################################################
#  Functionality for working with functions over number fields
##############################################################

from fields.field_helpers_NF import normalize_field_NF
from fields.field_helpers_NF import lmfdb_field_label_NF
from fields.field_helpers_NF import get_sage_field_NF

from functions.families_dim_1_helpers_NF import get_sage_family_NF

def normalize_function_NF(F, log_file=sys.stdout):
    """
    check that base field is in normalize form. If not, normalize it
    and the dynamical system. Return the normalized dynamical system.

    """
    base_field = F.base_ring()
    if isinstance(base_field, FractionField_generic) or base_field in FunctionFields():
        lcm_den = lcm([t.denominator() for g in F for t in g.coefficients()])
        F.scale_by(lcm_den)
        base_field = base_field.ring()
        F = F.change_ring(base_field)

    if isinstance(base_field, (PolynomialRing_general, MPolynomialRing_base)):
        R = PolynomialRing(base_field.base_ring(), base_field.ngens(), 't')
        phi = base_field.hom(R.gens(), R)
        F = F.change_ring(phi)
        base_field = base_field.base_ring()
        K, phi = normalize_field_NF(base_field, log_file=log_file)
        if not K is base_field:
            #extend to polyring
            phi = F.base_ring().hom(phi, F.base_ring().change_ring(phi.codomain()))
            F = F.change_ring(phi)
            log_file.write('Normalized base field:' + str(F.base_ring()) + ' to ' + str(K) + '\n')
    else:
        K, phi = normalize_field_NF(base_field, log_file=log_file)
        if not K is base_field:
            F = F.change_ring(phi)
            log_file.write('Normalized base field:' + str(base_field) + ' to ' + str(K) + '\n')

    return F, phi


def model_in_database_NF(F, my_cursor, sigma_1=None, conj_fns=None, log_file=sys.stdout):
    """
    Determine if the model F is in the database.

    if it is return 1, label, otherwise return 0, '0'
    """
    if conj_fns is None:
        if sigma_1 is None:
                sigma_1 = sigma_hash(F.sigma_invariants(1))
        query = {'degree':int(F.degree()), 'sigma_one': sigma_1}
        my_cursor.execute("""SELECT
            function_id,
            (original_model).coeffs,(original_model).base_field_label,
            (monic_centered).coeffs,(monic_centered).base_field_label,
            (reduced_model).coeffs,(reduced_model).base_field_label
             FROM functions_dim_1_NF
            WHERE degree=%(degree)s AND sigma_one=%(sigma_one)s""",query)
        conj_fns = my_cursor.fetchall()

    model_names = ['original_model', 'monic_centered', 'reduced_model']
    #field_label, emb_index, field_id = get_field_label(F.base_ring(), log_file=log_file)
    # compare F as given and with normalized coordinates, as add_function_NF does: it stores
    # the original model with normalized coordinates (e.g. a map built by interpolation with
    # fractional coefficients is stored cleared of denominators), while a stored monic or
    # reduced model may not have them. Normalized on a copy, as the caller keeps using F.
    G = DynamicalSystem(list(F), domain=F.domain())
    G.normalize_coordinates()
    F_coeffs = [[get_coefficients(g) for g in F], [get_coefficients(g) for g in G]]
    # a field not in the LMFDB is labeled by its defining polynomial instead
    # (see lmfdb_field_label_NF), which is what gets stored, so compare with that
    bool, K_id = lmfdb_field_label_NF(F.base_ring(), log_file=log_file)
    for g in conj_fns:
        for i in range(len(model_names)):
            if g[2*i+1] in F_coeffs and g[2*i+2] == str(K_id):
                return 1, g[0]
    return 0, '0'


def get_sage_func_NF(function_id, model_name, my_cursor, log_file=sys.stdout):
    """
    Given a label and a model name, return the sage dynamical system.

    """
    query={}
    query['function_id']=function_id
    if model_name == 'original':
        my_cursor.execute("""SELECT (original_model).coeffs, (original_model).base_field_label FROM functions_dim_1_NF
            WHERE function_id=%(function_id)s
            """, query)
    elif model_name == 'monic_centered':
        my_cursor.execute("""SELECT (monic_centered).coeffs, (monic_centered).base_field_label FROM functions_dim_1_NF
            WHERE function_id=%(function_id)s
            """, query)
    elif model_name == 'reduced':
        my_cursor.execute("""SELECT (reduced_model).coeffs, (reduced_model).base_field_label FROM functions_dim_1_NF
            WHERE function_id=%(function_id)s
            """, query)
    G = my_cursor.fetchone()

    return sage_func_from_coeffs_NF(G['coeffs'], G['base_field_label'])


def sage_func_from_coeffs_NF(coeffs, field_label):
    """
    The sage dynamical system with these stored coefficients over this field label.
    """
    K = get_sage_field_NF(field_label)
    P = ProjectiveSpace(K,1,'x,y')
    R = P.coordinate_ring()
    x,y = R.gens()
    d = len(coeffs[0])-1
    polys = []
    for L in coeffs:
        poly = 0
        for i in range(0,d+1):
            poly += x**(d-i)*y**i*K(L[i])
        polys.append(poly)

    return DynamicalSystem(polys, domain=P)


def centered_polynomial_NF(F):
    """
    For F a polynomial with totally ramified fixed point at infinity, (f(x, y) : c*y^d),
    over a field of characteristicv0: returns the polynomial f(z, 1)/c conjugated by a translation
    over F's field so it has no z^(d-1) term. Otherwise returns None.
    """
    if F.domain().dimension_relative() != 1:
        return None
    d = F.degree()
    f0, f1 = list(F)
    x, y = f1.parent().gens()
    if f1.monomials() != [y**d] or f0.monomial_coefficient(x**d) == 0:
        return None
    K = F.base_ring()
    if K.characteristic() != 0:
        return None
    z = PolynomialRing(K, 'z').gen()
    f = f0(z, 1) * (1 / f1.monomial_coefficient(y**d))
    b = f[d - 1] / (d * f[d])
    return f(z - b) + b


def polynomial_conjugacy_NF(F, G):
    """
    Whether F and G are conjugate when both are polynomials written with totally ramified
    fixed points at infinity, (f(x, y) : c*y^d), over the same field K:
    returns 
        0 not conjugate,
        1 conjugate over K,
        2 rational twists (conjugate over an extension only),
        None otherwise.

    Method: Translate both so they have no z^(d-1) term (over K): f = sum a_i z^i, g = sum b_i z^i.
    A conjugation between polynomials sends infinity to a totally ramified fixed point.
    If f is not z^d, infinity is its only one, so the conjugacy is affine, and it keeps the
    z^(d-1) coefficient 0 only if it is z -> alpha*z. That conjugates f to
    f(alpha*z)/alpha = sum a_i alpha^(i-1) z^i, so alpha is a common nonzero root of
    a_i t^(i-1) - b_i (i >= 1) and a_0 - b_0 t. We take their gcd over K[t], without its factors t,
    Possiblities are
        has degree 0 (not conjugate),
        a root in K (conjugate over K),
        or only roots in an extension (a twist).
    
    If f = a z^d and g = b z^d, the totally ramified fixed points are
    0 and infinity, so the conjugacy is z -> alpha*z (alpha^(d-1) = b/a) or z -> 1/(beta*z)
    (beta^(d-1) = a*b): always conjugate over QQbar, over K when b/a or a*b is a (d-1)-th
    power in K. This is very fast in any degree, whereas conjugating_set over QQbar
    works in the field of the fixed and periodic points and fails in degree 5 and up
    (PARI stack overflow or timeouts).
    """
    # first do some early exit checking
    if F.base_ring() != G.base_ring() or F.degree() != G.degree():
        return None
    f = centered_polynomial_NF(F)
    g = centered_polynomial_NF(G)
    if f is None or g is None:
        return None
    d = F.degree()
    exponents_f = [e for e in range(d + 1) if f[e] != 0]
    exponents_g = [e for e in range(d + 1) if g[e] != 0]
    if exponents_f != exponents_g:
        return 0
    #compute the polynomial needed to check
    K = F.base_ring()
    t = PolynomialRing(K, 't').gen()
    if exponents_f == [d]:
        a, b = f[d], g[d]
        for r in [b / a, a * b]:
            if (t**(d - 1) - r).roots():
                return 1
        return 2
    h = f[0] - g[0] * t
    for i in range(1, d + 1):
        h = gcd(h, f[i] * t**(i - 1) - g[i])
    while h != 0 and h.degree() > 0 and h[0] == 0:
        h = h // t
    if h == 0 or h.degree() == 0:
        return 0
    if any(r != 0 for r, _ in h.roots()):
        return 1
    return 2


def check_conjugates_NF(F,G, normalize_base=False, log_file=sys.stdout):
    """
    F,G are two sage models with same degree, dimension

    returns 0 for different conj class
    1 for rationally conjugate
    2 for rational twists

    Polynomials written as polynomials over the same field are decided by
    polynomial_conjugacy_NF, without QQbar.
    """
    if normalize_base:
        F, phiF = normalize_function_NF(F)
        G, phiG = normalize_function_NF(G)
    poly_answer = polynomial_conjugacy_NF(F, G)
    if poly_answer is not None:
        return poly_answer
    Kf = F.base_ring()
    Kg = G.base_ring()
    if Kf == Kg:
        #one embedding for both, so "the matrix is over Kf" means: in its image
        sigma = Kf.embeddings(QQbar)[0]
        Fbar = F.change_ring(sigma)
        Gbar = G.change_ring(sigma)
    else:
        try:
            Fbar = F.change_ring(QQbar)
        except ValueError:
            Fbar = F.change_ring(F.base_ring().embeddings(QQbar)[0])
        try:
            Gbar = G.change_ring(QQbar)
        except ValueError:
            Gbar = G.change_ring(G.base_ring().embeddings(QQbar)[0])
    CS = check_worker_results(Fbar.conjugating_set(Gbar), 'conjugating_set')

    if len(CS) == 0:
        return 0
    if Kf != Kg:
        return 1 #either conjugate or not, but not rational twists since defined over different fields
    #so we assume they have the same base field so we are looking for twists
    #A conjugacy is over Kf when its entries (scaled so one is 1) lie in sigma(Kf): the field
    #they generate with sigma(Kf) is then sigma(Kf) itself. (This used to normalize the
    #entries' field and test K.is_subring(Kf), which is False for a field built separately
    #even when it is the same field, so every conjugacy over a field other than QQ was
    #reported as a twist. minimal=True: without it the field returned can be larger than
    #the one the entries generate, e.g. degree 4 for 3 - i and i.)
    gen = sigma(Kf.gen())
    for m in CS:
        entries = [t for r in m for t in r]
        scale = next(t for t in entries if t != 0)
        L, E, phi = number_field_elements_from_algebraics([t / scale for t in entries] + [gen], minimal=True)
        if L.degree() == Kf.degree():
            return 1
    return 2



def conj_in_database_NF(F, my_cursor, conj_fns=None, log_file=sys.stdout, timeout=30, sigma_1=None, sigma_2=None):
    """
    Determine if F is conjugate to a model already in the database.
    This includes the identity conjugation.

    This can either be conjugate over the base field or a twist
    (conjugate over an extension of the base field).

    Need to be careful that max_sigma is not larger than what is computed in the database.
    If it is, it will always say the function is new.

    sigma_1, sigma_2 - F's label hashes, if the caller already has them (computing
    sigma_invariants(2) is very slow). Pass sigma_2 only with conj_fns already narrowed
    to the functions with those hashes, as add_function_NF does.

    Returns:
    0,[]  if not there.
    1,[g] if rationally conjugate to g
    2,[...] if a twist of ...
    """
    base_field = F.base_ring()
    query = {}
    query['degree'] = int(F.degree())
    if sigma_1 is None:
        sigma_1 = sigma_hash(F.sigma_invariants(1))
    query['sigma_one'] = sigma_1
    if conj_fns is None:
        my_cursor.execute("""SELECT * FROM functions_dim_1_NF
        WHERE degree=%(degree)s AND sigma_one=%(sigma_one)s""",query)
        conj_fns = my_cursor.fetchall()
    if len(conj_fns) == 0:
        #nothing with the same sigma_1
        return 0, []

    bool, g_id = model_in_database_NF(F, my_cursor, conj_fns=conj_fns, log_file=log_file)
    if bool:
        return 1, g_id 

    #now check for twists/conjugates
    #sigma_2
    if sigma_2 is None:
        query['sigma_two'] = sigma_hash(sigma_two_NF(F))
        my_cursor.execute("""SELECT * FROM functions_dim_1_NF
            WHERE degree=%(degree)s AND
                sigma_one=%(sigma_one)s AND sigma_two=%(sigma_two)s""",query)
        conj_fns = my_cursor.fetchall()
    if len(conj_fns) == 0:
        #nothing with the same sigma_1,sigma_2
        return 0, []

    # TODO allow other models?
    #read the models here, the child process can't use the database
    Gs = [get_sage_func_NF(g[0], 'original', my_cursor) for g in conj_fns]
    def compute():
        #check them all before settling on a twist: F can be a twist of one candidate
        #and conjugate to another
        twist = None
        for i in range(len(Gs)):
            twist_val = check_conjugates_NF(Gs[i], F)
            if twist_val == 1:
                return i, 1
            if twist_val == 2 and twist is None:
                twist = i
        if twist is not None:
            return twist, 2
        return None, 0
    try:
        i, twist_val = run_in_child(compute, timeout=timeout, log_file=log_file, key=computation_key('conjugates', F, *Gs))
    except ChildTimeout:
        log_file.write('timeout: func_in_db: ' + str(timeout) + ':' + str(list(F)) + '\n')
        #can't tell whether it is new; this used to return None, which the caller couldn't unpack
        raise RuntimeError('timeout checking for conjugates in the database: ' + str(list(F)))
    if twist_val == 1:
        g = conj_fns[i]
        log_file.write('already there: conjugate found in db: ' + str(list(F)) + ' as ' + str(g[0]) + '\n')
        return 1, [g['function_id']]
    elif twist_val == 2:
        g = conj_fns[i]
        if g['rational_twists'] is None:
            twist_list = [g['function_id']]
        else:
            twist_list = g['rational_twists'] + [g['function_id']]
            twist_list.sort()
        log_file.write('has twist in db: ' + str(list(F)) + ' as ' + str(twist_list) + '\n')
        return 2, twist_list
    #not in database
    return 0, []


def stable_ordinal_NF(F, f, conj_fns, log_file=sys.stdout, timeout=30):
    """
    The ordinal of a new function F. Labels are permanent, so the label file decides it
    (see functions/release_files.py): a map recorded there gets its recorded ordinal, by
    its exact model, otherwise by rational conjugacy to a recorded model, as it may be
    loaded before the recorded one if the load order changes. Anything else, or no label
    file yet, gets the next ordinal not in use.

    f - F's record so far: 'degree', 'base_field_label', 'sigma_one', 'sigma_two'
    conj_fns - the functions already stored with those hashes
    """
    taken = set(g['ordinal'] for g in conj_fns)
    entries = entries_with_hashes(f['degree'], f['sigma_one'], f['sigma_two'])
    free = [e for e in entries if e['ordinal'] not in taken]
    coeffs = [[str(c) for c in get_coefficients(g)] for g in F]
    for e in free:
        if e['field'] == f['base_field_label'] and e['coeffs'] == coeffs:
            return e['ordinal']
    if free:
        #read the fields here, the child process can't use the LMFDB connection
        Gs = [sage_func_from_coeffs_NF(e['coeffs'], e['field']) for e in free]
        def compute():
            for i in range(len(Gs)):
                if check_conjugates_NF(Gs[i], F) == 1:
                    return i
            return None
        try:
            i = run_in_child(compute, timeout=timeout, log_file=log_file, key=computation_key('label file', F, *Gs))
        except ChildTimeout:
            #a guess could give this map another map's permanent label
            raise RuntimeError('timeout checking the label file for: ' + str(list(F)))
        if i is not None:
            return free[i]['ordinal']
    return max(taken | set(e['ordinal'] for e in entries) | set([0])) + 1


def add_function_NF(F, my_cursor, bool_add_field=False, log_file=sys.stdout, timeout=30, sigmas=None):
    """
    Give a sage function F, determine it's label and add it to the database.

    add_field checks to see if the field is in the database and adds it if it is not

    sigmas - a dict; if given and they get computed, F's invariants are put in it as
    sigmas[1] and sigmas[2], so the caller doesn't have to compute them again


    'degree'
    'label'
    'base_field_label'
    'base_field_degree'
    'twists' - and updates twists field for the twists of F
    'models.original'
        'coeffs'
        'resultant'
        'bad_primes'
        'height'
        'base_field_label'
        'conjugation_from_original'
            'val'
            'base_field_label'
    'display_model' = 'original'
    'sigma_invariants.one'
    'citations'

    """
    f = {}
    f['degree'] = int(F.degree())
    f['dimension'] = int(F.codomain().dimension_relative())
    #f['keywords'] = keywords

    base_field = F.base_ring()
    #if isinstance(base_field, (PolynomialRing_general, MPolynomialRing_base))\
    #  or base_field in FunctionFields() or isinstance(base_field, FractionField_generic):
    #    f['num_parameters'] = int(base_field.ngens())
    #    F, phi = normalize_function(F, log_file=log_file)
    #    base_field = F.base_ring().base_ring()
    #else:
    #    f['num_parameters'] = int(0)
    #    F, phi = normalize_function(F, log_file=log_file)
    #    base_field = F.base_ring()

    F, phi = normalize_function_NF(F, log_file=log_file)

    bool, K_id = lmfdb_field_label_NF(base_field, log_file=log_file)
    if not bool:
        # not in the LMFDB: K_id is the field's defining polynomial instead
        # (see lmfdb_field_label_NF)
        log_file.write('base field not in LMFDB, using label: ' + K_id + '\n')
    given_coeffs = [get_coefficients(g) for g in F] #a stored monic/reduced model may not have normalized coordinates
    F.normalize_coordinates()

    f['base_field_label'] = K_id
    f['base_field_degree'] = int(base_field.degree())
    #f['base_field_emb'] = int(emb_index)

    #check for this exact model first: sigma_invariants(2) is very slow for even moderate degree
    query = {'degree':f['degree'], 'label':K_id,
        'coeffs':[get_coefficients(g) for g in F], 'given_coeffs':given_coeffs}
    my_cursor.execute("""SELECT function_id FROM functions_dim_1_NF
        WHERE degree=%(degree)s AND (
            ((original_model).coeffs IN (%(coeffs)s::varchar[], %(given_coeffs)s::varchar[])
                AND (original_model).base_field_label = %(label)s)
            OR ((monic_centered).coeffs IN (%(coeffs)s::varchar[], %(given_coeffs)s::varchar[])
                AND (monic_centered).base_field_label = %(label)s)
            OR ((reduced_model).coeffs IN (%(coeffs)s::varchar[], %(given_coeffs)s::varchar[])
                AND (reduced_model).base_field_label = %(label)s))
        """, query)
    G = my_cursor.fetchone()
    if G is not None:
        log_file.write('model already known for : ' + str(G[0]) + '\n')
        return False, G[0]

    # TODO: What about labels for Lattes maps? Should it be based on cremona label?
    s1 = computed_once(computation_key('sigma 1', F), lambda: F.sigma_invariants(1))
    # sigma_two_NF: the same list as F.sigma_invariants(2), much faster in high degree
    s2 = computed_once(computation_key('sigma 2', F), lambda: sigma_two_NF(F, sigma_1=s1))
    if sigmas is not None:
        sigmas[1] = s1
        sigmas[2] = s2
    sigma_1 = sigma_hash(s1)
    sigma_2 = sigma_hash(s2)

    f['sigma_one'] = sigma_1
    f['sigma_two'] = sigma_2

    #see if a conjugate is already in the database
    log_file.write('Searching for functions: ' + str(list(F)) + ': ')
    query = {'degree':f['degree'], 'sigma_one': f['sigma_one'],\
        'sigma_two': f['sigma_two']}
    my_cursor.execute("""SELECT * FROM functions_dim_1_NF
        WHERE degree=%(degree)s AND sigma_one=%(sigma_one)s
        AND sigma_two=%(sigma_two)s""",query)
    conj_fns = my_cursor.fetchall()
    found, L = conj_in_database_NF(F, my_cursor, conj_fns=conj_fns, log_file=log_file, timeout=timeout,
        sigma_1=sigma_1, sigma_2=sigma_2)

    if found == 1:
        #function or rational conjugate already there
        log_file.write('function already known for : ' + str(L[0]) + '\n')
        return False, L[0]
    # otherwise we'll add the function
    # assume none are conjugate if we get to here
    f['ordinal'] = stable_ordinal_NF(F, f, conj_fns, log_file=log_file, timeout=timeout)

    #original model
    f['original_model.coeffs'] = [get_coefficients(g) for g in F]
    f['original_model.resultant'] = str(F.resultant())
    if F.base_ring().degree() == 1:
        bad_primes = F.primes_of_bad_reduction()
    else:
        bad_primes = list(set([p.norm() for p in F.primes_of_bad_reduction()])) #remove duplicates
        bad_primes.sort()
    f['original_model.bad_primes'] = [int(p) for p in bad_primes]
    f['original_model.height'] = float(F.global_height())
    f['original_model.base_field_label'] = f['base_field_label']
    #models['original'].update({'base_field_emb': int(emb_index)})
    M = MatrixSpace(F.base_ring(), F.domain().dimension_relative()+1, F.domain().dimension_relative()+1).one()
    #conjugation to original model
    #f['original_model.conjugation_from_original'] = [str(t) for r in M for t in r]
    #f['original_model.conjugation_from_original_base_field_label'] = f['base_field_label']

    f['display_model'] = 'original'
    log_file.write('original computed: \n')

    my_cursor.execute("""INSERT INTO functions_dim_1_NF
        (degree, base_field_label, base_field_degree,
         sigma_one, sigma_two, ordinal,
         original_model.coeffs, original_model.resultant, original_model.bad_primes,
         original_model.height, original_model.base_field_label,
         display_model)
        VALUES
        (%(degree)s, %(base_field_label)s, %(base_field_degree)s,
         %(sigma_one)s,%(sigma_two)s,%(ordinal)s,
         %(original_model.coeffs)s, %(original_model.resultant)s, %(original_model.bad_primes)s,
         %(original_model.height)s, %(original_model.base_field_label)s,
         %(display_model)s)
        RETURNING function_id """,f)
    F_id = my_cursor.fetchone()[0]
    f['function_id'] = F_id
    if my_cursor.rowcount == 0: #error check rowcount after insert
        log_file.write('add_function_NF failure: ' + str(F_id) + ' not inserted \n')
        raise ValueError('add_function_NF insert failure on ' + str(F))
    else:
        log_file.write('add_function_NF: ' + str(F_id) + ' successfully inserted \n') 
    log_file.write('inserted: ' + str(list(F)) + ' as ' + str(F_id) + '\n')

    if found == 2:
        #There is one or more twists in database
        f['twists'] = L
        log_file.write('twist list: ' + str(L) + ' for ' + str(F_id) + '\n')
        my_cursor.execute("""UPDATE functions_dim_1_NF
                    SET rational_twists = %(twists)s
                    WHERE function_id=%(function_id)s
                    """,f)
        if my_cursor.rowcount == 0: #error check rowcount after update
            log_file.write('add_function_NF failure: ' + str(F_id) + ' not updated \n')
        else:
            log_file.write('add_function_NF: ' + str(F_id) + ' successfully updated \n') 

        for twist_id in L:
            my_cursor.execute("""SELECT rational_twists FROM functions_dim_1_NF
                WHERE function_id=%s """,[twist_id])
            h = my_cursor.fetchone()
            twist_list = copy(L)
            twist_list.remove(twist_id)
            twist_list.append(f['function_id'])
            twist_list.sort()
            my_cursor.execute("""UPDATE functions_dim_1_NF
                    SET rational_twists = %s
                    WHERE function_id=%s
                    """,[twist_list, twist_id])
            if my_cursor.rowcount == 0: #error check rowcount after update
                log_file.write('add_function_NF failure: ' + str(twist_id) + ' not updated \n')
            else:
                log_file.write('add_function_NF: ' + str(twist_id) + ' successfully updated \n') 
            log_file.write('updating twist list for: ' + str(twist_id) + '\n')
    return True, F_id

######
## helpers for a faster is_pcf()

def critical_point_factors_NF(F):
    """
    Represent the critical points of F as the distinct irreducible factors over the
    base field K of the Wronskian: a list of polynomials in K[z], or None for the point
    at infinity. A factor's roots are Galois conjugate critical points.
    """
    K = F.base_ring()
    S = PolynomialRing(K, 'z')
    z = S.gen()
    wr = F.wronskian_ideal().gen(0)
    factors = []
    for w, e in wr.factor():
        if w.degree() == 0:
            continue
        w1 = S(w([z, 1]))
        if w1.degree() == 0:
            factors.append(None) # w is a multiple of y
        else:
            factors.append(w1)
    return factors


def norm_polynomial_NF(w):
    """
    For w in K[z], the product of its conjugates, in QQ[z], as a primitive integer
    polynomial. Its roots are the roots of the conjugates of w.
    """
    K = w.base_ring()
    S = PolynomialRing(QQ, 'z')
    if K is QQ:
        N = S(w)
    else:
        T = PolynomialRing(S, 't')
        wt = T(0)
        for i, coeff in enumerate(w.list()):
            wt += T(coeff.polynomial().list()) * S.gen()**i
        N = T(K.defining_polynomial().list()).resultant(wt)
    N = (N * N.denominator()).change_ring(ZZ)
    return N // N.content()


def critical_orbit_escapes_NF(F, factors):
    """
    Quick tests that prove a polynomial is not postcritically finite. Return True if
    some critical point provably has an infinite orbit, False if nothing was decided.

    F must be written as a polynomial, (f(x, y) : e*y^d), so g(z) = f(z, 1)/e =
    a_d z^d + ... + a_0 over the number field K; factors from critical_point_factors_NF.
    Both tests work with the conjugates of g and of the critical points all at once,
    which is enough: g is postcritically finite exactly when its conjugates are.

    - a prime p where every a_i is integral and a_d is a unit: a point c with
      |c|_p > 1 has |g(c)|_p = |c|_p^d, so its orbit is infinite. A factor has such a
      root exactly when p divides the leading coefficient of its (primitive integer)
      norm polynomial.
    - a complex embedding: with R = max(1, (1 + sum_{i<d} |a_i|)/|a_d|), a point with
      |z| > R has |g(z)| > |z|, so its orbit is infinite. The critical points are
      iterated with interval arithmetic, under every embedding of g.
    """
    from sage.rings.complex_interval_field import ComplexIntervalField
    K = F.base_ring()
    d = F.degree()
    S = PolynomialRing(K, 'z')
    z = S.gen()
    g = S(F[0]([z, 1])) / K(F[1]([0, 1]))
    coeffs = g.list()
    if K is QQ:
        bad = coeffs[d].numerator() * coeffs[d].denominator()
        for a in coeffs:
            bad *= a.denominator()
    else:
        N = coeffs[d].norm()
        bad = N.numerator() * N.denominator()
        for a in coeffs:
            bad *= a.denominator()
    norms = [norm_polynomial_NF(w) for w in factors if w is not None]

    # nonarchimedean: a prime dividing a leading coefficient but not bad
    for N in norms:
        lead = ZZ(N.leading_coefficient()).abs()
        common = gcd(lead, bad)
        while common != 1:
            lead = lead // common
            common = gcd(lead, bad)
        if lead != 1:
            return True

    # archimedean
    CIF = ComplexIntervalField(200)
    T = PolynomialRing(CIF, 'z')
    if K is QQ:
        maps = [T([CIF(a) for a in coeffs])]
    else:
        maps = [T([CIF(sigma(a)) for a in coeffs]) for sigma in K.embeddings(QQbar)]
    radii = []
    for gs in maps:
        cs = gs.list()
        R = (1 + sum(a.abs() for a in cs[:-1])) / cs[-1].abs()
        radii.append(max(R.upper(), 1))
    for N in norms:
        for root in N.roots(ring=CIF, multiplicities=False):
            escapes = True
            for gs, R in zip(maps, radii):
                pt = root
                escaped = False
                for n in range(60):
                    size = pt.abs()
                    if size.lower() > R:
                        escaped = True
                        break
                    if not size.upper() < 2*R + 2:
                        # the interval is too wide to decide
                        break
                    pt = gs(pt)
                if not escaped:
                    escapes = False
                    break
            if escapes:
                return True
    return False


def critical_point_is_preperiodic_NF(F, w, height_bound):
    """
    Whether the critical points of F that are the roots of w (irreducible over the
    base field, or None for infinity) are preperiodic. They are conjugate, so all are
    or none is.

    The orbit of a root is computed through iteration, in the field the root generates,
    until a point repeats (preperiodic) or a point has height larger than height_bound,
    a bound on the difference between the height and the canonical height.

    The height is bounded below from the characteristic polynomial chi of the
    coordinate, made primitive: its Mahler measure is H^n, and its largest coefficient
    is at most 2^n times that, for n the degree of the field.
    """
    K = F.base_ring()
    if w is None or w.degree() == 1:
        L = K
        FL = F
        if w is None:
            pt = FL.domain()([1, 0])
        else:
            pt = FL.domain()([-w[0]/w[1], 1])
    elif K is QQ:
        L = NumberField(w.monic(), 'c')
        FL = F.change_ring(L)
        pt = FL.domain()([L.gen(), 1])
    else:
        Lrel = K.extension(w.monic(), 'c')
        L = Lrel.absolute_field('b')
        from_L, to_L = L.structure()
        FL = F.change_ring(K.hom([to_L(Lrel(K.gen()))], L))
        pt = FL.domain()([to_L(Lrel.gen()), 1])
    n = L.absolute_degree()
    #approximationof log 2 precomputed
    log2 = 0.6931471805599453
    seen = set()
    while True:
        if tuple(pt) in seen:
            return True
        seen.add(tuple(pt))
        if pt[1] != 0:
            if L is QQ:
                size = ZZ(max(pt[0].numerator().abs(), pt[0].denominator()))
                lower = (size.nbits() - 1)*log2
            else:
                chi = pt[0].charpoly()
                chi = chi * chi.denominator()
                size = ZZ(max(a.abs() for a in chi.list()))
                lower = (size.nbits() - 1)*log2/n - log2
            if lower > height_bound:
                return False
        pt = FL(pt)


def is_pcf_helper_NF(F):
    """
    Return whether F is postcritically finite, and its number of critical points
    over QQbar. This replaces Sage's F.is_postcritically_finite(), which works over
    the splitting field of the critical points (or QQbar).

    Here the critical points are represented as the irreducible factors of the
    Wronskian over the base field, and each factor is decided in the field one
    root generates (degree at most 2d-2), see critical_point_is_preperiodic_NF.
    For a polynomial written as one, critical_orbit_escapes_NF first tries
    to prove it is not postcritically finite without any field arithmetic.

    Characteristic 0 and degree at least 2 only.
    """
    factors = critical_point_factors_NF(F)
    cp_cardinality = int(sum(1 if w is None else w.degree() for w in factors))
    d = F.degree()
    den = F[1]
    if den.number_of_terms() == 1 and den.degree(den.parent().gen(1)) == d:
        if critical_orbit_escapes_NF(F, factors):
            return False, cp_cardinality
    height_bound = float(F.height_difference_bound()) + 1e-6
    # small fields first
    factors.sort(key=lambda w: 0 if w is None else w.degree())
    for w in factors:
        if not critical_point_is_preperiodic_NF(F, w, height_bound):
            return False, cp_cardinality
    return True, cp_cardinality


def add_is_pcf(my_cursor, function_id=None, model_name='original', bool_add_field=False, log_file=sys.stdout, timeout=30):
    """
    Determine if the given function (identified by label) is postcritically finite.

    'is_pcf', 'cp_cardinality'

    bool_add_field - also compute 'cp_field_of_defn' (add_cp_field_of_defn_NF), if it
    is not known. That is a separate computation with its own time limit: it needs the
    splitting field of the critical points, which is_pcf does not.
    """
    done = False
    try:
        log_file.write('computing is_pcf for : ' + str(function_id) + '\n')
        F = get_sage_func_NF(function_id, model_name, my_cursor, log_file=log_file)
        is_pcf, cp_cardinality = run_in_child(lambda: is_pcf_helper_NF(F), timeout=timeout, log_file=log_file, key=computation_key('pcf', F))
        pcf = {'function_id':function_id}
        pcf['is_pcf']=is_pcf
        pcf['cp_cardinality'] = cp_cardinality
        my_cursor.execute("""UPDATE functions_dim_1_NF
                    SET is_pcf = %(is_pcf)s,
                        cp_cardinality = %(cp_cardinality)s
                    WHERE function_id=%(function_id)s
                    """,pcf)

        if my_cursor.rowcount == 0:
            log_file.write('PCF: function ' + str(function_id) + 'not found \n')
            raise ValueError("PCF: function not found to update")
        else:
            log_file.write('updated ' + str(my_cursor.rowcount) + ' functions for is_pcf \n')
        log_file.write('is_pcf finished\n')
        done = True
    except ChildTimeout:
        log_file.write('timeout: is_pcf for:' + str(timeout) + ':' + str(function_id) + '\n')
    except Exception as e:
        log_file.write('failure: is_pcf for:' + str(function_id) + 'with error:' + str(e) + '\n')
        #raise

    if bool_add_field:
        my_cursor.execute("""SELECT cp_field_of_defn FROM functions_dim_1_NF
                WHERE function_id=%s""", [function_id])
        row = my_cursor.fetchone()
        if row is not None and row['cp_field_of_defn'] is None:
            add_cp_field_of_defn_NF(function_id, my_cursor, model_name=model_name, log_file=log_file, timeout=timeout)
    return done


def add_cp_field_of_defn_NF(function_id, my_cursor, model_name='original', log_file=sys.stdout, timeout=30):
    """
    Determine the field of definition of the critical points: the splitting field of
    the Wronskian, so slow or hopeless when its Galois group is large.

    'cp_field_of_defn'
    """
    try:
        log_file.write('computing cp_field_of_defn for : ' + str(function_id) + '\n')
        F = get_sage_func_NF(function_id, model_name, my_cursor, log_file=log_file)
        def compute():
            K = F.field_of_definition_critical()
            L, psi = normalize_field_NF(K, log_file=log_file)
            return L
        L = run_in_child(compute, timeout=timeout, log_file=log_file, key=computation_key('cp field', F))
        # L_id is L's defining polynomial if L is not in the LMFDB (see lmfdb_field_label_NF)
        bool, L_id = lmfdb_field_label_NF(L, log_file=log_file)
        my_cursor.execute("""UPDATE functions_dim_1_NF
                    SET cp_field_of_defn = %s
                    WHERE function_id=%s
                    """, [L_id, function_id])
        if my_cursor.rowcount == 0:
            log_file.write('cp_field_of_defn: function ' + str(function_id) + 'not found \n')
            raise ValueError("cp_field_of_defn: function not found to update")
        log_file.write('cp_field_of_defn finished\n')
        return True
    except ChildTimeout:
        log_file.write('timeout: cp_field_of_defn for:' + str(timeout) + ':' + str(function_id) + '\n')
    except Exception as e:
        log_file.write('failure: cp_field_of_defn for:' + str(function_id) + 'with error:' + str(e) + '\n')
    return False


def add_critical_portrait(function_id, my_cursor, model_name='original', log_file=sys.stdout, timeout=30):
    """
    If the function is pcf create the critical point portrait.

    computes:
      critical_portrait_cardinality
      post_critical_cardinality
      critical_portrait_components
      critical_portrait_structure
      critical_portrait_graph_id

    action can be add/replace
    """
    log_file.write('computing critical portrait for:' + str(function_id) + '\n')
    query={}
    query['function_id']=function_id
    my_cursor.execute("""SELECT is_pcf FROM functions_dim_1_NF
            WHERE function_id=%(function_id)s""",query)
    is_pcf = my_cursor.fetchone()['is_pcf']
    if not is_pcf:
        log_file.write('critical portrait: not pcf:' + str(function_id) + '\n')
        return True
        #raise ValueError('Function ' + function_id + ' not pcf')

    try:
        F = get_sage_func_NF(function_id, model_name, my_cursor, log_file=log_file)
        g = run_in_child(lambda: F.critical_point_portrait(), timeout=timeout, log_file=log_file, key=computation_key('portrait', F))

        #identify graph and add if necessary
        query['critical_portrait_graph_id'] = identify_graph(g, F, my_cursor, 2, log_file=log_file)
        my_cursor.execute("""UPDATE functions_dim_1_NF
            SET critical_portrait_graph_id = %(critical_portrait_graph_id)s
            WHERE function_id=%(function_id)s
            """,query)
        if my_cursor.rowcount == 0: #error check rowcount after update
            log_file.write('add_critical_portait failure: ' + str(function_id) + ' not updated \n')
        else:
            log_file.write('add_critical_portrait: ' + str(function_id) + ' successfully updated \n')
        log_file.write('critical portrait added:' + str(function_id) + '\n')
        return True

    except PariError:
        log_file.write('pari error create critical portrait:' +  str(function_id) + '\n')
        pass #ran out of memory pari.allocatemem(##) for more
        #or normal_form was not cooercible?
    except ChildTimeout:
        log_file.write('timeout: create critical portrait:' + str(timeout) + ':' + str(function_id) + '\n')
    except Exception as e:
        #errors in the child process (including a PariError) arrive as a RuntimeError
        log_file.write('failure: create critical portrait:' + str(function_id) + 'with error:' + str(e) + '\n')

    return False

# end of pcf functionality
####

def dihedral_group_name(n):
    """GAP's StructureDescription name of the dihedral group of order 2n"""
    return {1: 'C2', 2: 'C2 x C2', 3: 'S3'}.get(n, 'D' + str(n))


def polynomial_automorphism_group(F):
    """
    The automorphism group (size, GAP type name) of F, without computing it, when F
    is a polynomial written as one: (f(x, y) : c*y^d), so infinity is a totally
    ramified fixed point. Otherwise None. Characteristic 0.

    Polynomials' automorphism groups are completely known (Fujimura-Nishizawa,
    FN1997). Translate z so f has no z^(d-1) term (over F's own field); scaling z
    does not change which coefficients are nonzero. If only z^d is left, F is
    conjugate to z^d and its group is dihedral of order 2(d-1) (rotations by
    (d-1)-th roots of unity and z -> 1/z). Otherwise infinity is the only totally
    ramified fixed point, every automorphism is z -> zeta*z, and zeta commutes with
    f exactly when zeta^(e-1) = 1 for every exponent e of f: the group is cyclic
    of order g = gcd(e - 1).

    Instant, where the QQbar computation can take many minutes even for z^9 + z^3,
    and times out for the large degree polynomials.
    """
    g = centered_polynomial_NF(F)  # no z^(d-1) term
    if g is None:
        return None
    d = F.degree()
    exponents = [e for e in range(d + 1) if g[e] != 0]
    if exponents == [d]:
        return 2 * (d - 1), dihedral_group_name(d - 1)
    m = gcd([e - 1 for e in exponents])
    return int(abs(m)), ('1' if abs(m) == 1 else 'C' + str(abs(m)))


def add_automorphism_group_NF(function_id, my_cursor, model_name='original', log_file=sys.stdout, timeout=30):
    """
    Find the automorphism group over QQbar: its size and its isomorphism type.

    The type is GAP's StructureDescription (automorphism_group_structure): 'C2',
    'S3', 'D4', 'A4', ... Sage's own iso_type=True is not used: for a base ring
    other than QQ or ZZ (here QQbar) automorphism_group ignores it, and its
    which_group returns a string for cyclic and dihedral groups but a list for
    A_4, S_4 and A_5.

    A polynomial written as one, (f(x, y) : c*y^d), skips that computation:
    polynomial_automorphism_group reads its group off its exponents (FN1997). So does
    a map whose fixed point multipliers already force the group to be trivial (in the
    child, with the timeout): at least 3 simple roots of the polynomial whose elementary
    symmetric functions are sigma_invariants(1). An automorphism permutes the fixed points
    and keeps their multipliers, so it fixes each fixed point whose multiplier occurs
    once, and a Mobius map fixing 3 points is the identity. (A multiple fixed point has
    multiplier 1, listed with its multiplicity, so it never gives a simple root.)

    Sage's automorphism_group over QQbar runs conjugating_set in 2 forked workers, and a
    failed worker's 'NO DATA' ends up in its list (check_worker_results), which raises
    here instead of reaching automorphism_group_structure, whose error for it was
    "'str' object has no attribute 'list'".

    'automorphism_group_cardinality', 'automorphism_group_iso_type'
    """
    query={}
    query['function_id']=function_id
    log_file.write('starting aut group for:' + str(function_id) + '\n')
    try:
        F = get_sage_func_NF(function_id, model_name, my_cursor, log_file=log_file)
        def compute():
            #check the sigma(1) for a group that must be trivial (enough distinct multipliers)
            sigma = F.sigma_invariants(1)
            T = PolynomialRing(F.base_ring(), 't')
            t = T.gen()
            n = len(sigma)
            m = t**n + sum((-1)**i * sigma[i - 1] * t**(n - i) for i in range(1, n + 1))
            num_simple = sum(g.degree() for g, e in m.squarefree_decomposition() if e == 1)
            if num_simple >= 3:
                log_file.write('aut group trivial from fixed point multipliers for:' + str(function_id) + '\n')
                return 1, '1'
            try:
                Fbar = F.change_ring(QQbar)
            except ValueError:
                Fbar = F.change_ring(F.base_ring().embeddings(QQbar)[0])
            G = check_worker_results(Fbar.automorphism_group(), 'automorphism_group')
            return len(G), automorphism_group_structure(G)
        # a polynomial written as one: the group is known from its exponents, instantly
        known = polynomial_automorphism_group(F)
        if known is not None:
            n, iso_type = known
            log_file.write('aut group of polynomial from its exponents for:' + str(function_id) + '\n')
        else:
            n, iso_type = run_in_child(compute, timeout=timeout, log_file=log_file, key=computation_key('automorphisms', F))
        query['automorphism_group_cardinality'] = int(n)
        query['automorphism_group_iso_type'] = iso_type
        my_cursor.execute("""UPDATE functions_dim_1_NF
            SET automorphism_group_cardinality = %(automorphism_group_cardinality)s,
                automorphism_group_iso_type = %(automorphism_group_iso_type)s
            WHERE function_id=%(function_id)s
            """,query)
        if my_cursor.rowcount == 0: #error check rowcount after update
            log_file.write('add_automorphism_group_NF failure: ' + str(function_id) + ' not updated \n')
        else:
            log_file.write('add_automorphism_group_NF: ' + str(function_id) + ' successfully updated \n')
        log_file.write('aut group computed for:' + str(function_id) + '\n')
        return True
    except ChildTimeout:
        log_file.write('timeout: aut group for:' + str(timeout) + ':' + str(function_id) + '\n')
    except Exception as e:
        log_file.write('failure: aut group for:' + str(function_id) + 'with error:' + str(e) + '\n')
        #raise
    return False


def simple_cycles(G):
    """
    G.all_simple_cycles(), in G's own vertices.

    Sage's all_simple_cycles keeps a cycle only when it starts at its smallest vertex, so it
    silently drops a cycle whose vertices don't compare: over Q(zeta_12), neither
    (0 : 1) < (a^3 - a : 1) nor the reverse holds, and the 2-cycle of x^7 + a^3 - a was lost
    (2026-11-09). So the cycles are found on a copy with integer vertices, numbered in sorted
    order: where the points do compare (QQ, quadratic fields), each cycle then starts at the
    same point as before, so the stored periodic points don't change.
    """
    vertices = sorted(G.vertices(sort=False))
    H = G.relabel({v: i for i, v in enumerate(vertices)}, inplace=False)
    return [[vertices[i] for i in cycle] for cycle in H.all_simple_cycles()]


def identify_graph(G, f, my_cursor, type, log_file=sys.stdout):
    """
    determine if the digraph is already in the table and returns it's graph_id

    If it is not in the table, then add it.

    G is the graph of perperiodic or critical points
    f is the fuction
    """
    graph_data = {}
    if len(G.vertices()) == 0:
        graph_data['cardinality'] = 0
        graph_data['preperiodic_components'] = []
        graph_data['num_components'] = 0
        graph_data['positive_in_degree'] = 0
        graph_data['periodic_cardinality'] = 0
        graph_data['periodic_cycles'] = []
        graph_data['max_tail'] = 0
        graph_data['edges'] = []
    graph_data['cardinality'] = len(G.vertices())
    graph_data['preperiodic_components'] = G.connected_components_sizes()
    graph_data['num_components'] = len(G.connected_components())
    graph_data['positive_in_degree'] = len([t for t in G.in_degree() if t != 0])
    periodic = set()
    for T in simple_cycles(G): #not G.all_simple_cycles(), see simple_cycles
        periodic=periodic.union(set(T))
    graph_data['periodic_cardinality'] = len(periodic)
    periodic_cycles = []
    for T in G.connected_components():
        num_periodic=0
        for t in T:
            if t in periodic:
                num_periodic+=1
        periodic_cycles.append(int(num_periodic))
    graph_data['periodic_cycles'] = periodic_cycles
    max_tail = 0
    #paths on a copy with integer vertices, like the cycles in simple_cycles
    vertices = sorted(G.vertices(sort=False))
    H = G.relabel({v: i for i, v in enumerate(vertices)}, inplace=False)
    for path in H.all_simple_paths():
        t = [vertices[j] for j in path]
        i=0
        while t[i] not in periodic and i != len(t)-1:
            i+=1
        if i > max_tail:
            max_tail = i
    graph_data['max_tail'] = int(max_tail)
    # check whether the graph is in the table
    # periodic_cycles and preperiodic_components list the components in whatever order
    # connected_components gives (components of the same size in any order), so they are
    # compared as sorted lists here, not as arrays in the query
    my_cursor.execute("""SELECT
         graph_id, edges, type, periodic_cycles, preperiodic_components
         FROM graphs_dim_1_NF
        WHERE cardinality=%(cardinality)s AND
            num_components = %(num_components)s AND
            max_tail = %(max_tail)s
        """,graph_data)
    # Check for isomorphic graphs
    for row in my_cursor.fetchall():
        if (sorted(row['periodic_cycles'] or []) != sorted(graph_data['periodic_cycles'])
                or sorted(row['preperiodic_components'] or []) != sorted(graph_data['preperiodic_components'])):
            continue
        G_graph = array_to_graph(row['edges'])
        if G_graph.is_isomorphic(G):
            log_file.write('graph already in table: ' + str(row['graph_id']) + '\n')
            if row['type']&type == 0:  #bitwise and
                #need to update
                new_type = row['type'] | type #bitwise or
                my_cursor.execute("""UPDATE graphs_dim_1_NF
                SET type = %s
                WHERE
                    graph_id = %s
                """, [new_type, row['graph_id']])
                if my_cursor.rowcount == 0: #error check rowcount after update
                    log_file.write('identify_graph failure: ' + str(row['graph_id']) + ' not updated \n')
                else:
                    log_file.write('identify_graph: ' + str(row['graph_id']) + ' successfully updated \n') 
                log_file.write('updated type for ' + str(row['graph_id']) + '\n')
            return row['graph_id']
    # the graph is not in the table, so add it
    # edges relabels to graph verticies so this has to be done last
    if len(G.vertices()) != 0:
        graph_data['edges'] = graph_to_array(G)
    graph_data['type'] = type
    my_cursor.execute("""INSERT INTO graphs_dim_1_NF
        (cardinality, edges, num_components, periodic_cycles,
         periodic_cardinality, preperiodic_components, positive_in_degree,
         max_tail, type)
        VALUES
        (%(cardinality)s, %(edges)s, %(num_components)s, %(periodic_cycles)s,
        %(periodic_cardinality)s, %(preperiodic_components)s, %(positive_in_degree)s,
        %(max_tail)s, %(type)s)
        RETURNING graph_id """, graph_data)
    if my_cursor.rowcount == 0: #error check rowcount after insert
        log_file.write('identify_graph failure: ' + str(graph_data['edges']) + ' not inserted \n')
    else:
        log_file.write('identify_graph: ' + str(graph_data['edges']) + ' successfully inserted \n') 
    log_file.write('adding preperiodic graph to table: ' + str(graph_data['edges']) + '\n')
    return my_cursor.fetchone()[0]

def add_rational_preperiodic_points_NF(function_id, my_cursor, model_name='original', field_label=None, log_file=sys.stdout, timeout=30):
    """
    Find the rational preperiodic points and add

    into functions_dim_1_NF table:
        rational_preriodic_graph_id varchar,

    into rational_preperiodic_dim_1_NF table:
        rational_periodic_points varchar[][2],

    into graphs_dim_1_NF table: #if not already there
        cardinality
        edges
        num_components
        periodic_cycles
        preperiodic components
        max_tail
    """
    log_file.write('starting rational preperiodic points for:' + str(function_id) + '\n')
    try:
        graph_data = {}
        preperiodic_data = {}
        query = {}
        query['function_id']=function_id
        F = get_sage_func_NF(function_id, model_name, my_cursor, log_file=log_file)
        if field_label is None:
            K = F.base_ring()
            bool, field_label = lmfdb_field_label_NF(K, log_file=log_file)
            if not bool:
                return False
        else:
            K = get_sage_field_NF(field_label)
            # TODO: this may have embedding issues in some cases
            F = F.change_ring(K)

        preperiodic_data['function_id'] = function_id
        preperiodic_data['base_field_label'] = field_label
        #check if its already there before doing the (expensive) computation
        my_cursor.execute("""SELECT
            id FROM rational_preperiodic_dim_1_NF
            WHERE function_id=%(function_id)s AND base_field_label=%(base_field_label)s"""
            , preperiodic_data)
        if my_cursor.rowcount != 0:
            log_file.write('rational preperiodic points already known for:' + str(function_id) + ' over ' + str(field_label) + '\n')
            return True

        def compute():
            #special case x^2-3/4
            if [f.coefficients() for f in F] == [[K(1), K(-3)/4], [K(1)]]\
              or [f.coefficients() for f in F] == [[K(4), K(-3)], [K(4)]]:
                log_file.write('special case -3/4')
                if K == QQ:
                    g = F
                else:
                    G = F.dehomogenize(1)
                    g = G.weil_restriction().homogenize(1)
                per = g.possible_periods()
                per.pop(per.index(2))
                return F.rational_preperiodic_graph(periods=per)
            elif K.degree() > 4:
                return F.rational_preperiodic_graph(prime_bound=[1,5], lifting_prime=5)
            elif K.degree() > 3:
                return F.rational_preperiodic_graph(prime_bound=[1,15], lifting_prime=7)
            else:
                try:
                    return F.rational_preperiodic_graph()
                except ValueError as e:
                    if 'no primes of good reduction' not in str(e):
                        raise
                    #every prime in the default range [1, 20] is bad, e.g. some BCHKW2014 maps
                    log_file.write('no good primes up to 20, using prime_bound [1, 60] for:' + str(function_id) + '\n')
                    return F.rational_preperiodic_graph(prime_bound=[1, 60])
        preper = run_in_child(compute, timeout=timeout, log_file=log_file, key=computation_key('preperiodic', F))
        ## TODO: add graph_id

        periodic = []
        for c in simple_cycles(preper): #not preper.all_simple_cycles(), see simple_cycles
            periodic.append([str(t) for t in c[0]])
        preperiodic_data['rational_periodic_points'] = periodic
        # one point per connected component
        # TODO: needs to be the same order as the components are listed in the graph table

        #identify graph and add if necessary
        graph_id = identify_graph(preper, F, my_cursor, 1, log_file=log_file)
        preperiodic_data['graph_id'] = graph_id

        my_cursor.execute("""INSERT INTO rational_preperiodic_dim_1_NF
            (function_id, base_field_label, rational_periodic_points, graph_id)
            VALUES
            (%(function_id)s, %(base_field_label)s, %(rational_periodic_points)s, %(graph_id)s)
            RETURNING id """,preperiodic_data)
        if my_cursor.rowcount == 0: #error check rowcount after insert
            log_file.write('add_rational_preperiodic_points_NF failure: ' + str(function_id) + ' not inserted \n')
        else:
            log_file.write('add_rational_preperiodic_points_NF: ' + str(function_id) + ' successfully inserted \n')
        log_file.write('rational preperiodic points computed for:' + str(function_id) + '\n')
        return True
    except ChildTimeout:
        log_file.write('timeout: preperiodic points for:' + str(timeout) + ':' + str(function_id) + '\n')
    except Exception as e:
        log_file.write('failure: preperiodic points for:' + str(function_id) + 'with error:' + str(e) + '\n')
        #raise

    return False


def add_reduced_model_NF(function_id, my_cursor, model_name='original', log_file=sys.stdout, timeout=30):
    """
    Compute the reduced model

    coeffs      varchar[],
    resultant   varchar,
    bad_primes  numeric[],
    height      double precision,
    base_field_label varchar,
    conjugation_from_original varchar[],
    conjugation_from_original_base_field_label varchar

    """
    query={}
    query['function_id']=function_id
    log_file.write('Computing reduced model for:' + str(function_id) + '\n')
    try:
        F = get_sage_func_NF(function_id, model_name, my_cursor, log_file=log_file)
        def reduce(dynatomic):
            def compute():
                g, M = F.reduced_form(smallest_coeffs=True, dynatomic=dynatomic,\
                                      return_conjugation=True, start_n=1)
                if M.base_ring() == ZZ:
                    M = M.change_ring(QQ)
                log_file.write('reduced form computed \n')
                if g.base_ring().degree() == 1:
                    bad_primes = g.primes_of_bad_reduction()
                else:
                    bad_primes = list(set([p.norm() for p in g.primes_of_bad_reduction()])) #remove duplicates
                    bad_primes.sort()

                g.normalize_coordinates()
                #reduced model (conjugate by an integral matrix, same base field as F)
                return {'reduced_model.coeffs': [get_coefficients(h) for h in g],
                        'reduced_model.resultant': str(g.resultant()),
                        'reduced_model.bad_primes': [int(p) for p in bad_primes],
                        'reduced_model.height': float(g.global_height())}
            return compute
        try:
            log_file.write('trying reduced with dynatomic for:' + str(function_id) + '\n')
            query.update(run_in_child(reduce(True), timeout=timeout, log_file=log_file, key=computation_key('reduced dynatomic', F)))
        except Exception as e:
            #a timeout (not an Exception) doesn't get a second try, as with the alarm before
            log_file.write('error reduced with dynatomic for:' + str(function_id) + 'with error:' + str(e) + '\n')
            log_file.write('trying reduced with periodic for:' + str(function_id) + '\n')
            query.update(run_in_child(reduce(False), timeout=timeout, log_file=log_file, key=computation_key('reduced periodic', F)))
        bool, K_id = lmfdb_field_label_NF(F.base_ring())
        assert(bool)
        query['reduced_model.base_field_label'] = K_id
        #models['original'].update({'base_field_emb': int(emb_index)})
        #conjugation to original model
        #query['reduced_model.conjugation_from_original'] = [str(t) for r in M for t in r]
        #can these fields be different?
        #assert(M.base_ring()==F.base_ring())
        #query['reduced_model.conjugation_from_original_base_field_label'] = K_id

        my_cursor.execute("""UPDATE functions_dim_1_NF
            SET reduced_model.coeffs = %(reduced_model.coeffs)s,
                reduced_model.resultant = %(reduced_model.resultant)s,
                reduced_model.bad_primes = %(reduced_model.bad_primes)s,
                reduced_model.height = %(reduced_model.height)s,
                reduced_model.base_field_label = %(reduced_model.base_field_label)s
            WHERE
                function_id = %(function_id)s
            """, query)
        if my_cursor.rowcount == 0: #error check rowcount after update
            log_file.write('add_reduced_model_NF failure: ' + str(function_id) + ' not updated \n')
        else:
            log_file.write('add_reduced_model_NF: ' + str(function_id) + ' successfully updated \n')
        log_file.write('reduced model computed: ' + str(function_id) + '\n')
        return True

    except ChildTimeout:
        log_file.write('reduced model timeout: ' + str(timeout) + ':' + str(function_id) + '\n')
    except Exception as e:
        log_file.write('reduced model failure: ' + str(function_id) + 'with error:' + str(e) + '\n')
        #raise
    return False


def is_poly_helper_NF(F):
    """
    Return True if F has a totally ramified fixed point over QQbar, i.e., is
    conjugate to a polynomial - this replaced the built in Sage function
    F.is_polynomial() until that function can be updated in Sage.

    A point is totally ramified exactly when it is a zero of order d-1 of the
    Wronskian (the Jacobian determinant, degree 2d-2), so its minimal polynomial
    is an irreducible factor of multiplicity at least d-1 (hence of degree at
    most 2), and it is fixed exactly when that factor divides the first
    dynatomic polynomial. A degree 2 factor is a twist of z^d whose two totally
    ramified fixed points are conjugate over a quadratic extension.

    Characteristic 0 and degree at least 2 only: with wild ramification (finite
    fields) the ramification index is not 1 + the multiplicity, and in degree 1
    every factor passes.
    """
    # a check totally ramified fixed by checking if the critical points of high enough degree are
    # also fixed points
    wr = F.wronskian_ideal().gen(0)
    D1 = F.dynatomic_polynomial(1)
    d = F.degree()
    for L,e in wr.factor():
        if e >=d-1 and L.divides(D1):
            return True
    return False


def add_is_polynomial_NF(function_id, my_cursor, model_name='original', log_file=sys.stdout, timeout=30):
    """
    Determine if the map is a polynomial map (totally ramified fixed point)

    'is_polynomial'
    """
    log_file.write('starting is_polynomial for:' + str(function_id) + '\n')

    try:
        query={}
        query['function_id']=function_id
        F = get_sage_func_NF(function_id, model_name, my_cursor, log_file=log_file)
        is_poly = run_in_child(lambda: is_poly_helper_NF(F), timeout=timeout, log_file=log_file, key=computation_key('is polynomial', F))

        query['is_polynomial'] = is_poly
        my_cursor.execute("""UPDATE functions_dim_1_NF
            SET is_polynomial = %(is_polynomial)s
            WHERE function_id=%(function_id)s
            """,query)
        if my_cursor.rowcount == 0: #error check rowcount after update
            log_file.write('add_is_polynomial_NF failure: ' + str(function_id) + ' not updated \n')
        else:
            log_file.write('add_is_polynomial_NF: ' + str(function_id) + ' successfully updated \n')
        log_file.write('is polynomial computed: ' + str(function_id) + '\n')
        return True

    except ChildTimeout:
        log_file.write('is_polynomial timeout: ' + str(timeout) + ':' + str(function_id) + '\n')
    except Exception as e:
        log_file.write('is_polynomial failure: ' + str(function_id) + 'with error:' + str(e) + '\n')
        #raise
    return False


def add_monic_centered_model_NF(function_id, my_cursor, model_name='original', log_file=sys.stdout, timeout=30):
    """
    Compute the monic centered model.

    If it hasn't already been checked to be, add_is_polynomial_NF is called.

    coeffs      varchar[],
    resultant   varchar,
    bad_primes  numeric[],
    height      double precision,
    base_field_label varchar,
    conjugation_from_original varchar[],
    conjugation_from_original_base_field_label varchar

    #TODO Note that this has to start from original or the conjugation is wrong

    """
    query={}
    query['function_id'] = function_id

    my_cursor.execute("""SELECT is_polynomial FROM functions_dim_1_NF where function_id = %(function_id)s""",query)
    is_poly= my_cursor.fetchone()['is_polynomial']
    if is_poly is None:
        add_is_polynomial_NF(function_id, my_cursor, model_name=model_name, log_file=log_file, timeout=timeout)
        my_cursor.execute("""SELECT is_polynomial FROM functions_dim_1_NF where function_id = %(function_id)s""",query)
        is_poly= my_cursor.fetchone()['is_polynomial']
    if not is_poly:
        #no monic centered model if not a polynomial
        return True

    monic_centered = {}
    try:
        F = get_sage_func_NF(function_id, model_name, my_cursor, log_file=log_file)
        def compute():
            N = F.domain().dimension()
            G,M,phi = F.normal_form(return_conjugation=True)
            #base field may have changed so normalize again
            G, phi = normalize_function_NF(G, log_file=log_file)
            L = G.base_ring()
            M = matrix(L, N+1, N+1, [phi(t) for r in M for t in r])

            G.normalize_coordinates()
            res = G.resultant()
            #correction to normal form
            G.scale_by(1/G[0].coefficient({G.domain().gen(0):G.degree()}))

            #monic centered model
            values = {}
            values['monic_centered.coeffs'] = [get_coefficients(g) for g in G]
            values['monic_centered.resultant'] = str(G.resultant())
            if L.degree() == 1:
                bad_primes = G.primes_of_bad_reduction()
            else:
                bad_primes = list(set([p.norm() for p in G.primes_of_bad_reduction()])) #remove duplicates
                bad_primes.sort()
            values['monic_centered.bad_primes'] = [int(p) for p in bad_primes]
            values['monic_centered.height'] = float(G.global_height())
            return L, values
        L, values = run_in_child(compute, timeout=timeout, log_file=log_file, key=computation_key('monic centered', F))
        query.update(values)
        # L_id is L's defining polynomial if L is not in the LMFDB (see lmfdb_field_label_NF)
        bool, L_id = lmfdb_field_label_NF(L, log_file=log_file)
        query['monic_centered.base_field_label'] = L_id
        #models['original'].update({'base_field_emb': int(emb_index)})
        #conjugation to original model
        #query['monic_centered.conjugation_from_original'] = [str(t) for r in M for t in r]
        #can these fields be different?
        #query['monic_centered.conjugation_from_original_base_field_label'] = L_id

        my_cursor.execute("""UPDATE functions_dim_1_NF
            SET monic_centered.coeffs = %(monic_centered.coeffs)s,
                monic_centered.resultant = %(monic_centered.resultant)s,
                monic_centered.bad_primes = %(monic_centered.bad_primes)s,
                monic_centered.base_field_label = %(monic_centered.base_field_label)s
            WHERE
                function_id = %(function_id)s
            """, query)

        if my_cursor.rowcount == 0: #error check rowcount after update
            log_file.write('add_monic_centered_model_NF failure: ' + str(function_id) + ' not updated \n')
        else:
            log_file.write('add_monic_centered_model_NF: ' + str(function_id) + ' successfully updated \n')
        log_file.write('monic centered model computed: ' + str(function_id) + '\n')
        return True

    except ChildTimeout:
        log_file.write('monic centered model timeout: ' + str(timeout) + ':' + str(function_id) + '\n')
    except Exception as e:
        log_file.write('monic centered model failure: ' + str(function_id) + 'with error:' + str(e) + '\n')
        #raise
    return False


def add_chebyshev_model_NF(function_id, my_cursor, model_name='original', log_file=sys.stdout, timeout=30):
    """
    Determine if chebyshev, i.e., conjugate over QQbar to +-T_d.

    if 'is_polynomial' is not set, add_is_polynomial is called.

    if 'is_pcf' is not set, add_is_pcf is called.

    is_Chebshyev is set

    A postcritically finite polynomial f of degree d is conjugate to +-T_d if and only if,
    counting finite points only:

    1. f has d-1 distinct critical points (all simple);
    2. the post-critical set P has exactly 2 points;
    3. no critical point is in P (every critical point is strictly preperiodic).

    Why: every critical point maps into P and f(P) is in P, so f^{-1}(P) has
    2d - (d-1) = d+1 points and contains P and the d-1 critical points; so it is exactly
    P union the critical points. Weight 2 on P and infinity at infinity is then an invariant
    orbifold of type (2, 2, infinity), so f is conjugate to +-T_d (Milnor).
    """
    query={}
    query['function_id']=function_id
    log_file.write('starting chebyshev model for:' + str(function_id) + '\n')
    my_cursor.execute("""SELECT is_polynomial FROM functions_dim_1_NF where function_id = %(function_id)s""",query)
    is_poly= my_cursor.fetchone()['is_polynomial']
    if is_poly is None:
        add_is_polynomial_NF(function_id, my_cursor, model_name=model_name, log_file=log_file, timeout=timeout)
        my_cursor.execute("""SELECT is_polynomial FROM functions_dim_1_NF where function_id = %(function_id)s""",query)
        is_poly= my_cursor.fetchone()['is_polynomial']
    if is_poly is None:
        #unknown (e.g. timed out): store nothing, so it is a missing step on a rerun
        log_file.write('chebyshev not determined, is_polynomial unknown for:' + str(function_id) + '\n')
        return False
    if not is_poly:
        #not chebyshev if not a polynomial
        query['is_chebyshev']=False
        my_cursor.execute("""UPDATE functions_dim_1_NF
            SET is_chebyshev = %(is_chebyshev)s
            WHERE
                function_id = %(function_id)s
            """, query)
        if my_cursor.rowcount == 0: #error check rowcount after update
            log_file.write('add_chebyshev_model_NF failure: ' + str(function_id) + ' not updated \n')
        else:
            log_file.write('add_chebyshev_model_NF: ' + str(function_id) + ' successfully updated \n')
        log_file.write('chebyshev model done for:' + str(function_id) + '\n')
        return True
    #check if chebyshev - Milnor
    my_cursor.execute("""SELECT is_pcf FROM functions_dim_1_NF where function_id = %(function_id)s""",query)
    is_pcf = my_cursor.fetchone()['is_pcf']
    if is_pcf is None:
        add_is_pcf(my_cursor, function_id, model_name=model_name, bool_add_field=True, log_file=log_file, timeout=timeout)
        my_cursor.execute("""SELECT is_pcf FROM functions_dim_1_NF where function_id = %(function_id)s""",query)
        is_pcf = my_cursor.fetchone()['is_pcf']
    if is_pcf is None:
        #unknown (e.g. timed out): store nothing, so it is a missing step on a rerun
        log_file.write('chebyshev not determined, is_pcf unknown for:' + str(function_id) + '\n')
        return False
    if not is_pcf:
        #not chebyshev if not pcf
        query['is_chebyshev'] = False
        my_cursor.execute("""UPDATE functions_dim_1_NF
            SET is_chebyshev = %(is_chebyshev)s
            WHERE
                function_id = %(function_id)s
            """, query)
        if my_cursor.rowcount == 0: #error check rowcount after update
            log_file.write('add_chebyshev_model_NF failure: ' + str(function_id) + ' not updated \n')
        else:
            log_file.write('add_chebyshev_model_NF: ' + str(function_id) + ' successfully updated \n')
        log_file.write('chebyshev model done for:' + str(function_id) + '\n')
        return True
    try:
        F = get_sage_func_NF(function_id, model_name, my_cursor, log_file=log_file)
        def compute():
            try:
                Fbar = F.change_ring(QQbar)
            except ValueError:
                Fbar = F.change_ring(F.base_ring().embeddings(QQbar)[0])
            d = F.degree()
            Pbar = Fbar.domain()
            crit, post_crit = get_post_critical(Fbar)
            #the three conditions in the docstring, finite points only
            inf = Pbar([1,0])
            finite_crit = [Q for Q in crit if Q != inf]
            finite_post = [Q for Q in post_crit if Q != inf]
            return (len(finite_crit) == d-1 and len(finite_post) == 2
                    and all(Q not in post_crit for Q in finite_crit))
        is_cheby = run_in_child(compute, timeout=timeout, log_file=log_file, key=computation_key('chebyshev', F))
        query['is_chebyshev'] = is_cheby
        if not is_cheby:
            log_file.write('not chebyshev:' + str(function_id) + '\n')
            my_cursor.execute("""UPDATE functions_dim_1_NF
            SET is_chebyshev = %(is_chebyshev)s
            WHERE
                function_id = %(function_id)s
            """, query)
            if my_cursor.rowcount == 0: #error check rowcount after update
                log_file.write('add_chebyshev_model_NF failure: ' + str(function_id) + ' not updated \n')
            else:
                log_file.write('add_chebyshev_model_NF: ' + str(function_id) + ' successfully updated \n')
            return True
        #else is chebyshev

        query['is_chebyshev'] = True
        my_cursor.execute("""UPDATE functions_dim_1_NF
            SET is_chebyshev = %(is_chebyshev)s
            WHERE
                function_id = %(function_id)s
            """, query)
        if my_cursor.rowcount == 0: #error check rowcount after update
            log_file.write('add_chebyshev_model_NF failure: ' + str(function_id) + ' not updated \n')
        else:
            log_file.write('add_chebyshev_model_NF: ' + str(function_id) + ' successfully updated \n')
        log_file.write('chebyshev model done for:' + str(function_id) + '\n')
        return True


    except ChildTimeout:
        log_file.write('chebyshev model timeout: ' + str(timeout) + ':' + str(function_id) + '\n')
    except Exception as e:
        log_file.write('chebyshev model failure: ' + str(function_id) + 'with error:' + str(e) + '\n')
        #raise
    return False


def add_newton_model_NF(function_id, my_cursor, model_name='original', log_file=sys.stdout, timeout=30):
    """
    Determine if newton and compute the associated newton polynomial
    See 1510.02271 for a possible newton citation

    'is_newton'
    newton_polynomial_coeffs  varchar[],
    """
    query={}
    query['function_id']=function_id
    log_file.write('starting newton model for:' + str(function_id) + '\n')
    #check if newton map
    try:
        F = get_sage_func_NF(function_id, model_name, my_cursor)
        def compute():
            #returns None if not newton, else the coefficients of the newton polynomial
            N = F.domain().dimension()
            sigma_1 = F.sigma_invariants(1)
            d = ZZ(F.degree())
            newton_sigma = [d/(d-1)] + [0 for _ in range(d)] #almost newton
            if sigma_1 != newton_sigma:
                return None
            #else is newton
            try:
                Fbar = F.change_ring(QQbar)
            except ValueError:
                Fbar = F.change_ring(F.base_ring().embeddings(QQbar)[0])
            Pbar = Fbar.domain()
            fixed = Fbar.periodic_points(1)
            for Q in fixed:
                if Fbar.multiplier(Q,1) != 0:
                    inf = Q
                    break
            if inf != Pbar([1,0]):
                #need to move inf to infinity
                fixed.remove(inf)
                source = [inf] + fixed[:2]
                target = [Pbar([1,0]), Pbar([0,1]), Pbar([1,1])]
                M = Pbar.point_transformation_matrix(source, target)
                M = M.inverse()
                newton = Fbar.conjugate(M)
                K, el, psi = number_field_elements_from_algebraics([t for r in M for t in r])
                L, phi = normalize_field_NF(K, log_file=log_file)
                M = matrix(L, N+1, N+1, [phi(t) for t in el])

                newton = newton._number_field_from_algebraics()
                #normalize base field
                newton, phi = normalize_function_NF(newton, log_file)
                #fix variable names
                PN = ProjectiveSpace(newton.base_ring(), Pbar.dimension(), Pbar.variable_names())
                RN = PN.coordinate_ring()
                newton = DynamicalSystem([RN(newt) for newt in newton], domain=PN)
            else:
                newton = F
                L = F.base_ring()
                M = matrix(QQ,2,2,[1,0,0,1])

            N_aff = newton.dehomogenize(1)
            z = N_aff.domain().gen(0)
            Npoly = (z-N_aff[0]).numerator()
            assert(Npoly.derivative(z) == (z-N_aff[0]).denominator()), "not actually newton"

            C = []
            z = Npoly.parent().gen(0)
            for i in range(0,Npoly.degree()+1):
                C.append(str(Npoly.coefficient({z:i})))
            return C
        C = run_in_child(compute, timeout=timeout, log_file=log_file, key=computation_key('newton', F))
        if C is None:
            query['is_newton'] = False
            my_cursor.execute("""UPDATE functions_dim_1_NF
                SET is_newton = %(is_newton)s
                WHERE
                    function_id = %(function_id)s
                """, query)
            if my_cursor.rowcount == 0: #error check rowcount after update
                log_file.write('add_newton_model_NF failure: ' + str(function_id) + ' not updated \n')
            else:
                log_file.write('add_newton_model_NF: ' + str(function_id) + ' successfully updated \n')
            log_file.write('newton model done for:' + str(function_id) + '\n')
            return True
        query['is_newton'] = True
        query['newton_polynomial_coeffs'] = C

        my_cursor.execute("""UPDATE functions_dim_1_NF
            SET newton_polynomial_coeffs = %(newton_polynomial_coeffs)s,
                is_newton = %(is_newton)s
            WHERE
                function_id = %(function_id)s
            """, query)

        if my_cursor.rowcount == 0: #error check rowcount after update
            log_file.write('add_newton_model_NF failure: ' + str(function_id) + ' not updated \n')
        else:
            log_file.write('add_newton_model_NF: ' + str(function_id) + ' successfully updated \n')
        log_file.write('newton model done for:' + str(function_id) + '\n')
        return True

    except ChildTimeout:
        log_file.write('newton model timeout: ' + str(timeout) + ':' + str(function_id) + '\n')
    except Exception as e:
        log_file.write('newton model failure: ' + str(function_id) + 'with error:' + str(e) + '\n')
        #raise
    return False



def add_is_lattes_NF(function_id, my_cursor, model_name='original', log_file=sys.stdout, timeout=30):
    """
    Determine if lattes. Updates is_pcf if not known

    'is_lattes'
    """
    log_file.write('starting is lattes for:' + str(function_id) + '\n')
    query={}
    query['function_id']=function_id
    # must be pcf
    my_cursor.execute("""SELECT is_pcf FROM functions_dim_1_NF where function_id = %(function_id)s""",query)
    is_pcf = my_cursor.fetchone()['is_pcf']
    if is_pcf is None:
        add_is_pcf(my_cursor, function_id, model_name=model_name, bool_add_field=True, log_file=log_file, timeout=timeout)
        my_cursor.execute("""SELECT is_pcf FROM functions_dim_1_NF where function_id = %(function_id)s""",query)
        is_pcf = my_cursor.fetchone()['is_pcf']
    if is_pcf is None:
        #unknown (e.g. timed out): store nothing, so it is a missing step on a rerun
        log_file.write('lattes not determined, is_pcf unknown for:' + str(function_id) + '\n')
        return False
    if not is_pcf:
        #not lattes if not pcf
        query['is_lattes']=False
        my_cursor.execute("""UPDATE functions_dim_1_NF
            SET is_lattes = %(is_lattes)s
            WHERE
                function_id = %(function_id)s
            """, query)
        if my_cursor.rowcount == 0: #error check rowcount after update
            log_file.write('add_is_lattes_NF failure: ' + str(function_id) + ' not updated \n')
        else:
            log_file.write('add_is_lattes_NF ' + str(function_id) + ' successfully updated \n')
        log_file.write('lattes done for:' + str(function_id) + '\n')
        return True

    #check if lattes map
    try:
        F = get_sage_func_NF(function_id, model_name, my_cursor, log_file=log_file)
        def compute():
            d = ZZ(F.degree())
            try:
                Fbar = F.change_ring(QQbar)
            except ValueError:
                Fbar = F.change_ring(F.base_ring().embeddings(QQbar)[0])
            Pbar = Fbar.domain()

            crit, post_crit = get_post_critical(Fbar)
            if (len(crit) == 2*d - 2) and \
                (len(set(post_crit).difference(set(crit))) == 4):
                is_lattes = True
                #TODO get curve
                """
                try:
                    if timeout != 0:
                        alarm(timeout)
                    P2.<z,w> = ProjectiveSpace(QQbar,1)
                    T = 1
                    for t in post_crit:
                        T = T*(z-t[0])
                    C = Curve(w^2-T)
                    Q = C(post_crit[0][0],0)
                    E = EllipticCurve_from_plane_curve(C,Q)
                    mult_1 = F.multiplier_spectra(1)
                    for t in mult_1:#multipliers are m, -m, m^2
                        if t^2 in mult_1:
                            m = t
                            break
                    m = max([-m,m])
                    f['lattes_info'] = {'curve': str(E.defining_polynomial()), 'LMFDB_label' : 'xxxx', 'm' : str(m)}
                except AlarmInterrupt:
                    log_file.write('timeout lattes: ' + str(timeout) + ':' + models['original']['polys']['val'] + '\n')
                """
            else:
               is_lattes = False
            return is_lattes
        is_lattes = run_in_child(compute, timeout=timeout, log_file=log_file, key=computation_key('lattes', F))

        query['is_lattes'] = is_lattes
        my_cursor.execute("""UPDATE functions_dim_1_NF
            SET is_lattes = %(is_lattes)s
            WHERE
                function_id = %(function_id)s
            """, query)
        log_file.write('is lattes complete for ' + str(function_id) + '\n')
        if my_cursor.rowcount == 0: #error check rowcount after update
            log_file.write('add_is_lattes_NF failure: ' + str(function_id) + ' not updated \n')
        else:
            log_file.write('add_is_lattes_NF ' + str(function_id) + ' successfully updated \n')
        return True

    except ChildTimeout:
        log_file.write('is lattes timeout: ' + str(timeout) + ':' + str(function_id) + '\n')
    except Exception as e:
        log_file.write('is lattes failure: ' + str(function_id) + 'with error:' + str(e) + '\n')
        #raise
    return False


def add_smallest_height(function_id, my_cursor, B=None, point=None, err=None, model_name='original', log_file=sys.stdout, timeout=30):
    """
    Add the point of smallest positive canonical height ratio defined over the base field
    as well as the point which achieves this height

    The ratio is the canonical height of the point divided by the largest height of
    the first sigma invariants. If point is given, only that point is used.
    
    If a bound is given (and no point) up to that height bound is searched.
    
    If no bound is given, it searches up to the height difference bound, which gives
    the provable smallest nonzero canonical height, but is very slow.

    The point is in the coordinates of model_name ('original', 'reduced' or
    'monic_centered'), which is stored with it.

    err is the error bound for the canonical heights. If None, it is 1/1000 of the
    smallest ratio expected in this degree (arXiv:2601.11482): 10^(-3d/2) for
    polynomials and 10^(-2d) for rational maps (also used when is_polynomial is unknown).

    'smallest_height_ratio', 'smallest_height_point', 'smallest_height_model'
    """
    log_file.write('starting smallest height for:' + str(function_id) + '\n')
    if model_name not in ['original', 'reduced', 'monic_centered']:
        raise ValueError('model_name must be original, reduced or monic_centered')
    query={}
    query['function_id']=function_id
    query['smallest_height_model'] = model_name.replace('_', ' ') #display_model_type spelling
    my_cursor.execute("""SELECT smallest_height_ratio, smallest_height_point, degree, is_polynomial
        FROM functions_dim_1_NF WHERE function_id = %(function_id)s""", query)
    G = my_cursor.fetchone()
    if G is None:
        log_file.write('smallest height failure: ' + str(function_id) + ' not in database\n')
        return False
    if G['smallest_height_ratio'] is not None:
        log_file.write('smallest height already in database for:' + str(function_id) + '\n')
        return True
    if err is None:
        d = G['degree']
        # comes from estimates in Hutz2026
        if G['is_polynomial']:
            err = 10**(-1.5*d)/1000
        else:
            err = 10**(-2.0*d)/1000

    try:
        F = get_sage_func_NF(function_id, model_name, my_cursor, log_file=log_file)
        def compute():
            h_F = max([sig.global_height() for sig in F.sigma_invariants(1)])
            P = F.domain()
            
            if not point is None:
                h_Q = F.canonical_height(P(point),error_bound=err)
                return float(h_Q/h_F), str(P(point))
            #no point given, need to search
            #if bound is given use that bound, if not use the difference
            # in the canonical height bound
            bound = B
            if bound is None:
                bound = exp(F.height_difference_bound())
            smallest = None
            for Q in P.points_of_bounded_height(bound=bound):
                if not Q.is_preperiodic(F):
                    h_Q = F.canonical_height(P(Q),error_bound=err)
                    ratio = h_Q/h_F
                    if smallest is None or ratio < smallest[0]:
                        smallest = [ratio, Q]
            if smallest is None:
                return None
            return float(smallest[0]), str(smallest[1])
        smallest = run_in_child(compute, timeout=timeout, log_file=log_file, key=computation_key('smallest height', F, point, err, B))
        if smallest is None:
            log_file.write('smallest height failure: no non-preperiodic point found for:' + str(function_id) + '\n')
            return False

        query['smallest_height_ratio'], query['smallest_height_point'] = smallest
        my_cursor.execute("""UPDATE functions_dim_1_NF
            SET smallest_height_ratio = %(smallest_height_ratio)s,
                smallest_height_point = %(smallest_height_point)s,
                smallest_height_model = %(smallest_height_model)s
            WHERE function_id=%(function_id)s
            """,query)
        if my_cursor.rowcount == 0: #error check rowcount after update
            log_file.write('add_smallest_height failure: ' + str(function_id) + ' not updated \n')
        else:
            log_file.write('add_smallest_height: ' + str(function_id) + ' successfully updated \n')
        log_file.write('smallest height computed for:' + str(function_id) + '\n')
        return True

    except ChildTimeout:
        log_file.write('smallest height timeout: ' + str(timeout) + ':' + str(function_id) + '\n')
    except Exception as e:
        log_file.write('smallest height failure: ' + str(function_id) + 'with error:' + str(e) + '\n')
        #raise
    return False


def add_citations_NF(function_id, citations, my_cursor, log_file=sys.stdout):
    """
        Add the id of the citations for this functions
    """
    #make sure they are ints
    if citations == []:
        log_file.write('no citations for ' + str(function_id) + '\n')
        return True
    num_cites = []
    for cite in citations:
        my_cursor.execute("""SELECT
            id
             FROM citations
            WHERE label=%s
            """,[cite])
        num_cites.append(my_cursor.fetchone()['id'])

    my_cursor.execute("""SELECT
        citations
         FROM functions_dim_1_NF
        WHERE function_id=%s
        """,[function_id])
    #merge and sort the new list of citations
    if my_cursor.rowcount == 0:
        new_cites = sorted(num_cites)
    else:
        cites = my_cursor.fetchone()['citations']
        if cites is None:
            new_cites = sorted(num_cites)
        else:
            new_cites = sorted(list(set(cites+num_cites)))
    log_file.write('new citations list for ' + str(function_id) + ' is ' + str(new_cites) + '\n')
    my_cursor.execute("""UPDATE functions_dim_1_NF
        SET citations = %s
        WHERE
            function_id = %s
        """, [new_cites, function_id])
    if my_cursor.rowcount == 0: #error check rowcount after update
        log_file.write('Citations update failure: ' + str(function_id) + '\n')
    else:
        log_file.write('Citations update: ' + str(function_id) + ' successful \n')   
    log_file.write('done\n')
    return my_cursor.rowcount

def function_in_family_NF(f, F, maxk=3):
    """
    see if f is a member of the family F

    TODO: Make this more efficient by considering k=1, then k=2, then k=3

    TODO: What to do when I.dimenion() > 0?
    """
    sigmas = []
    fsigmas = []
    for k in range(1,maxk+1):
        sigmas.append([str(v) for v in F.sigma_invariants(k)])
        fsigmas.append(f.sigma_invariants(k))
    num_sigmas = []
    S = PolynomialRing(F.base_ring().base_ring(),F.base_ring().ngens(),'t')
    SF = FractionField(S)
    for k in range(maxk):
        num_sigmas.append([SF(v) for v in sigmas[k]])
    L = []
    for k in range(maxk):
        for i in range(len(num_sigmas[k])):
            L.append(fsigmas[k][i]*num_sigmas[k][i].denominator() - num_sigmas[k][i].numerator())
    I = S.ideal(L)
    for v in I.variety():
        g = F.specialization(v)
        if f.change_ring(QQbar).is_conjugate(g.change_ring(QQbar), num_cpus=1): #see check_worker_results
            return True,v
    return False,{}

def add_families_NF(function_id, my_cursor, log_file=sys.stdout, f_sigmas=None, timeout=30):
    """
        Check if F is a member of any family in the table of families.
        Add those families to the record

        f_sigmas - [sigma_invariants(1), sigma_invariants(2)] of the function, if the
        caller already has them. They may be over a different copy of the field (see
        below), or over another field when a conjugate was found there; either way the
        stored function has the same hashes, so the same strings over its own field.

        Each family's membership test (the variety of its sigma invariants and a
        conjugacy check over QQbar) runs in a child with the timeout. If any of them
        times out or fails nothing is stored, so family stays null: a missing step.
    """
    log_file.write('starting families for:' + str(function_id) + '\n')
    my_cursor.execute("""SELECT degree, base_field_label, family
            FROM functions_dim_1_NF where function_id = %s""",[function_id])
    if my_cursor.rowcount == 0:
        log_file.write('No database entry for ' + str(function_id) + '\n')
        return False
    func_vals = my_cursor.fetchone()
    f = get_sage_func_NF(function_id, 'original', my_cursor)
    d = func_vals['degree']
    K = get_sage_field_NF(func_vals['base_field_label'])
    families = func_vals['family']
    if families is None:
        families = []
    my_cursor.execute("""SELECT family_id, base_field_label, num_parameters
            FROM families_dim_1_NF where degree = %s""",[d])
    if my_cursor.rowcount == 0:
        return False
    fams = [(fam['family_id'], fam['num_parameters']) for fam in my_cursor.fetchall()]
    # the database reads before the children: they must not use the cursor
    fams = [(fam_id, n, get_sage_family_NF(fam_id, my_cursor, log_file=log_file)) for fam_id, n in fams]
    if f_sigmas is not None:
        #by string: get_sage_field_NF's K need not be the same Sage parent as the
        #caller's field (over Q(i) they compared unequal)
        f_sigmas = [[str(v) for v in sig] for sig in f_sigmas]

    for fam_id, n, F_fam in fams:
        def compute():
            if f_sigmas is None:
                func_sig = [f.sigma_invariants(k) for k in [1, 2]]
            else:
                func_sig = [[K(v) for v in sig] for sig in f_sigmas]
            # TODO: what if the function is defined over an extension of the family base field?
            # assume for now that the family is defined over QQ
            S = PolynomialRing(K, n, 't')
            SF = FractionField(S)
            L = []
            for k in [1, 2]:
                # compute the family sigmas and
                # move the function sigmas to the same ring
                fam_sigmas = [SF(v) for v in F_fam.sigma_invariants(k)]
                func_sigmas = [S(v) for v in func_sig[k-1]]
                for i in range(len(fam_sigmas)):
                    L.append(func_sigmas[i]*fam_sigmas[i].denominator() - fam_sigmas[i].numerator())
            I = S.ideal(L)
            phi_bar = K.embeddings(QQbar)[0]
            fbar = f.change_ring(phi_bar)
            F = F_fam.change_ring(S)
            for v in I.variety():
                g = F.specialization(v)
                gbar = g.change_ring(phi_bar)
                #serial: with workers, a failed one ('NO DATA') makes is_conjugate True
                #(see check_worker_results); this way its error is raised
                if fbar.is_conjugate(gbar, num_cpus=1):
                    return True
            return False
        try:
            is_member = run_in_child(compute, timeout=timeout, log_file=log_file,
                                     key=computation_key('family', f, F_fam))
        except ChildTimeout:
            log_file.write('families timeout: ' + str(timeout) + ':' + str(function_id) + ' family ' + str(fam_id) + '\n')
            return False
        except Exception as e:
            log_file.write('families failure: ' + str(function_id) + ' family ' + str(fam_id) + ' with error:' + str(e) + '\n')
            return False
        if is_member:
            families.append(fam_id)

    #remove any duplicates
    families = sorted(list(set(families)))
    log_file.write('Updating families for ' + str(function_id) + ' to ' + str(families) + '\n')
    # TODO: merge citation lists too!
    my_cursor.execute("""UPDATE functions_dim_1_NF
        SET family = %s
        WHERE function_id=%s
        """,[families, function_id])
    if my_cursor.rowcount == 0: #error check rowcount after update
        log_file.write('Families update failure:' + str(function_id) + '\n')
        return False
    log_file.write('Families updated: ' + str(function_id) + ' successful \n')
    return True

def stored_model_point_NF(F, function_id, point, my_cursor, log_file=sys.stdout):
    """
    Given a point in the coordinates of F, return the point over the normalized field
    and the name of the stored model of function_id that is F ('original',
    'monic_centered' or 'reduced'), so the point can be used with that model.

    Returns (None, 'original') if no stored model is F, e.g. F was found as a conjugate.
    """
    K0 = F.base_ring()
    G, phi = normalize_function_NF(F, log_file=log_file)
    given_coeffs = [get_coefficients(g) for g in G]
    H = DynamicalSystem(list(G), domain=G.domain())
    H.normalize_coordinates()
    coeffs = [get_coefficients(g) for g in H]
    my_cursor.execute("""SELECT (original_model).coeffs AS original, (monic_centered).coeffs AS monic_centered,
            (reduced_model).coeffs AS reduced
        FROM functions_dim_1_NF WHERE function_id=%s""", [function_id])
    models = my_cursor.fetchone()
    for model_name in ['original', 'monic_centered', 'reduced']:
        if models[model_name] in [coeffs, given_coeffs]:
            return [phi(K0(c)) for c in point], model_name
    log_file.write('no stored model of ' + str(function_id) + ' is the given map, the point is not used\n')
    return None, 'original'


def add_function_all_NF(F, my_cursor, citations=[], log_file=sys.stdout, timeout=30, smallest_height_point=None,
                        compute_missing=None):
    """
    add all entries for one dynamical system

    smallest_height_point - a point, in the coordinates of F, of smallest height ratio
    (e.g. from a paper): its ratio is stored, as long as F is one of the stored models
    of the function. Without a usable point no smallest height is computed: searching
    for one is slow, so call add_smallest_height directly for that.

    timeout - in seconds, for each computation, unless DYNABASE_TIMEOUT is set (build_timeout)

    compute_missing - for a function already in the database (possibly as a conjugate of a
    different model): whether to rerun each step whose result is missing (its column is
    null, e.g. it timed out). None means DYNABASE_COMPUTE_MISSING (build_compute_missing).
    Either way it gets the citations, and its rational preperiodic points over F's field if
    that isn't the function's own field (new data); with it, over its own field too.
    """
    #TODO add parameter to overwrite data in the database

    timeout = build_timeout(timeout)
    if compute_missing is None:
        compute_missing = build_compute_missing()
    sigmas = {}
    is_new, F_id = add_function_NF(F, my_cursor, log_file=log_file, timeout=timeout, sigmas=sigmas) #has timeout
    f_sigmas = [sigmas[1], sigmas[2]] if sigmas else None
    K = F.base_ring()
    K, phi = normalize_field_NF(K)
    bool, base_field_label = lmfdb_field_label_NF(K)
    sh_point, sh_model = None, 'original'
    if smallest_height_point is not None:
        sh_point, sh_model = stored_model_point_NF(F, F_id, smallest_height_point, my_cursor, log_file=log_file)

    if is_new:
        add_citations_NF(F_id, citations, my_cursor, log_file=log_file)
        add_is_pcf(my_cursor, F_id, 'original', bool_add_field=True, log_file=log_file, timeout=timeout)
        add_critical_portrait(F_id, my_cursor, 'original', log_file=log_file, timeout=timeout)
        add_automorphism_group_NF(F_id, my_cursor, 'original', log_file=log_file, timeout=timeout)
        add_rational_preperiodic_points_NF(F_id, my_cursor, field_label=base_field_label, log_file=log_file, timeout=timeout)
        add_reduced_model_NF(F_id, my_cursor, log_file=log_file, timeout=timeout)
        add_is_polynomial_NF(F_id, my_cursor, log_file=log_file, timeout=timeout)
        add_monic_centered_model_NF(F_id, my_cursor, log_file=log_file, timeout=timeout)
        add_chebyshev_model_NF(F_id, my_cursor, log_file=log_file, timeout=timeout)
        add_newton_model_NF(F_id, my_cursor, log_file=log_file, timeout=timeout)
        add_is_lattes_NF(F_id, my_cursor, log_file=log_file, timeout=timeout)
        choose_display_model(F_id, my_cursor, log_file=log_file)
        add_families_NF(F_id, my_cursor, log_file=log_file, f_sigmas=f_sigmas, timeout=timeout)
        if sh_point is not None:
            add_smallest_height(F_id, my_cursor, point=sh_point, model_name=sh_model, log_file=log_file, timeout=timeout)
    else:
        # already in the database, possibly as a conjugate of a different
        # model - credit this source too (add_citations_NF merges, no duplicates)
        add_citations_NF(F_id, citations, my_cursor, log_file=log_file)
        # with compute_missing, rerun any step whose result is missing, e.g. it timed out when
        # the function was added. reduced (number fields) and family (no families of that
        # degree) can be missing legitimately; those reruns fail or return quickly
        my_cursor.execute("""SELECT is_pcf, cp_field_of_defn, critical_portrait_graph_id, automorphism_group_cardinality,
                (reduced_model).coeffs AS reduced_model, is_polynomial, (monic_centered).coeffs AS monic_centered,
                is_chebyshev, is_newton, is_lattes, family, smallest_height_ratio,
                automorphism_group_iso_type, (original_model).base_field_label AS own_field_label
            FROM functions_dim_1_NF WHERE function_id=%s""", [F_id])
        G = my_cursor.fetchone()
        own_field_label = G['own_field_label']
        # over another field the preperiodic points are new data, not a missing item
        if compute_missing or base_field_label != own_field_label:
            add_rational_preperiodic_points_NF(F_id, my_cursor, field_label=base_field_label, log_file=log_file, timeout=timeout)
        if not compute_missing:
            return F_id
        missing = [k for k, v in G.items() if v is None and k != 'own_field_label']
        # no critical portrait unless pcf, no monic centered model unless a polynomial
        if G['is_pcf'] == False:
            missing = [k for k in missing if k != 'critical_portrait_graph_id']
        if G['is_polynomial'] == False:
            missing = [k for k in missing if k != 'monic_centered']
        # no smallest height unless a point was given
        if sh_point is None:
            missing = [k for k in missing if k != 'smallest_height_ratio']
        if missing:
            log_file.write('rerunning missing ' + str(missing) + ' for:' + str(F_id) + '\n')
        if 'is_pcf' in missing:
            add_is_pcf(my_cursor, F_id, 'original', bool_add_field=True, log_file=log_file, timeout=timeout)
        elif 'cp_field_of_defn' in missing:
            add_cp_field_of_defn_NF(F_id, my_cursor, 'original', log_file=log_file, timeout=timeout)
        if 'critical_portrait_graph_id' in missing:
            add_critical_portrait(F_id, my_cursor, 'original', log_file=log_file, timeout=timeout)
        if 'automorphism_group_cardinality' in missing or 'automorphism_group_iso_type' in missing:
            add_automorphism_group_NF(F_id, my_cursor, 'original', log_file=log_file, timeout=timeout)
        if 'reduced_model' in missing:
            add_reduced_model_NF(F_id, my_cursor, log_file=log_file, timeout=timeout)
        if 'is_polynomial' in missing:
            add_is_polynomial_NF(F_id, my_cursor, log_file=log_file, timeout=timeout)
        if 'monic_centered' in missing:
            add_monic_centered_model_NF(F_id, my_cursor, log_file=log_file, timeout=timeout)
        if 'is_chebyshev' in missing:
            add_chebyshev_model_NF(F_id, my_cursor, log_file=log_file, timeout=timeout)
        if 'is_newton' in missing:
            add_newton_model_NF(F_id, my_cursor, log_file=log_file, timeout=timeout)
        if 'is_lattes' in missing:
            add_is_lattes_NF(F_id, my_cursor, log_file=log_file, timeout=timeout)
        if missing:
            choose_display_model(F_id, my_cursor, log_file=log_file)
        if 'family' in missing:
            add_families_NF(F_id, my_cursor, log_file=log_file, f_sigmas=f_sigmas, timeout=timeout)
        if 'smallest_height_ratio' in missing:
            add_smallest_height(F_id, my_cursor, point=sh_point, model_name=sh_model, log_file=log_file, timeout=timeout)

    return F_id
