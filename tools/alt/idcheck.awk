# Proof-Cairn-Shelf: independent "no id defined twice" check, written in awk.
# Shares no code with tools/lean_stream.py.
#
#   zstd -dc --long=31 solution.ndjson.zst | awk -f tools/alt/idcheck.awk
#   awk -f tools/alt/idcheck.awk export.ndjson
#
# lean4export writes ids in increasing order. This script checks that every
# expression id ("ie"), name id ("in") and level id ("il") is larger than the
# one before it of the same kind. If all three are strictly increasing, no id
# can be defined twice, and the script prints exactly the canonical answer
# lean_stream.py gives for duplicate_ids:
#   {"duplicate_count":0,"duplicates":[],"monotonic":{"ie":true,"il":true,"in":true}}
# If any kind is not increasing, awk cannot count duplicates by itself; it
# prints "unknown" for the count and the first offenders on stderr.

{
    k = ""
    if (match($0, /^[{]"in":[0-9]+,/)) {
        id = substr($0, 7, RLENGTH - 7); k = "in"
    } else if (match($0, /^[{]"il":[0-9]+,/)) {
        id = substr($0, 7, RLENGTH - 7); k = "il"
    } else if (match($0, /"ie":[0-9]+[,}]/)) {
        id = substr($0, RSTART + 5, RLENGTH - 6); k = "ie"
    }
    if (k != "") {
        id = id + 0
        # the first id of a kind is never "out of order": lean4export numbers
        # expressions from 0 (names and levels from 1)
        if ((k in last) && id <= last[k]) {
            bad[k] = 1
            if (shown < 20) { print "not increasing: " k " " id " after " last[k] > "/dev/stderr"; shown++ }
        } else {
            last[k] = id
        }
    }
}
END {
    if (bad["ie"] || bad["il"] || bad["in"]) {
        printf "{\"duplicate_count\":\"unknown\",\"duplicates\":\"unknown\",\"monotonic\":{\"ie\":%s,\"il\":%s,\"in\":%s}}",
            (bad["ie"] ? "false" : "true"), (bad["il"] ? "false" : "true"), (bad["in"] ? "false" : "true")
    } else {
        printf "{\"duplicate_count\":0,\"duplicates\":[],\"monotonic\":{\"ie\":true,\"il\":true,\"in\":true}}"
    }
}
