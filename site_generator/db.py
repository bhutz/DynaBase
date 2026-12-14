"""
Read-only data access for the static site generator.

Connects with plain psycopg2 (no Sage needed - the site only reads columns
that have already been computed and stored by the extreme_examples_data/ scripts).

IMPORTANT: as of 2026-09-22 the 'postgresql' (Neon, remote) section in
database.ini is stale/outdated. Generate against 'postgresql_local' until
told otherwise.
"""

# ****************************************************************************
#       Copyright (C) 2026 Ben Hutz <benjamin.hutz@slu.edu>
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#                  https://www.gnu.org/licenses/
# ****************************************************************************

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import psycopg2
import psycopg2.extras
from config import load_config

from labels import field_degree_from_label


def connect(section='postgresql_local'):
    config = load_config(section=section)
    conn = psycopg2.connect(**config)
    return conn


def get_functions_dim_1(conn, degree, is_polynomial):
    """
    is_polynomial None means both types, here and in the other per-page queries
    (the "All maps" pages), including functions whose is_polynomial is null.

    All dimension-1 (function, field) pairs of the given degree and
    polynomial/rational type: one row per rational_preperiodic_dim_1_NF row,
    i.e. per field the function's rational preperiodic points were computed
    over - not just the function's own base field. A function first loaded
    over QQ can also carry data over quadratic fields (e.g. a Doyle-Faber-Krumm
    x^2+c with rational c); each such pair belongs in the table for *its*
    field's degree. base_field_label / base_field_degree here are the pair's
    field, the degree read off the label by field_degree_from_label (in
    Python, since a field not in the LMFDB is labeled by its polynomial).

    Functions with no preperiodic data at all still get one row (over their
    own field, graph columns null) so the caller can report them.

    Ordered by preperiodic row id = insertion order = the order the
    extreme_examples_data/ files were loaded, so "first" means first loaded.
    """
    cur = conn.cursor(cursor_factory=psycopg2.extras.DictCursor)
    cur.execute("""
        SELECT
            f.function_id,
            COALESCE(r.base_field_label, f.base_field_label) AS base_field_label,
            r.id AS preperiodic_id,
            f.sigma_one,
            f.sigma_two,
            f.ordinal,
            f.citations,
            f.display_model,
            (f.original_model).coeffs   AS original_coeffs,
            (f.reduced_model).coeffs    AS reduced_coeffs,
            (f.monic_centered).coeffs   AS monic_coeffs,
            r.graph_id,
            g.cardinality,
            g.periodic_cycles,
            g.preperiodic_components,
            g.max_tail
        FROM functions_dim_1_nf f
        LEFT JOIN rational_preperiodic_dim_1_nf r ON r.function_id = f.function_id
        LEFT JOIN graphs_dim_1_nf g ON g.graph_id = r.graph_id
        WHERE f.degree = %(degree)s AND (%(is_polynomial)s::boolean IS NULL OR f.is_polynomial = %(is_polynomial)s)
        ORDER BY r.id NULLS LAST, f.function_id
    """, {'degree': degree, 'is_polynomial': is_polynomial})
    rows = [dict(row) for row in cur.fetchall()]
    for row in rows:
        row['base_field_degree'] = field_degree_from_label(row['base_field_label'])
    return rows


def get_pcf_functions_dim_1(conn, degree, is_polynomial):
    """
    Dimension-1 functions of the given degree and type with is_pcf true, with
    their critical portrait (the critical points and their forward orbits, a
    graphs_dim_1_NF row - critical_portrait_graph_id is stored as varchar).
    Being PCF is a property of the function itself, so this is one row per
    function over its own field, not per (function, field) pair.
    Also returns how many functions of this degree/type have is_pcf null
    (not computed), so the caller can report them.
    """
    cur = conn.cursor(cursor_factory=psycopg2.extras.DictCursor)
    cur.execute("""
        SELECT
            f.function_id,
            f.base_field_label,
            f.sigma_one,
            f.sigma_two,
            f.ordinal,
            f.citations,
            f.display_model,
            (f.original_model).coeffs   AS original_coeffs,
            (f.reduced_model).coeffs    AS reduced_coeffs,
            (f.monic_centered).coeffs   AS monic_coeffs,
            f.cp_cardinality,
            f.cp_field_of_defn,
            f.rational_twists,
            g.graph_id                  AS portrait_graph_id,
            g.cardinality               AS portrait_cardinality,
            g.periodic_cycles           AS portrait_cycles,
            g.preperiodic_components    AS portrait_components
        FROM functions_dim_1_nf f
        LEFT JOIN graphs_dim_1_nf g ON g.graph_id::varchar = f.critical_portrait_graph_id
        WHERE f.degree = %(degree)s AND (%(is_polynomial)s::boolean IS NULL OR f.is_polynomial = %(is_polynomial)s) AND f.is_pcf
        ORDER BY f.function_id
    """, {'degree': degree, 'is_polynomial': is_polynomial})
    rows = [dict(row) for row in cur.fetchall()]
    for row in rows:
        row['base_field_degree'] = field_degree_from_label(row['base_field_label'])
    cur.execute("""
        SELECT count(*) FROM functions_dim_1_nf f
        WHERE f.degree = %(degree)s AND (%(is_polynomial)s::boolean IS NULL OR f.is_polynomial = %(is_polynomial)s) AND is_pcf IS NULL
    """, {'degree': degree, 'is_polynomial': is_polynomial})
    return rows, cur.fetchone()[0]


def get_small_height_functions_dim_1(conn, degree, is_polynomial):
    """
    Dimension-1 functions of the given degree and type with a smallest height
    ratio stored, smallest ratio first. Like PCF, a property of the function
    over its own field: one row per function. smallest_height_point is in the
    coordinates of the model named by smallest_height_model, so that is the
    model to display. Also returns how many functions of this degree/type have
    no ratio stored, so the caller can report them.
    """
    cur = conn.cursor(cursor_factory=psycopg2.extras.DictCursor)
    cur.execute("""
        SELECT
            f.function_id,
            f.base_field_label,
            f.sigma_one,
            f.sigma_two,
            f.ordinal,
            f.citations,
            f.smallest_height_ratio,
            f.smallest_height_point,
            f.smallest_height_model,
            (f.original_model).coeffs   AS original_coeffs,
            (f.reduced_model).coeffs    AS reduced_coeffs,
            (f.monic_centered).coeffs   AS monic_coeffs
        FROM functions_dim_1_nf f
        WHERE f.degree = %(degree)s AND (%(is_polynomial)s::boolean IS NULL OR f.is_polynomial = %(is_polynomial)s)
          AND f.smallest_height_ratio IS NOT NULL
        ORDER BY f.smallest_height_ratio, f.function_id
    """, {'degree': degree, 'is_polynomial': is_polynomial})
    rows = [dict(row) for row in cur.fetchall()]
    for row in rows:
        row['base_field_degree'] = field_degree_from_label(row['base_field_label'])
    cur.execute("""
        SELECT count(*) FROM functions_dim_1_nf f
        WHERE f.degree = %(degree)s AND (%(is_polynomial)s::boolean IS NULL OR f.is_polynomial = %(is_polynomial)s) AND smallest_height_ratio IS NULL
    """, {'degree': degree, 'is_polynomial': is_polynomial})
    return rows, cur.fetchone()[0]


AUTOMORPHISM_COLUMNS = """
            f.function_id,
            f.degree,
            f.is_polynomial,
            f.base_field_label,
            f.sigma_one,
            f.sigma_two,
            f.ordinal,
            f.citations,
            f.display_model,
            (f.original_model).coeffs   AS original_coeffs,
            (f.reduced_model).coeffs    AS reduced_coeffs,
            (f.monic_centered).coeffs   AS monic_coeffs,
            f.automorphism_group_cardinality,
            f.automorphism_group_iso_type,
            (f.original_model).height   AS height"""


def get_automorphism_functions_dim_1(conn, degree, is_polynomial):
    """
    Dimension-1 functions of the given degree and type with a nontrivial
    automorphism group whose type is known (automorphism_group_iso_type, GAP's
    StructureDescription; '1' is the trivial group). A property of the function
    over its own field, so one row per function. Also returns how many functions
    of this degree/type have no type stored, so the caller can report them.
    """
    cur = conn.cursor(cursor_factory=psycopg2.extras.DictCursor)
    cur.execute(f"""
        SELECT {AUTOMORPHISM_COLUMNS}
        FROM functions_dim_1_nf f
        WHERE f.degree = %(degree)s AND (%(is_polynomial)s::boolean IS NULL OR f.is_polynomial = %(is_polynomial)s)
          AND f.automorphism_group_iso_type IS NOT NULL AND f.automorphism_group_iso_type <> '1'
        ORDER BY f.function_id
    """, {'degree': degree, 'is_polynomial': is_polynomial})
    rows = [dict(row) for row in cur.fetchall()]
    for row in rows:
        row['base_field_degree'] = field_degree_from_label(row['base_field_label'])
    cur.execute("""
        SELECT count(*) FROM functions_dim_1_nf f
        WHERE f.degree = %(degree)s AND (%(is_polynomial)s::boolean IS NULL OR f.is_polynomial = %(is_polynomial)s)
          AND automorphism_group_iso_type IS NULL
    """, {'degree': degree, 'is_polynomial': is_polynomial})
    return rows, cur.fetchone()[0]


def get_automorphism_source_rows(conn):
    """Every dimension-1 function with a nontrivial automorphism group of known
    type, any degree or type - the source rows for the Extreme Examples page's
    smallest-degree-per-group table. Ordered by function_id for deterministic ties."""
    cur = conn.cursor(cursor_factory=psycopg2.extras.DictCursor)
    cur.execute(f"""
        SELECT {AUTOMORPHISM_COLUMNS}
        FROM functions_dim_1_nf f
        WHERE f.automorphism_group_iso_type IS NOT NULL AND f.automorphism_group_iso_type <> '1'
        ORDER BY f.function_id
    """)
    rows = [dict(row) for row in cur.fetchall()]
    for row in rows:
        row['base_field_degree'] = field_degree_from_label(row['base_field_label'])
    return rows


def get_extreme_source_rows(conn, degree, is_polynomial):
    """
    (function, field) pairs of the given degree and type whose field is QQ
    or quadratic, with their graph data - the source rows for the Extreme
    Examples page's per-degree "many points" / "longest cycle" / "longest
    tail" tables. Pairs, not functions, for the same reason as
    get_functions_dim_1. Ordered by function_id (then field) so tie-breaking
    (in render.find_*_row) is deterministic.
    """
    cur = conn.cursor(cursor_factory=psycopg2.extras.DictCursor)
    cur.execute("""
        SELECT
            f.function_id,
            r.base_field_label,
            f.sigma_one,
            f.sigma_two,
            f.ordinal,
            f.citations,
            f.display_model,
            (f.original_model).coeffs AS original_coeffs,
            (f.reduced_model).coeffs  AS reduced_coeffs,
            (f.monic_centered).coeffs AS monic_coeffs,
            r.graph_id,
            g.cardinality,
            g.periodic_cycles,
            g.max_tail
        FROM functions_dim_1_nf f
        JOIN rational_preperiodic_dim_1_nf r ON r.function_id = f.function_id
        LEFT JOIN graphs_dim_1_nf g ON g.graph_id = r.graph_id
        WHERE f.degree = %(degree)s
          AND (%(is_polynomial)s::boolean IS NULL OR f.is_polynomial = %(is_polynomial)s)
        ORDER BY f.function_id, r.base_field_label
    """, {'degree': degree, 'is_polynomial': is_polynomial})
    rows = [dict(row) for row in cur.fetchall()]
    for row in rows:
        row['base_field_degree'] = field_degree_from_label(row['base_field_label'])
    return [row for row in rows if row['base_field_degree'] in (1, 2)]


def get_site_graphs(conn):
    """{graph_id: edges} for every graph the site can show, for the graph images:
    graphs of rational preperiodic points (any graph_id in rational_preperiodic_dim_1_NF)
    and critical portraits of PCF maps (critical_portrait_graph_id, a varchar). A graph
    can be both (type 3) and then has one image."""
    cur = conn.cursor(cursor_factory=psycopg2.extras.DictCursor)
    cur.execute("""
        SELECT graph_id, edges FROM graphs_dim_1_nf
        WHERE graph_id IN (SELECT DISTINCT graph_id FROM rational_preperiodic_dim_1_nf)
           OR graph_id::varchar IN (SELECT critical_portrait_graph_id FROM functions_dim_1_nf
                                    WHERE is_pcf AND critical_portrait_graph_id IS NOT NULL)
        ORDER BY graph_id
    """)
    return {row['graph_id']: row['edges'] for row in cur.fetchall()}


def get_map_counts(conn):
    """{(degree, is_polynomial, field degree): number of distinct dimension-1 maps (one
    per conjugacy class, i.e. per functions_dim_1_NF row)} for the Summary of Included
    Data page."""
    cur = conn.cursor(cursor_factory=psycopg2.extras.DictCursor)
    cur.execute("""SELECT degree, is_polynomial, base_field_label, count(*) AS n
                   FROM functions_dim_1_nf GROUP BY 1, 2, 3""")
    counts = {}
    for row in cur.fetchall():
        key = (row['degree'], row['is_polynomial'], field_degree_from_label(row['base_field_label']))
        counts[key] = counts.get(key, 0) + row['n']
    return counts


def get_graph_sets(conn):
    """{(degree, is_polynomial, field degree): set of graph_ids} for the distinct rational
    preperiodic graph table on the Extreme Examples page. Like the preperiodic
    data pages, one entry per (function, field) pair - a rational_preperiodic_dim_1_NF row,
    by *that row's* field - and graph_id is an isomorphism class, so a set's size is the
    number of distinct graph structures, as in the data pages' headings. Rows with no
    graph (timed out) are left out. Maps with is_polynomial unknown are keyed None (the
    "All maps" pages include them)."""
    cur = conn.cursor(cursor_factory=psycopg2.extras.DictCursor)
    cur.execute("""SELECT DISTINCT f.degree, f.is_polynomial, r.base_field_label, r.graph_id
                   FROM rational_preperiodic_dim_1_nf r
                   JOIN functions_dim_1_nf f ON f.function_id = r.function_id
                   WHERE r.graph_id IS NOT NULL""")
    graphs = {}
    for row in cur.fetchall():
        key = (row['degree'], row['is_polynomial'], field_degree_from_label(row['base_field_label']))
        graphs.setdefault(key, set()).add(row['graph_id'])
    return graphs


def get_group_counts(conn):
    """{(degree, is_polynomial, field degree): number of distinct nontrivial automorphism
    groups among the dimension-1 maps of that degree, type and field}, for the
    automorphism status chart. Maps with is_polynomial unknown are left out."""
    cur = conn.cursor(cursor_factory=psycopg2.extras.DictCursor)
    cur.execute("""SELECT DISTINCT degree, is_polynomial, base_field_label, automorphism_group_iso_type
                   FROM functions_dim_1_nf
                   WHERE is_polynomial IS NOT NULL AND automorphism_group_iso_type IS NOT NULL
                     AND automorphism_group_iso_type <> '1'""")
    groups = {}
    for row in cur.fetchall():
        key = (row['degree'], row['is_polynomial'], field_degree_from_label(row['base_field_label']))
        groups.setdefault(key, set()).add(row['automorphism_group_iso_type'])
    return {key: len(g) for key, g in groups.items()}


def get_max_field_degree(conn):
    """the largest degree of a field any map or preperiodic row is over (1 if none)"""
    cur = conn.cursor()
    cur.execute("""SELECT base_field_label FROM functions_dim_1_nf
                   UNION SELECT base_field_label FROM rational_preperiodic_dim_1_nf""")
    return max([field_degree_from_label(label) for (label,) in cur.fetchall() if label] + [1])


def get_releases(conn):
    """The rows of data_releases, newest version first (compared as numbers: 1.10.0 is
    after 1.9.0)."""
    cur = conn.cursor(cursor_factory=psycopg2.extras.DictCursor)
    cur.execute("SELECT version, release_date, notes, summary FROM data_releases")
    rows = [dict(row) for row in cur.fetchall()]
    return sorted(rows, key=lambda r: tuple(int(v) for v in r['version'].split('.')), reverse=True)


def get_citations_by_id(conn):
    """{citations.id: {label, authors, journal, year, citation, mathscinet}} for every
    row in the citations table - small (~20 rows), loaded once per generation run
    and used to resolve functions_dim_1_NF.citations (an int[] of these ids)."""
    cur = conn.cursor(cursor_factory=psycopg2.extras.DictCursor)
    cur.execute("SELECT id, label, authors, journal, year, citation, mathscinet FROM citations")
    return {row['id']: dict(row) for row in cur.fetchall()}


def get_summary_counts(conn):
    """(degree, is_polynomial, base_field_degree) -> count, for the included-data summary page."""
    cur = conn.cursor(cursor_factory=psycopg2.extras.DictCursor)
    cur.execute("""
        SELECT degree, is_polynomial, base_field_degree, count(*) AS n
        FROM functions_dim_1_nf
        GROUP BY 1, 2, 3
        ORDER BY 1, 2, 3
    """)
    return [dict(row) for row in cur.fetchall()]
