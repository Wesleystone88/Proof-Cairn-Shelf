"""Cases for erratum 1 of pcs-index/1 (INDEX-ERRATA.md).

Shared by tests/test_stage4.py (the Python builder) and tests/compare_builders.py
(both builders). Each case is a whole small export: a meta line and one line.
"""

META = b'{"meta":{"format":{"version":"3.1.0"}}}'
BOM = b"\xef\xbb\xbf"
NONE = b"4294967295"


def _one(*lines):
    return b"\n".join((META,) + lines) + b"\n"


def _thm(name=b"1", type_=b"0", value=b"0"):
    return (b'{"thm":{"all":[],"levelParams":[],"name":' + name + b',"type":' + type_ +
            b',"value":' + value + b"}}")


def _expr(body):
    return b'{"ie":0,' + body + b"}"


def _inductive(name=b"1", type_=b"0", ctor=b"1", rhs=b"0", nfields=b"0"):
    ty = (b'{"all":[],"ctors":[],"isRec":false,"isReflexive":false,"isUnsafe":false,'
          b'"levelParams":[],"name":' + name + b',"numIndices":0,"numNested":0,"numParams":0,'
          b'"type":' + type_ + b"}")
    rec = (b'{"all":[],"isUnsafe":false,"k":false,"levelParams":[],"name":1,"numIndices":0,'
           b'"numMinors":0,"numMotives":1,"numParams":0,"rules":[{"ctor":' + ctor +
           b',"nfields":' + nfields + b',"rhs":' + rhs + b'}],"type":0}')
    return b'{"inductive":{"ctors":[],"recs":[' + rec + b'],"types":[' + ty + b"]}}"


# (label, export, rule): the six probes the erratum settles.
SIX = [
    ("repeated key, expression", _one(b'{"bvar":0,"bvar":1,"ie":0}'), "R3"),
    ("repeated key, declaration", _one(_thm(name=b'1,"name":2')), "R3"),
    ("mdata data holds 1.5", _one(_expr(b'"mdata":{"data":{"a":1.5},"expr":0}')), "R3"),
    ("byte order mark", BOM + META + b"\n", "R1"),
    ("lone surrogate in a string", _one(_expr(b'"strVal":"\\ud800"')), "R3"),
    ("name reference equal to NONE", _one(_thm(name=NONE)), "R5"),
]

# Other places the same five rules apply.
MORE = [
    ("repeated key, line 0", b'{"meta":{"format":{"version":"3.1.0"},"a":1,"a":2}}\n', "R3"),
    ("non-integer, line 0", b'{"meta":{"format":{"version":"3.1.0"},"a":1.5}}\n', "R3"),
    ("lone surrogate, line 0", b'{"meta":{"format":{"version":"3.1.0"},"a":"\\udc00"}}\n', "R3"),
    ("exponent in a declaration line", _one(_thm().replace(b'"all":[]', b'"all":[1e3]')), "R3"),
    ("lone surrogate, declaration value", _one(_thm().replace(b'"all":[]', b'"all":["\\ud800"]')), "R3"),
    ("lone surrogate, declaration key",
     _one(_thm().replace(b'"all":[]', b'"all":[{"\\ud800":1}]')), "R3"),
    ("lone surrogate, name part", _one(b'{"in":1,"str":{"pre":0,"str":"\\udfff"}}'), "R3"),
    ("byte order mark on a later line", _one(BOM + b'{"bvar":0,"ie":0}'), "R3"),
    ("byte order mark on a declaration line", _one(BOM + _thm()), "R3"),
    ("NONE: sort", _one(_expr(b'"sort":' + NONE)), "R5"),
    ("NONE: const name", _one(_expr(b'"const":{"name":' + NONE + b',"us":[]}')), "R5"),
    ("NONE: const us", _one(_expr(b'"const":{"name":1,"us":[' + NONE + b"]}")), "R5"),
    ("NONE: app fn", _one(b'{"app":{"arg":0,"fn":' + NONE + b'},"ie":0}'), "R5"),
    ("NONE: app arg", _one(b'{"app":{"arg":' + NONE + b',"fn":0},"ie":0}'), "R5"),
    ("NONE: lam type", _one(_expr(b'"lam":{"binderInfo":"default","body":0,"name":0,"type":' + NONE + b"}")), "R5"),
    ("NONE: forallE body", _one(b'{"forallE":{"binderInfo":"default","body":' + NONE + b',"name":0,"type":0},"ie":0}'), "R5"),
    ("NONE: forallE name", _one(b'{"forallE":{"binderInfo":"default","body":0,"name":' + NONE + b',"type":0},"ie":0}'), "R5"),
    ("NONE: letE body", _one(_expr(b'"letE":{"body":' + NONE + b',"name":0,"nondep":true,"type":0,"value":0}')), "R5"),
    ("NONE: letE value", _one(_expr(b'"letE":{"body":0,"name":0,"nondep":true,"type":0,"value":' + NONE + b"}")), "R5"),
    ("NONE: proj typeName", _one(_expr(b'"proj":{"idx":0,"struct":0,"typeName":' + NONE + b"}")), "R5"),
    ("NONE: proj struct", _one(_expr(b'"proj":{"idx":0,"struct":' + NONE + b',"typeName":0}')), "R5"),
    ("NONE: mdata expr", _one(_expr(b'"mdata":{"data":{},"expr":' + NONE + b"}")), "R5"),
    ("NONE: name prefix", _one(b'{"in":1,"str":{"pre":' + NONE + b',"str":"a"}}'), "R5"),
    ("NONE: numeric name prefix", _one(b'{"in":1,"num":{"i":0,"pre":' + NONE + b"}}"), "R5"),
    ("NONE: level succ", _one(b'{"il":1,"succ":' + NONE + b"}"), "R5"),
    ("NONE: level max", _one(b'{"il":1,"max":[0,' + NONE + b"]}"), "R5"),
    ("NONE: level imax", _one(b'{"il":1,"imax":[' + NONE + b",0]}"), "R5"),
    ("NONE: level param", _one(b'{"il":1,"param":' + NONE + b"}"), "R5"),
    ("NONE: thm type", _one(_thm(type_=NONE)), "R5"),
    ("NONE: thm value", _one(_thm(value=NONE)), "R5"),
    ("NONE: inductive type name", _one(_inductive(name=NONE)), "R5"),
    ("NONE: inductive type", _one(_inductive(type_=NONE)), "R5"),
    ("NONE: rule ctor", _one(_inductive(ctor=NONE)), "R5"),
    ("NONE: rule rhs", _one(_inductive(rhs=NONE)), "R5"),
]

# Near misses that must still build.
STILL_BUILDS = [
    ("bvar index equal to NONE", _one(_expr(b'"bvar":' + NONE))),
    ("proj idx equal to NONE", _one(_expr(b'"proj":{"idx":' + NONE + b',"struct":0,"typeName":0}'))),
    ("rule nfields equal to NONE", _one(_inductive(nfields=NONE))),
    ("reference one below NONE", _one(_expr(b'"sort":4294967294'))),
    ("U+FEFF inside a string", _one(_expr(b'"strVal":"' + BOM + b'"'))),
    ("a surrogate pair written as escapes", _one(_expr(b'"strVal":"\\ud835\\udd4f"'))),
    ("axiom (its value is NONE)", _one(b'{"axiom":{"isUnsafe":false,"levelParams":[],"name":1,"type":0}}')),
]
