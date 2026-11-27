# Proof-Cairn-Shelf stage 3b: second tool for id_order and defined_before_use,
# written in awk. Shares no code with tools/order_check.py, and uses a different
# method: it keeps no table of defined ids, only the largest id of each kind so
# far.
#
#   python -I tools/order_test.py ...   (feeds the checked pages to this script)
#   LC_ALL=C awk -f tools/alt/ordercheck.awk export.ndjson
#
# It prints two lines, the canonical answers order_check.py gives for
# id_order and for defined_before_use, byte for byte.
#
# Method. If every id of a kind is exactly one more than the one before it,
# starting right after the ids the format defines itself (expressions from 0;
# names and levels from 1, since name 0 and level 0 are predefined), then the
# ids defined so far are exactly 0..largest, so a reference is defined before
# use if and only if it is <= the largest id so far. If that ever fails, this
# method cannot decide, and the forward counts and examples print as "unknown"
# (the counts of references checked are still exact).

BEGIN {
    n = split("pre name levelParams all ctors induct ctor typeName param", a, " ")
    for (j = 1; j <= n; j++) REF[a[j]] = "in"
    n = split("succ max imax sort us", a, " ")
    for (j = 1; j <= n; j++) REF[a[j]] = "il"
    n = split("type value body fn arg struct expr rhs", a, " ")
    for (j = 1; j <= n; j++) REF[a[j]] = "ie"
    n = split("bvar idx cidx nfields regular i numParams numIndices numFields numNested numMotives numMinors", a, " ")
    for (j = 1; j <= n; j++) NOTID[a[j]] = 1
    K[1] = "ie"; K[2] = "il"; K[3] = "in"
    for (j = 1; j <= 3; j++) {
        k = K[j]
        cnt[k] = 0; ooo[k] = 0; dense[k] = 1; checked[k] = 0; fwd[k] = 0
        omax[k] = -1            # largest id defined on a line so far
    }
    top["ie"] = -1; top["in"] = 0; top["il"] = 0   # largest DEFINED id (0 predefined for in, il)
    seq = 1                     # every definition so far was exactly top + 1
    nox = 0; nfx = 0            # examples kept
    oex = ""; fex = ""
}

{
    s = $0
    dk = ""
    nr = 0
    # Fast paths for the commonest exact line shapes: the numbers are read by
    # splitting on non-digits, in the order they appear (same order as below).
    c = substr(s, 3, 3)
    if (c == "app" && s ~ /^[{]"app":[{]"arg":[0-9]+,"fn":[0-9]+[}],"ie":[0-9]+[}]$/) {
        split(s, f, /[^0-9]+/)
        nr = 2; rkey[1] = "arg"; rkind[1] = "ie"; rid[1] = f[2] + 0
        rkey[2] = "fn"; rkind[2] = "ie"; rid[2] = f[3] + 0
        dk = "ie"; di = f[4] + 0; s = ""
    } else if (c == "bva" && s ~ /^[{]"bvar":[0-9]+,"ie":[0-9]+[}]$/) {
        split(s, f, /[^0-9]+/)
        dk = "ie"; di = f[3] + 0; s = ""
    } else if (c == "con" && s ~ /^[{]"const":[{]"name":[0-9]+,"us":\[[0-9,]*\][}],"ie":[0-9]+[}]$/) {
        m = split(s, f, /[^0-9]+/)
        nr = 1; rkey[1] = "name"; rkind[1] = "in"; rid[1] = f[2] + 0
        for (j = 3; j <= m - 2; j++) { nr++; rkey[nr] = "us"; rkind[nr] = "il"; rid[nr] = f[j] + 0 }
        dk = "ie"; di = f[m - 1] + 0; s = ""
    } else if (c == "for" && s ~ /^[{]"forallE":[{]"binderInfo":"[A-Za-z]+","body":[0-9]+,"name":[0-9]+,"type":[0-9]+[}],"ie":[0-9]+[}]$/) {
        split(s, f, /[^0-9]+/)
        nr = 3; rkey[1] = "body"; rkind[1] = "ie"; rid[1] = f[2] + 0
        rkey[2] = "name"; rkind[2] = "in"; rid[2] = f[3] + 0
        rkey[3] = "type"; rkind[3] = "ie"; rid[3] = f[4] + 0
        dk = "ie"; di = f[5] + 0; s = ""
    } else if (c == "ie\"" && s ~ /^[{]"ie":[0-9]+,"lam":[{]"binderInfo":"[A-Za-z]+","body":[0-9]+,"name":[0-9]+,"type":[0-9]+[}][}]$/) {
        split(s, f, /[^0-9]+/)
        nr = 3; rkey[1] = "body"; rkind[1] = "ie"; rid[1] = f[3] + 0
        rkey[2] = "name"; rkind[2] = "in"; rid[2] = f[4] + 0
        rkey[3] = "type"; rkind[3] = "ie"; rid[3] = f[5] + 0
        dk = "ie"; di = f[2] + 0; s = ""
    } else if (c == "in\"" && match(s, /^[{]"in":[0-9]+,"str":[{]"pre":[0-9]+,"str":"/)) {
        split(substr(s, 1, RLENGTH), f, /[^0-9]+/)
        nr = 1; rkey[1] = "pre"; rkind[1] = "in"; rid[1] = f[3] + 0
        dk = "in"; di = f[2] + 0; s = ""
    } else if (s ~ /^[{]"ie":[0-9]+,"mdata":[{]"data":/ && match(s, /,"expr":[0-9]+[}][}]$/)) {
        # mdata: the "data" object is free-form, so read only the id and "expr"
        nr = 1; rkey[1] = "expr"; rkind[1] = "ie"; rid[1] = substr(s, RSTART + 8, RLENGTH - 10) + 0
        match(s, /^[{]"ie":[0-9]+,/)
        dk = "ie"; di = substr(s, 7, RLENGTH - 7) + 0
        s = ""
    }
    while (match(s, /"[A-Za-z]+":([0-9]+|\[[0-9,]*\])/)) {
        tok = substr(s, RSTART, RLENGTH)
        s = substr(s, RSTART + RLENGTH)
        p = index(tok, "\":")
        key = substr(tok, 2, p - 2)
        val = substr(tok, p + 2)
        if (val == "[]") continue          # an empty list holds no ids
        if (key == "ie" || key == "in" || key == "il") {
            dk = key; di = val + 0
        } else if (key in REF) {
            if (substr(val, 1, 1) == "[") {
                inner = substr(val, 2, length(val) - 2)
                if (inner != "") {
                    m = split(inner, parts, ",")
                    for (j = 1; j <= m; j++) {
                        nr++; rkey[nr] = key; rkind[nr] = REF[key]; rid[nr] = parts[j] + 0
                    }
                }
            } else {
                nr++; rkey[nr] = key; rkind[nr] = REF[key]; rid[nr] = val + 0
            }
        } else if (!(key in NOTID)) {
            unknown[key] = 1
        }
    }
    for (j = 1; j <= nr; j++) {
        k = rkind[j]
        checked[k]++
        if (rid[j] > top[k]) {
            fwd[k]++
            if (nfx < 20) {
                fex = fex (nfx ? "," : "") sprintf("[%.0f,\"%s\",\"%s\",%.0f]", NR, rkey[j], k, rid[j])
                nfx++
            }
        }
    }
    if (dk != "") {
        k = dk
        cnt[k]++
        if (cnt[k] == 1) {
            first[k] = di
        } else {
            if (di != last[k] + 1) dense[k] = 0
            if (di <= omax[k]) {
                ooo[k]++
                if (nox < 20) {
                    oex = oex (nox ? "," : "") sprintf("[\"%s\",%.0f,%.0f,%.0f]", k, NR, di, omax[k])
                    nox++
                }
            }
        }
        last[k] = di
        if (di > omax[k]) omax[k] = di
        if (di == top[k] + 1) top[k] = di
        else seq = 0
    }
}

function num(x) { return sprintf("%.0f", x) }
function kindobj(k) {
    if (cnt[k] == 0)
        return sprintf("\"%s\":{\"count\":0,\"dense\":true,\"first\":null,\"last\":null,\"out_of_order\":0}", k)
    return sprintf("\"%s\":{\"count\":%s,\"dense\":%s,\"first\":%s,\"last\":%s,\"out_of_order\":%s}",
                   k, num(cnt[k]), (dense[k] ? "true" : "false"), num(first[k]), num(last[k]), num(ooo[k]))
}

END {
    printf "{\"examples\":[%s],%s,%s,%s}\n", oex, kindobj("ie"), kindobj("il"), kindobj("in")
    # unknown keys, sorted (byte order)
    nu = 0
    for (u in unknown) { nu++; uk[nu] = u }
    for (i = 2; i <= nu; i++) { v = uk[i]; j = i - 1; while (j >= 1 && uk[j] > v) { uk[j + 1] = uk[j]; j-- } uk[j + 1] = v }
    ul = ""
    for (i = 1; i <= nu; i++) ul = ul (i > 1 ? "," : "") "\"" uk[i] "\""
    if (seq) {
        printf "{\"checked\":{\"ie\":%s,\"il\":%s,\"in\":%s},\"examples\":[%s],\"forward\":{\"ie\":%s,\"il\":%s,\"in\":%s},\"unknown_keys\":[%s]}\n",
            num(checked["ie"]), num(checked["il"]), num(checked["in"]), fex,
            num(fwd["ie"]), num(fwd["il"]), num(fwd["in"]), ul
    } else {
        printf "{\"checked\":{\"ie\":%s,\"il\":%s,\"in\":%s},\"examples\":\"unknown\",\"forward\":\"unknown\",\"unknown_keys\":[%s]}\n",
            num(checked["ie"]), num(checked["il"]), num(checked["in"]), ul
    }
}
