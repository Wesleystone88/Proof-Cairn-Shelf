/* Proof-Cairn-Shelf: compiled index builder, format pcs-index/1.
 *
 * First written from INDEX.md only, as a second builder beside the Python
 * reference (not clean-room; see results/stage4-compiled-notes.md). Where
 * INDEX.md leaves a choice open, the choice made here is marked "CHOICE", or is
 * settled by INDEX-ERRATA.md.
 *
 * Usage:   pcs-build --out FOLDER [--expect-sha256 HEX] (EXPORT | -)
 *          "-" reads the export from stdin (for example from tools/shelf_cat.py).
 * Exit:    0 built; 2 the input or the output folder was refused; 3 usage or I/O.
 * Output:  the fingerprint (SHA-256 of MANIFEST.json) on stdout.
 *
 * No C headers are included: the clang that ships with Lean on Windows has the
 * libraries to link against but no libc headers. The few library functions used
 * are declared below with their standard signatures.
 */

typedef __SIZE_TYPE__ size_t;
typedef __UINT8_TYPE__ u8;
typedef __UINT32_TYPE__ u32;
typedef __UINT64_TYPE__ u64;
#define NULL ((void *)0)

typedef struct pcs_file FILE;
FILE *fopen(const char *, const char *);
int fclose(FILE *);
size_t fread(void *, size_t, size_t, FILE *);
size_t fwrite(const void *, size_t, size_t, FILE *);
int ferror(FILE *);
int rename(const char *, const char *);
void *malloc(size_t);
void *realloc(void *, size_t);
void free(void *);
__attribute__((noreturn)) void exit(int);
void *memcpy(void *, const void *, size_t);
void *memset(void *, int, size_t);
int memcmp(const void *, const void *, size_t);
size_t strlen(const char *);
int strcmp(const char *, const char *);

#ifdef _WIN32
int _mkdir(const char *);
int _rmdir(const char *);
int _write(int, const void *, unsigned int);
int _read(int, void *, unsigned int);
int _setmode(int, int);
long long _time64(long long *);
static int make_dir(const char *p) { return _mkdir(p); }
static int remove_dir(const char *p) { return _rmdir(p); }
static long long write_fd(int fd, const void *b, size_t n) { return _write(fd, b, (unsigned int)n); }
static long long read_fd(int fd, void *b, size_t n) { return _read(fd, b, (unsigned int)n); }
static void stdin_binary(void) { _setmode(0, 0x8000); }
static long long now_s(void) { return _time64(NULL); }
#else
int mkdir(const char *, unsigned int);
int rmdir(const char *);
long write(int, const void *, size_t);
long read(int, void *, size_t);
long time(long *);
static int make_dir(const char *p) { return mkdir(p, 0777); }
static int remove_dir(const char *p) { return rmdir(p); }
static long long write_fd(int fd, const void *b, size_t n) { return write(fd, b, n); }
static long long read_fd(int fd, void *b, size_t n) { return read(fd, b, n); }
static void stdin_binary(void) {}
static long long now_s(void) { return time(NULL); }
#endif

#define VERSION "pcs_build.c 2 (erratum 1)"
#define NONE 0xFFFFFFFFu

/* ---------------------------------------------------------------- messages */

static void say(int fd, const char *s) { write_fd(fd, s, strlen(s)); }

static void say_u64(int fd, u64 v) {
    char b[24];
    int i = 23;
    b[i] = 0;
    do { b[--i] = (char)('0' + v % 10); v /= 10; } while (v);
    say(fd, b + i);
}

static void die(const char *msg) {
    say(2, "pcs-build: ");
    say(2, msg);
    say(2, "\n");
    exit(3);
}

static u64 g_line;

static __attribute__((noreturn)) void refuse(int rule, const char *msg) {
    char r[4] = {'R', (char)('0' + rule), ':', 0};
    say(2, "refused: line ");
    say_u64(2, g_line);
    say(2, ": ");
    say(2, r);
    say(2, " ");
    say(2, msg);
    say(2, "\n");
    exit(2);
}

static void *xrealloc(void *p, size_t n) {
    void *q = realloc(p, n ? n : 1);
    if (!q) die("out of memory");
    return q;
}

/* ----------------------------------------------------------------- SHA-256 */

typedef struct { u32 h[8]; u64 len; u8 buf[64]; u32 n; } Sha;

static const u32 K[64] = {
    0x428a2f98, 0x71374491, 0xb5c0fbcf, 0xe9b5dba5, 0x3956c25b, 0x59f111f1, 0x923f82a4, 0xab1c5ed5,
    0xd807aa98, 0x12835b01, 0x243185be, 0x550c7dc3, 0x72be5d74, 0x80deb1fe, 0x9bdc06a7, 0xc19bf174,
    0xe49b69c1, 0xefbe4786, 0x0fc19dc6, 0x240ca1cc, 0x2de92c6f, 0x4a7484aa, 0x5cb0a9dc, 0x76f988da,
    0x983e5152, 0xa831c66d, 0xb00327c8, 0xbf597fc7, 0xc6e00bf3, 0xd5a79147, 0x06ca6351, 0x14292967,
    0x27b70a85, 0x2e1b2138, 0x4d2c6dfc, 0x53380d13, 0x650a7354, 0x766a0abb, 0x81c2c92e, 0x92722c85,
    0xa2bfe8a1, 0xa81a664b, 0xc24b8b70, 0xc76c51a3, 0xd192e819, 0xd6990624, 0xf40e3585, 0x106aa070,
    0x19a4c116, 0x1e376c08, 0x2748774c, 0x34b0bcb5, 0x391c0cb3, 0x4ed8aa4a, 0x5b9cca4f, 0x682e6ff3,
    0x748f82ee, 0x78a5636f, 0x84c87814, 0x8cc70208, 0x90befffa, 0xa4506ceb, 0xbef9a3f7, 0xc67178f2};

#define ROR(x, n) (((x) >> (n)) | ((x) << (32 - (n))))

static void sha_block(u32 *h, const u8 *p) {
    u32 w[64];
    for (int i = 0; i < 16; i++)
        w[i] = (u32)p[4 * i] << 24 | (u32)p[4 * i + 1] << 16 | (u32)p[4 * i + 2] << 8 | p[4 * i + 3];
    for (int i = 16; i < 64; i++) {
        u32 s0 = ROR(w[i - 15], 7) ^ ROR(w[i - 15], 18) ^ (w[i - 15] >> 3);
        u32 s1 = ROR(w[i - 2], 17) ^ ROR(w[i - 2], 19) ^ (w[i - 2] >> 10);
        w[i] = w[i - 16] + s0 + w[i - 7] + s1;
    }
    u32 a = h[0], b = h[1], c = h[2], d = h[3], e = h[4], f = h[5], g = h[6], x = h[7];
    for (int i = 0; i < 64; i++) {
        u32 t1 = x + (ROR(e, 6) ^ ROR(e, 11) ^ ROR(e, 25)) + ((e & f) ^ (~e & g)) + K[i] + w[i];
        u32 t2 = (ROR(a, 2) ^ ROR(a, 13) ^ ROR(a, 22)) + ((a & b) ^ (a & c) ^ (b & c));
        x = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2;
    }
    h[0] += a; h[1] += b; h[2] += c; h[3] += d; h[4] += e; h[5] += f; h[6] += g; h[7] += x;
}

static void sha_init(Sha *s) {
    static const u32 iv[8] = {0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a,
                              0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19};
    memcpy(s->h, iv, sizeof iv);
    s->len = 0;
    s->n = 0;
}

static void sha_add(Sha *s, const void *data, size_t n) {
    const u8 *p = data;
    s->len += n;
    if (s->n) {
        size_t take = 64 - s->n;
        if (take > n) take = n;
        memcpy(s->buf + s->n, p, take);
        s->n += (u32)take;
        p += take;
        n -= take;
        if (s->n < 64) return;
        sha_block(s->h, s->buf);
        s->n = 0;
    }
    while (n >= 64) { sha_block(s->h, p); p += 64; n -= 64; }
    if (n) { memcpy(s->buf, p, n); s->n = (u32)n; }
}

static void sha_hex(Sha *s, char out[65]) {
    u64 bits = s->len * 8;
    u8 pad = 0x80, zero = 0, lenb[8];
    sha_add(s, &pad, 1);
    while (s->n != 56) sha_add(s, &zero, 1);
    for (int i = 0; i < 8; i++) lenb[i] = (u8)(bits >> (56 - 8 * i));
    sha_add(s, lenb, 8);
    static const char *hx = "0123456789abcdef";
    for (int i = 0; i < 32; i++) {
        u8 b = (u8)(s->h[i / 4] >> (24 - 8 * (i % 4)));
        out[2 * i] = hx[b >> 4];
        out[2 * i + 1] = hx[b & 15];
    }
    out[64] = 0;
}

/* ------------------------------------------------------------ byte buffers */

typedef struct { u8 *p; size_t n, cap; } Buf;

static void buf_add(Buf *b, const void *d, size_t n) {
    if (b->n + n > b->cap) {
        size_t c = b->cap ? b->cap : 256;
        while (c < b->n + n) c *= 2;
        b->p = xrealloc(b->p, c);
        b->cap = c;
    }
    memcpy(b->p + b->n, d, n);
    b->n += n;
}
static void buf_str(Buf *b, const char *s) { buf_add(b, s, strlen(s)); }
static void buf_ch(Buf *b, char c) { buf_add(b, &c, 1); }
static void buf_u64(Buf *b, u64 v) {
    char t[24];
    int i = 24;
    do { t[--i] = (char)('0' + v % 10); v /= 10; } while (v);
    buf_add(b, t + i, (size_t)(24 - i));
}

/* ------------------------------------------------------------ output files */

enum {
    F_BLOB_DAT, F_BLOB_OFF, F_CONST, F_DECL_DAT, F_DECL_OFF, F_DECL_ROWS, F_EXC_DAT, F_EXC_LINE,
    F_EXC_OFF, F_EXPR, F_HEADER, F_LET, F_LEVEL_LINE, F_LEVEL_ROWS, F_LINEPOS, F_NAME_DAT,
    F_NAME_LINE, F_NAME_OFF, F_NAME_ROWS, F_RULE, F_US, NFILES
};
/* In code point order, which is the order MANIFEST.json lists them. */
static const char *FILE_NAMES[NFILES] = {
    "blob.dat", "blob.off", "const.rows", "decl.dat", "decl.off", "decl.rows", "exc.dat",
    "exc.line", "exc.off", "expr.rows", "header.json", "let.rows", "level.line", "level.rows",
    "linepos.u64", "name.dat", "name.line", "name.off", "name.rows", "rule.rows", "us.u32"};

#define OUT_BUF (1u << 18)
typedef struct { FILE *f; Sha sha; u8 *buf; size_t n; u64 bytes; char hex[65]; } Out;
static Out out[NFILES];

static char *path_in(const char *dir, const char *name) {
    size_t a = strlen(dir), b = strlen(name);
    char *p = xrealloc(NULL, a + b + 2);
    memcpy(p, dir, a);
    p[a] = '/';
    memcpy(p + a + 1, name, b + 1);
    return p;
}

static void out_flush(Out *o) {
    if (o->n) {
        sha_add(&o->sha, o->buf, o->n);
        if (fwrite(o->buf, 1, o->n, o->f) != o->n) die("write failed (disk full?)");
        o->n = 0;
    }
}

static void put(int which, const void *d, size_t n) {
    Out *o = &out[which];
    const u8 *p = d;
    o->bytes += n;
    while (n) {
        size_t take = OUT_BUF - o->n;
        if (take > n) take = n;
        memcpy(o->buf + o->n, p, take);
        o->n += take;
        p += take;
        n -= take;
        if (o->n == OUT_BUF) out_flush(o);
    }
}

static void put_u8(int w, u32 v) { u8 b = (u8)v; put(w, &b, 1); }
static void put_u32(int w, u32 v) {
    u8 b[4] = {(u8)v, (u8)(v >> 8), (u8)(v >> 16), (u8)(v >> 24)};
    put(w, b, 4);
}
static void put_u64(int w, u64 v) {
    put_u32(w, (u32)v);
    put_u32(w, (u32)(v >> 32));
}

static void out_open(const char *dir) {
    for (int i = 0; i < NFILES; i++) {
        char *p = path_in(dir, FILE_NAMES[i]);
        out[i].f = fopen(p, "wb");
        if (!out[i].f) die("cannot create an output file");
        free(p);
        sha_init(&out[i].sha);
        out[i].buf = xrealloc(NULL, OUT_BUF);
    }
}

static void out_close(void) {
    for (int i = 0; i < NFILES; i++) {
        out_flush(&out[i]);
        if (fclose(out[i].f)) die("closing an output file failed (disk full?)");
        sha_hex(&out[i].sha, out[i].hex);
    }
}

/* -------------------------------------------------------------------- JSON */

enum { J_NULL, J_FALSE, J_TRUE, J_INT, J_STR, J_ARR, J_OBJ };

typedef struct {
    int type, first, next, count;
    const u8 *s; size_t n;   /* string: decoded bytes; number: its text */
    const u8 *key; size_t kn;
} Node;

static Node *nodes;
static int nnodes, capnodes;
static u8 *strs;             /* decoded strings of the current line */
static size_t nstrs, capstrs;
static const u8 *jp, *jend;
static int jdepth;

static __attribute__((noreturn)) void bad_json(const char *why) {
    refuse(g_line == 0 ? 1 : 3, why);
}

static int new_node(int type) {
    if (nnodes == capnodes) {
        capnodes = capnodes ? capnodes * 2 : 256;
        nodes = xrealloc(nodes, (size_t)capnodes * sizeof *nodes);
    }
    memset(&nodes[nnodes], 0, sizeof *nodes);
    nodes[nnodes].type = type;
    nodes[nnodes].first = nodes[nnodes].next = -1;
    return nnodes++;
}

static void ws(void) {
    while (jp < jend && (*jp == ' ' || *jp == '\t' || *jp == '\r' || *jp == '\n')) jp++;
}

static int hexval(u8 c) {
    if (c >= '0' && c <= '9') return c - '0';
    if (c >= 'a' && c <= 'f') return c - 'a' + 10;
    if (c >= 'A' && c <= 'F') return c - 'A' + 10;
    return -1;
}

static u32 read_u4(void) {
    if (jend - jp < 4) bad_json("not valid JSON: short \\u escape");
    u32 v = 0;
    for (int i = 0; i < 4; i++) {
        int h = hexval(*jp++);
        if (h < 0) bad_json("not valid JSON: bad \\u escape");
        v = v * 16 + (u32)h;
    }
    return v;
}

static void utf8_put(u32 c) {
    if (c < 0x80) strs[nstrs++] = (u8)c;
    else if (c < 0x800) { strs[nstrs++] = (u8)(0xC0 | c >> 6); strs[nstrs++] = (u8)(0x80 | (c & 63)); }
    else if (c < 0x10000) {
        strs[nstrs++] = (u8)(0xE0 | c >> 12);
        strs[nstrs++] = (u8)(0x80 | ((c >> 6) & 63));
        strs[nstrs++] = (u8)(0x80 | (c & 63));
    } else {
        strs[nstrs++] = (u8)(0xF0 | c >> 18);
        strs[nstrs++] = (u8)(0x80 | ((c >> 12) & 63));
        strs[nstrs++] = (u8)(0x80 | ((c >> 6) & 63));
        strs[nstrs++] = (u8)(0x80 | (c & 63));
    }
}

/* Checks the whole line is well-formed UTF-8 (no overlongs, no surrogates). */
static void check_utf8(const u8 *p, size_t n) {
    size_t i = 0;
    while (i < n) {
        u8 c = p[i];
        if (c < 0x80) { i++; continue; }
        int need;
        u32 v, min;
        if ((c & 0xE0) == 0xC0) { need = 1; v = c & 31; min = 0x80; }
        else if ((c & 0xF0) == 0xE0) { need = 2; v = c & 15; min = 0x800; }
        else if ((c & 0xF8) == 0xF0) { need = 3; v = c & 7; min = 0x10000; }
        else bad_json("not valid UTF-8");
        if (n - i <= (size_t)need) bad_json("not valid UTF-8");
        for (int k = 1; k <= need; k++) {
            if ((p[i + k] & 0xC0) != 0x80) bad_json("not valid UTF-8");
            v = v << 6 | (p[i + k] & 63);
        }
        if (v < min || v > 0x10FFFF || (v >= 0xD800 && v <= 0xDFFF)) bad_json("not valid UTF-8");
        i += (size_t)need + 1;
    }
}

static void parse_string(const u8 **s, size_t *n) {
    if (jp >= jend || *jp != '"') bad_json("not valid JSON: a string was due");
    jp++;
    size_t start = nstrs;
    for (;;) {
        if (jp >= jend) bad_json("not valid JSON: unterminated string");
        u8 c = *jp++;
        if (c == '"') break;
        if (c < 0x20) bad_json("not valid JSON: raw control character in a string");
        if (c != '\\') { strs[nstrs++] = c; continue; }
        if (jp >= jend) bad_json("not valid JSON: unterminated escape");
        c = *jp++;
        switch (c) {
        case '"': case '\\': case '/': strs[nstrs++] = c; break;
        case 'b': strs[nstrs++] = '\b'; break;
        case 'f': strs[nstrs++] = '\f'; break;
        case 'n': strs[nstrs++] = '\n'; break;
        case 'r': strs[nstrs++] = '\r'; break;
        case 't': strs[nstrs++] = '\t'; break;
        case 'u': {
            u32 v = read_u4();
            if (v >= 0xD800 && v <= 0xDBFF) {
                if (jend - jp < 6 || jp[0] != '\\' || jp[1] != 'u') refuse(3, "a lone surrogate");
                jp += 2;
                u32 w = read_u4();
                if (w < 0xDC00 || w > 0xDFFF) refuse(3, "a lone surrogate");
                v = 0x10000 + ((v - 0xD800) << 10) + (w - 0xDC00);
            } else if (v >= 0xDC00 && v <= 0xDFFF) refuse(3, "a lone surrogate"); /* erratum 1 */
            utf8_put(v);
            break;
        }
        default: bad_json("not valid JSON: unknown escape");
        }
    }
    *s = strs + start;
    *n = nstrs - start;
}

static int is_digit(u8 c) { return c >= '0' && c <= '9'; }

static int same(const u8 *a, size_t an, const u8 *b, size_t bn) {
    return an == bn && !memcmp(a, b, an);
}

static int parse_value(void);
static void check_duplicate_keys(int v);

static int parse_container(int is_obj) {
    int self = new_node(is_obj ? J_OBJ : J_ARR), last = -1;
    u8 close = is_obj ? '}' : ']';
    if (++jdepth > 2000) bad_json("JSON nested too deeply"); /* CHOICE */
    jp++;
    ws();
    if (jp < jend && *jp == close) { jp++; jdepth--; return self; }
    for (;;) {
        const u8 *key = NULL;
        size_t kn = 0;
        ws();
        if (is_obj) {
            parse_string(&key, &kn);
            ws();
            if (jp >= jend || *jp != ':') bad_json("not valid JSON: ':' was due");
            jp++;
        }
        int v = parse_value();
        nodes[v].key = key;
        nodes[v].kn = kn;
        if (last < 0) nodes[self].first = v;
        else nodes[last].next = v;
        last = v;
        nodes[self].count++;
        ws();
        if (jp >= jend) bad_json("not valid JSON: unterminated object or list");
        if (*jp == ',') { jp++; continue; }
        if (*jp == close) { jp++; break; }
        bad_json("not valid JSON: ',' was due");
    }
    if (is_obj) check_duplicate_keys(self);
    jdepth--;
    return self;
}

static int parse_value(void) {
    ws();
    if (jp >= jend) bad_json("not valid JSON: a value was due");
    u8 c = *jp;
    if (c == '{') return parse_container(1);
    if (c == '[') return parse_container(0);
    if (c == '"') {
        int v = new_node(J_STR);
        const u8 *s;
        size_t n;
        parse_string(&s, &n);
        nodes[v].s = s;
        nodes[v].n = n;
        return v;
    }
    if (jend - jp >= 4 && !memcmp(jp, "true", 4)) { jp += 4; return new_node(J_TRUE); }
    if (jend - jp >= 5 && !memcmp(jp, "false", 5)) { jp += 5; return new_node(J_FALSE); }
    if (jend - jp >= 4 && !memcmp(jp, "null", 4)) { jp += 4; return new_node(J_NULL); }
    const u8 *start = jp;
    int integral = 1;
    if (*jp == '-') jp++;
    if (jp >= jend || !is_digit(*jp)) bad_json("not valid JSON");
    if (*jp == '0') jp++;
    else while (jp < jend && is_digit(*jp)) jp++;
    if (jp < jend && *jp == '.') {
        integral = 0;
        jp++;
        if (jp >= jend || !is_digit(*jp)) bad_json("not valid JSON: bad fraction");
        while (jp < jend && is_digit(*jp)) jp++;
    }
    if (jp < jend && (*jp == 'e' || *jp == 'E')) {
        integral = 0;
        jp++;
        if (jp < jend && (*jp == '+' || *jp == '-')) jp++;
        if (jp >= jend || !is_digit(*jp)) bad_json("not valid JSON: bad exponent");
        while (jp < jend && is_digit(*jp)) jp++;
    }
    if (!integral) refuse(3, "a non-integer number"); /* erratum 1 */
    int v = new_node(J_INT);
    nodes[v].s = start;
    nodes[v].n = (size_t)(jp - start);
    return v;
}

static int key_less(int a, int b) {
    size_t an = nodes[a].kn, bn = nodes[b].kn;
    int c = memcmp(nodes[a].key, nodes[b].key, an < bn ? an : bn);
    return c < 0 || (c == 0 && an < bn);
}

/* Children of node v, sorted by key (UTF-8 byte order is code point order). */
static int *sorted_children(int v) {
    int n = nodes[v].count, i = 0;
    int *a = xrealloc(NULL, (size_t)n * sizeof *a), *t = xrealloc(NULL, (size_t)n * sizeof *t);
    for (int c = nodes[v].first; c >= 0; c = nodes[c].next) a[i++] = c;
    for (int w = 1; w < n; w *= 2) {
        for (int lo = 0; lo < n; lo += 2 * w) {
            int mid = lo + w < n ? lo + w : n, hi = lo + 2 * w < n ? lo + 2 * w : n;
            int x = lo, y = mid, k = lo;
            while (x < mid && y < hi) t[k++] = key_less(a[y], a[x]) ? a[y++] : a[x++];
            while (x < mid) t[k++] = a[x++];
            while (y < hi) t[k++] = a[y++];
        }
        memcpy(a, t, (size_t)n * sizeof *a);
    }
    free(t);
    return a;
}

/* Erratum 1: an object with a repeated key is refused, on any line. */
static void check_duplicate_keys(int v) {
    if (nodes[v].count < 2) return;
    int *a = sorted_children(v);
    for (int i = 1; i < nodes[v].count; i++)
        if (same(nodes[a[i]].key, nodes[a[i]].kn, nodes[a[i - 1]].key, nodes[a[i - 1]].kn))
            refuse(3, "an object repeats a key");
    free(a);
}

static int parse_line(const u8 *line, size_t n) {
    check_utf8(line, n);
    if (n + 4 > capstrs) {
        capstrs = (n + 4) * 2;
        strs = xrealloc(strs, capstrs);
    }
    nstrs = 0;
    nnodes = 0;
    jdepth = 0;
    jp = line;
    jend = line + n;
    if (n >= 3 && !memcmp(line, "\xef\xbb\xbf", 3)) bad_json("a byte order mark"); /* erratum 1 */
    int root = parse_value();
    ws();
    if (jp != jend) bad_json("not valid JSON: text after the object");
    return root;
}

/* ---------------------------------------------------------- canonical JSON */

static void canon_string(Buf *b, const u8 *s, size_t n) {
    static const char *hx = "0123456789abcdef";
    buf_ch(b, '"');
    for (size_t i = 0; i < n; i++) {
        u8 c = s[i];
        if (c == '"') buf_str(b, "\\\"");
        else if (c == '\\') buf_str(b, "\\\\");
        else if (c == '\b') buf_str(b, "\\b");
        else if (c == '\f') buf_str(b, "\\f");
        else if (c == '\n') buf_str(b, "\\n");
        else if (c == '\r') buf_str(b, "\\r");
        else if (c == '\t') buf_str(b, "\\t");
        else if (c < 0x20) {
            buf_str(b, "\\u00");
            buf_ch(b, hx[c >> 4]);
            buf_ch(b, hx[c & 15]);
        } else buf_ch(b, (char)c);
    }
    buf_ch(b, '"');
}

static void canon(Buf *b, int v) {
    Node *x = &nodes[v];
    switch (x->type) {
    case J_NULL: buf_str(b, "null"); break;
    case J_FALSE: buf_str(b, "false"); break;
    case J_TRUE: buf_str(b, "true"); break;
    case J_INT:
        if (x->n == 2 && x->s[0] == '-' && x->s[1] == '0') buf_ch(b, '0');
        else buf_add(b, x->s, x->n);
        break;
    case J_STR: canon_string(b, x->s, x->n); break;
    case J_ARR:
        buf_ch(b, '[');
        for (int c = x->first; c >= 0; c = nodes[c].next) {
            if (c != x->first) buf_ch(b, ',');
            canon(b, c);
        }
        buf_ch(b, ']');
        break;
    case J_OBJ: {
        int *a = sorted_children(v), n = x->count;
        buf_ch(b, '{');
        for (int i = 0; i < n; i++) {
            if (i) buf_ch(b, ',');
            canon_string(b, nodes[a[i]].key, nodes[a[i]].kn);
            buf_ch(b, ':');
            canon(b, a[i]);
        }
        buf_ch(b, '}');
        free(a);
        break;
    }
    }
}

/* --------------------------------------------------------- shape checking */

static int get(int obj, const char *key) {
    size_t n = strlen(key);
    for (int c = nodes[obj].first; c >= 0; c = nodes[c].next)
        if (same(nodes[c].key, nodes[c].kn, (const u8 *)key, n)) return c;
    return -1;
}

/* v must be an object with exactly these keys (space separated). */
static void exact(int v, const char *keys, const char *what) {
    if (v < 0 || nodes[v].type != J_OBJ) refuse(3, what);
    int count = 0;
    const char *p = keys;
    while (*p) {
        const char *q = p;
        while (*q && *q != ' ') q++;
        int found = 0;
        for (int c = nodes[v].first; c >= 0; c = nodes[c].next)
            if (same(nodes[c].key, nodes[c].kn, (const u8 *)p, (size_t)(q - p))) found = 1;
        if (!found) refuse(3, what);
        count++;
        p = *q ? q + 1 : q;
    }
    if (count != nodes[v].count) refuse(3, what);
}

static int need(int v, int type, const char *what) {
    if (v < 0 || nodes[v].type != type) refuse(3, what);
    return v;
}
static int integer(int v) { return need(v, J_INT, "a number was due"); }

/* The value of an integer node if it is 0 .. max, else R5. */
static u64 fit(int v, u64 max) {
    const u8 *s = nodes[v].s;
    size_t n = nodes[v].n, i = 0;
    if (s[0] == '-') {
        if (n == 2 && s[1] == '0') return 0;
        refuse(5, "a negative number does not fit its field"); /* CHOICE: R5, not R3 */
    }
    u64 x = 0;
    for (; i < n; i++) {
        u64 d = (u64)(s[i] - '0');
        if (x > (max - d) / 10) refuse(5, "a number does not fit its field");
        x = x * 10 + d;
    }
    return x;
}
static u32 f32(int v) { return (u32)fit(v, 0xFFFFFFFFull); }

/* A reference: as f32, but never the NONE marker (erratum 1). */
static u32 fref(int v) {
    u32 x = f32(v);
    if (x == NONE) refuse(5, "a reference equals 0xFFFFFFFF, the NONE marker");
    return x;
}

static u32 as_count(u64 v) {
    if (v > 0xFFFFFFFFull) refuse(5, "a count does not fit its field");
    return (u32)v;
}

/* ------------------------------------------------------------ the builder */

static u64 n_expr, n_name = 1, n_level = 1, n_decl, n_const, n_rule, n_us, n_let, n_blob, n_exc;
static u64 off_name, off_blob, off_decl, off_exc;
static Buf canonbuf, blobbuf, metabuf;

static void check_id(int v, u64 want) {
    const u8 *s = nodes[v].s;
    size_t n = nodes[v].n;
    Buf w = {0, 0, 0};
    buf_u64(&w, want);
    int ok = same(s, n, w.p, w.n);
    free(w.p);
    if (!ok) refuse(4, "ids must be dense and ascending");
}

static void maybe_exception(int root, const u8 *line, size_t n) {
    canonbuf.n = 0;
    canon(&canonbuf, root);
    if (same(canonbuf.p, canonbuf.n, line, n)) return;
    put_u32(F_EXC_LINE, (u32)g_line);
    put(F_EXC_DAT, line, n);
    off_exc += n;
    put_u64(F_EXC_OFF, off_exc);
    n_exc++;
}

static void add_blob(const u8 *d, size_t n) {
    put(F_BLOB_DAT, d, n);
    off_blob += n;
    put_u64(F_BLOB_OFF, off_blob);
    n_blob++;
}

static const char *EXPR_KEYS[11] = {"bvar", "sort", "const", "app", "lam", "forallE",
                                    "letE", "proj", "mdata", "natVal", "strVal"};
static const char *BINDERS[4] = {"default", "implicit", "strictImplicit", "instImplicit"};

static int key_is(int v, const char *k) {
    return same(nodes[v].key, nodes[v].kn, (const u8 *)k, strlen(k));
}

/* The one child of a two-key line that is not the id key. */
static int other_child(int root, int id, const char *what) {
    if (nodes[root].count != 2) refuse(3, what);
    return nodes[root].first == id ? nodes[id].next : nodes[root].first;
}

static void expression(int root, int id) {
    int body = other_child(root, id, "an expression line has its id and one kind");
    int kind = -1;
    for (int k = 0; k < 11; k++)
        if (key_is(body, EXPR_KEYS[k])) kind = k;
    if (kind < 0) refuse(3, "unknown expression kind");
    integer(id);

    u32 a = 0, b = 0, c = 0, flags = 0;
    int x = -1, y = -1, z = -1, w = -1;
    /* First every shape check (R3), then the id (R4), then every range (R5). */
    switch (kind) {
    case 0: case 1:
        integer(body);
        break;
    case 2:
        exact(body, "name us", "const needs exactly name, us");
        x = integer(get(body, "name"));
        y = need(get(body, "us"), J_ARR, "const.us must be a list");
        for (int i = nodes[y].first; i >= 0; i = nodes[i].next) integer(i);
        break;
    case 3:
        exact(body, "arg fn", "app needs exactly arg, fn");
        x = integer(get(body, "fn"));
        y = integer(get(body, "arg"));
        break;
    case 4: case 5: {
        exact(body, "binderInfo body name type", "lam/forallE need binderInfo, body, name, type");
        x = integer(get(body, "type"));
        y = integer(get(body, "body"));
        z = integer(get(body, "name"));
        int bi = need(get(body, "binderInfo"), J_STR, "binderInfo must be a string");
        int found = 0;
        for (u32 k = 0; k < 4; k++)
            if (same(nodes[bi].s, nodes[bi].n, (const u8 *)BINDERS[k], strlen(BINDERS[k]))) {
                flags = k;
                found = 1;
            }
        if (!found) refuse(3, "unknown binderInfo");
        break;
    }
    case 6: {
        exact(body, "body name nondep type value", "letE needs body, name, nondep, type, value");
        x = integer(get(body, "type"));
        y = integer(get(body, "value"));
        z = integer(get(body, "body"));
        w = integer(get(body, "name"));
        int nd = get(body, "nondep");
        if (nodes[nd].type != J_TRUE && nodes[nd].type != J_FALSE) refuse(3, "nondep must be true or false");
        flags = nodes[nd].type == J_TRUE;
        break;
    }
    case 7:
        exact(body, "idx struct typeName", "proj needs exactly idx, struct, typeName");
        x = integer(get(body, "typeName"));
        y = integer(get(body, "idx"));
        z = integer(get(body, "struct"));
        break;
    case 8:
        exact(body, "data expr", "mdata needs exactly data, expr");
        x = integer(get(body, "expr"));
        y = need(get(body, "data"), J_OBJ, "mdata.data must be an object");
        break;
    case 9:
        need(body, J_STR, "natVal takes a string of digits");
        if (!nodes[body].n) refuse(3, "natVal takes a string of digits");
        for (size_t i = 0; i < nodes[body].n; i++)
            if (!is_digit(nodes[body].s[i])) refuse(3, "natVal takes a string of digits");
        break;
    case 10:
        need(body, J_STR, "strVal takes a string");
        break;
    }
    check_id(id, n_expr);
    if (n_expr > 0xFFFFFFFEull) refuse(5, "too many expressions");

    switch (kind) {
    case 0:
        a = f32(body); /* an index, not a reference */
        break;
    case 1:
        a = fref(body);
        break;
    case 2: {
        a = fref(x);
        b = as_count(n_us);
        u64 k = 0;
        for (int i = nodes[y].first; i >= 0; i = nodes[i].next) {
            put_u32(F_US, fref(i));
            k++;
        }
        n_us += k;
        as_count(n_us);
        c = as_count(k);
        break;
    }
    case 3:
        a = fref(x);
        b = fref(y);
        break;
    case 4: case 5:
        a = fref(x);
        b = fref(y);
        c = fref(z);
        break;
    case 7:
        a = fref(x);
        b = f32(y); /* the field index, not a reference */
        c = fref(z);
        break;
    case 6:
        a = fref(x);
        b = fref(y);
        c = as_count(n_let);
        put_u32(F_LET, fref(z));
        put_u32(F_LET, fref(w));
        n_let++;
        break;
    case 8:
        a = fref(x);
        b = as_count(n_blob);
        blobbuf.n = 0;
        canon(&blobbuf, y);
        add_blob(blobbuf.p, blobbuf.n);
        break;
    case 9: case 10:
        a = as_count(n_blob);
        add_blob(nodes[body].s, nodes[body].n);
        break;
    }
    put_u8(F_EXPR, (u32)kind + 16 * flags);
    put_u32(F_EXPR, a);
    put_u32(F_EXPR, b);
    put_u32(F_EXPR, c);
    n_expr++;
}

static void name_line(int root, int id) {
    int body = other_child(root, id, "a name line has its id and str or num");
    integer(id);
    int is_str = key_is(body, "str");
    if (!is_str && !key_is(body, "num")) refuse(3, "a name line needs str or num");
    int pre, part;
    if (is_str) {
        exact(body, "pre str", "str needs exactly pre, str");
        pre = integer(get(body, "pre"));
        part = need(get(body, "str"), J_STR, "str.str must be a string");
    } else {
        exact(body, "i pre", "num needs exactly i, pre");
        pre = integer(get(body, "pre"));
        part = integer(get(body, "i"));
    }
    check_id(id, n_name);
    if (n_name > 0xFFFFFFFEull) refuse(5, "too many names");
    u32 p = fref(pre);
    u64 num = is_str ? 0 : fit(part, ~0ull);
    put_u8(F_NAME_ROWS, is_str ? 1 : 2);
    put_u32(F_NAME_ROWS, p);
    put_u64(F_NAME_ROWS, num);
    if (is_str) {
        put(F_NAME_DAT, nodes[part].s, nodes[part].n);
        off_name += nodes[part].n;
    }
    put_u64(F_NAME_OFF, off_name);
    put_u32(F_NAME_LINE, (u32)g_line);
    n_name++;
}

static void level_line(int root, int id) {
    int body = other_child(root, id, "a level line has its id and one kind");
    integer(id);
    u32 kind;
    int x, y = -1;
    if (key_is(body, "succ")) { kind = 1; x = integer(body); }
    else if (key_is(body, "param")) { kind = 4; x = integer(body); }
    else if (key_is(body, "max") || key_is(body, "imax")) {
        kind = key_is(body, "max") ? 2 : 3;
        need(body, J_ARR, "max/imax take a two-element list");
        if (nodes[body].count != 2) refuse(3, "max/imax take a two-element list");
        x = integer(nodes[body].first);
        y = integer(nodes[nodes[body].first].next);
    } else refuse(3, "unknown level kind");
    check_id(id, n_level);
    if (n_level > 0xFFFFFFFEull) refuse(5, "too many levels");
    u32 a = fref(x), b = y < 0 ? 0 : fref(y);
    put_u8(F_LEVEL_ROWS, kind);
    put_u32(F_LEVEL_ROWS, a);
    put_u32(F_LEVEL_ROWS, b);
    put_u32(F_LEVEL_LINE, (u32)g_line);
    n_level++;
}

static const char *DECL_KEYS[6] = {"thm", "def", "opaque", "axiom", "quot", "inductive"};
static const char *DECL_SHAPE[5] = {
    "all levelParams name type value",
    "all hints levelParams name safety type value",
    "all isUnsafe levelParams name type value",
    "isUnsafe levelParams name type",
    "kind levelParams name type"};

#define TYPE_KEYS "all ctors isRec isReflexive isUnsafe levelParams name numIndices numNested numParams type"
#define CTOR_KEYS "cidx induct isUnsafe levelParams name numFields numParams type"
#define REC_KEYS "all isUnsafe k levelParams name numIndices numMinors numMotives numParams rules type"

static void const_row(int name, u32 role, int type) {
    put_u32(F_CONST, fref(name));
    put_u32(F_CONST, as_count(n_decl));
    put_u8(F_CONST, role);
    put_u32(F_CONST, fref(type));
    n_const++;
    as_count(n_const);
}

static void decl_row(u32 kind, u32 name, u32 type, u32 value, u32 first_const, u32 first_rule,
                     const u8 *line, size_t n) {
    put_u8(F_DECL_ROWS, kind);
    put_u32(F_DECL_ROWS, name);
    put_u32(F_DECL_ROWS, type);
    put_u32(F_DECL_ROWS, value);
    put_u32(F_DECL_ROWS, (u32)g_line);
    put_u32(F_DECL_ROWS, first_const);
    put_u32(F_DECL_ROWS, first_rule);
    put(F_DECL_DAT, line, n);
    off_decl += n;
    put_u64(F_DECL_OFF, off_decl);
    n_decl++;
    as_count(n_decl);
}

static void declaration(int body, u32 kind, const u8 *line, size_t n) {
    u32 first_const = as_count(n_const), first_rule = as_count(n_rule);
    if (kind < 5) {
        exact(body, DECL_SHAPE[kind], "a declaration does not have exactly its keys");
        int name = integer(get(body, "name")), type = integer(get(body, "type"));
        int value = kind < 3 ? integer(get(body, "value")) : -1;
        u32 nm = fref(name), ty = fref(type), va = value < 0 ? NONE : fref(value);
        const_row(name, 0, type);
        decl_row(kind, nm, ty, va, first_const, first_rule, line, n);
        return;
    }
    exact(body, "ctors recs types", "inductive needs exactly ctors, recs, types");
    int types = need(get(body, "types"), J_ARR, "types must be a list");
    int ctors = need(get(body, "ctors"), J_ARR, "ctors must be a list");
    int recs = need(get(body, "recs"), J_ARR, "recs must be a list");
    if (!nodes[types].count) refuse(3, "types must not be empty");
    for (int t = nodes[types].first; t >= 0; t = nodes[t].next) {
        exact(t, TYPE_KEYS, "a type does not have exactly its keys");
        integer(get(t, "name"));
        integer(get(t, "type"));
    }
    for (int t = nodes[ctors].first; t >= 0; t = nodes[t].next) {
        exact(t, CTOR_KEYS, "a constructor does not have exactly its keys");
        integer(get(t, "name"));
        integer(get(t, "type"));
    }
    for (int t = nodes[recs].first; t >= 0; t = nodes[t].next) {
        exact(t, REC_KEYS, "a recursor does not have exactly its keys");
        integer(get(t, "name"));
        integer(get(t, "type"));
        int rules = need(get(t, "rules"), J_ARR, "rules must be a list");
        for (int r = nodes[rules].first; r >= 0; r = nodes[r].next) {
            exact(r, "ctor nfields rhs", "a rule does not have exactly ctor, nfields, rhs");
            integer(get(r, "ctor"));
            integer(get(r, "nfields"));
            integer(get(r, "rhs"));
        }
    }
    int first = nodes[types].first;
    u32 nm = fref(get(first, "name")), ty = fref(get(first, "type"));
    for (int t = nodes[types].first; t >= 0; t = nodes[t].next) const_row(get(t, "name"), 1, get(t, "type"));
    for (int t = nodes[ctors].first; t >= 0; t = nodes[t].next) const_row(get(t, "name"), 2, get(t, "type"));
    for (int t = nodes[recs].first; t >= 0; t = nodes[t].next) {
        u32 rec_row = as_count(n_const);
        const_row(get(t, "name"), 3, get(t, "type"));
        int rules = get(t, "rules");
        for (int r = nodes[rules].first; r >= 0; r = nodes[r].next) {
            put_u32(F_RULE, rec_row);
            put_u32(F_RULE, fref(get(r, "ctor")));
            put_u32(F_RULE, f32(get(r, "nfields")));
            put_u32(F_RULE, fref(get(r, "rhs")));
            n_rule++;
            as_count(n_rule);
        }
    }
    decl_row(5, nm, ty, NONE, first_const, first_rule, line, n);
}

static void meta_line(const u8 *line, size_t n) {
    int root = parse_line(line, n);
    /* CHOICE: line 0 is exactly {"meta": {...}}; other keys inside meta are free. */
    if (nodes[root].type != J_OBJ || nodes[root].count != 1) refuse(1, "line 0 is not the meta line");
    int meta = get(root, "meta");
    if (meta < 0 || nodes[meta].type != J_OBJ) refuse(1, "line 0 is not the meta line");
    int format = get(meta, "format");
    if (format < 0 || nodes[format].type != J_OBJ) refuse(1, "meta has no format");
    int version = get(format, "version");
    if (version < 0 || nodes[version].type != J_STR || nodes[version].n < 4 ||
        memcmp(nodes[version].s, "3.1.", 4))
        refuse(1, "this index needs lean4export 3.1.x");
    buf_add(&metabuf, line, n);
}

static void one_line(const u8 *line, size_t n, u64 offset) {
    if (g_line >= 0xFFFFFFFFull) refuse(5, "there must be fewer than 2^32 lines");
    if (!n) refuse(2, "empty line");
    if (g_line % 4096 == 0) put_u64(F_LINEPOS, offset);
    if (g_line == 0) {
        meta_line(line, n);
        return;
    }
    int root = parse_line(line, n);
    if (nodes[root].type != J_OBJ) refuse(3, "a line must be an object");
    if (get(root, "meta") >= 0) refuse(1, "a second meta line"); /* CHOICE: R1 whatever else it holds */
    int ie = get(root, "ie"), in = get(root, "in"), il = get(root, "il");
    if (ie >= 0) { expression(root, ie); maybe_exception(root, line, n); return; }
    if (in >= 0) { name_line(root, in); maybe_exception(root, line, n); return; }
    if (il >= 0) { level_line(root, il); maybe_exception(root, line, n); return; }
    if (nodes[root].count == 1)
        for (u32 k = 0; k < 6; k++)
            if (key_is(nodes[root].first, DECL_KEYS[k])) {
                declaration(nodes[root].first, k, line, n);
                return;
            }
    refuse(3, "not an expression, name, level or declaration line");
}

/* ---------------------------------------------------------------- finishing */

static void write_text(const char *dir, const char *name, const Buf *b) {
    char *p = path_in(dir, name);
    FILE *f = fopen(p, "wb");
    if (!f || fwrite(b->p, 1, b->n, f) != b->n || fclose(f)) die("cannot write an output file");
    free(p);
}

static void count_field(Buf *b, const char *key, u64 v, int comma) {
    buf_ch(b, '"');
    buf_str(b, key);
    buf_str(b, "\":");
    buf_u64(b, v);
    if (comma) buf_ch(b, ',');
}

static void write_header(u64 bytes, u64 lines, const char *sha) {
    Buf h = {0, 0, 0};
    buf_str(&h, "{\"counts\":{");
    count_field(&h, "blob", n_blob, 1);
    count_field(&h, "const", n_const, 1);
    count_field(&h, "decl", n_decl, 1);
    count_field(&h, "exc", n_exc, 1);
    count_field(&h, "expr", n_expr, 1);
    count_field(&h, "let", n_let, 1);
    count_field(&h, "level", n_level, 1);
    count_field(&h, "name", n_name, 1);
    count_field(&h, "rule", n_rule, 1);
    count_field(&h, "us", n_us, 0);
    buf_str(&h, "},\"format\":\"pcs-index/1\",\"linepos_step\":4096,\"source\":{");
    count_field(&h, "bytes", bytes, 1);
    count_field(&h, "lines", lines, 1);
    buf_str(&h, "\"meta\":");
    canon_string(&h, metabuf.p, metabuf.n);
    buf_str(&h, ",\"sha256\":\"");
    buf_str(&h, sha);
    buf_str(&h, "\"}}");
    put(F_HEADER, h.p, h.n);
    free(h.p);
}

int main(int argc, char **argv) {
    const char *dir = NULL, *input = NULL, *expect = NULL;
    for (int i = 1; i < argc; i++) {
        if (!strcmp(argv[i], "--out") && i + 1 < argc) dir = argv[++i];
        else if (!strcmp(argv[i], "--expect-sha256") && i + 1 < argc) expect = argv[++i];
        else if (!input) input = argv[i];
        else die("too many arguments");
    }
    if (!dir || !input) die("usage: pcs-build --out FOLDER [--expect-sha256 HEX] (EXPORT | -)");
    long long started = now_s();

    FILE *in = NULL;
    if (!strcmp(input, "-")) stdin_binary();
    else {
        in = fopen(input, "rb");
        if (!in) die("cannot open the export");
    }
    if (make_dir(dir) && (remove_dir(dir) || make_dir(dir))) {
        say(2, "refused: the output folder exists and is not empty, or cannot be made\n");
        return 2;
    }
    out_open(dir);
    put_u64(F_BLOB_OFF, 0);
    put_u64(F_DECL_OFF, 0);
    put_u64(F_EXC_OFF, 0);
    /* row 0: the anonymous name and level zero */
    put_u8(F_NAME_ROWS, 0);
    put_u32(F_NAME_ROWS, 0);
    put_u64(F_NAME_ROWS, 0);
    put_u64(F_NAME_OFF, 0);
    put_u64(F_NAME_OFF, 0);
    put_u32(F_NAME_LINE, NONE);
    put_u8(F_LEVEL_ROWS, 0);
    put_u32(F_LEVEL_ROWS, 0);
    put_u32(F_LEVEL_ROWS, 0);
    put_u32(F_LEVEL_LINE, NONE);

    Sha source;
    sha_init(&source);
    size_t chunk_size = 1u << 20;
    u8 *chunk = xrealloc(NULL, chunk_size);
    Buf pending = {0, 0, 0};
    u64 offset = 0;
    for (;;) {
        size_t got;
        if (in) {
            got = fread(chunk, 1, chunk_size, in);
            if (!got && ferror(in)) die("reading the export failed");
        } else {
            long long r = read_fd(0, chunk, chunk_size);
            if (r < 0) die("reading stdin failed");
            got = (size_t)r;
        }
        if (!got) break;
        sha_add(&source, chunk, got);
        size_t start = 0;
        for (size_t i = 0; i < got; i++) {
            if (chunk[i] != '\n') continue;
            const u8 *line = chunk + start;
            size_t n = i - start;
            if (pending.n) {
                buf_add(&pending, line, n);
                line = pending.p;
                n = pending.n;
            }
            one_line(line, n, offset);
            offset += n + 1;
            g_line++;
            pending.n = 0;
            start = i + 1;
        }
        if (start < got) buf_add(&pending, chunk + start, got - start);
    }
    if (pending.n) refuse(2, "the export does not end with a newline");
    if (!g_line) refuse(1, "the export is empty: there is no meta line"); /* CHOICE: R1 */

    char source_hex[65];
    sha_hex(&source, source_hex);
    if (expect && strcmp(expect, source_hex)) {
        say(2, "refused: the input's SHA-256 is not the expected one; no MANIFEST.json written\n");
        return 2;
    }
    put_u64(F_LINEPOS, offset);
    write_header(offset, g_line, source_hex);
    out_close();

    Buf m = {0, 0, 0};
    buf_str(&m, "{\"files\":{");
    for (int i = 0; i < NFILES; i++) {
        if (i) buf_ch(&m, ',');
        buf_ch(&m, '"');
        buf_str(&m, FILE_NAMES[i]);
        buf_str(&m, "\":{\"bytes\":");
        buf_u64(&m, out[i].bytes);
        buf_str(&m, ",\"sha256\":\"");
        buf_str(&m, out[i].hex);
        buf_str(&m, "\"}");
    }
    buf_str(&m, "},\"format\":\"pcs-index/1\"}");
    Sha ms;
    char fingerprint[65];
    sha_init(&ms);
    sha_add(&ms, m.p, m.n);
    sha_hex(&ms, fingerprint);

    Buf info = {0, 0, 0};
    buf_str(&info, "{\"builder\":\"" VERSION "\",\"fingerprint\":\"");
    buf_str(&info, fingerprint);
    buf_str(&info, "\",\"seconds\":");
    buf_u64(&info, (u64)(now_s() - started));
    buf_ch(&info, '}');
    write_text(dir, "BUILD.json", &info);

    /* MANIFEST.json last, and by rename, so its presence means "complete". */
    write_text(dir, "MANIFEST.tmp", &m);
    char *tmp = path_in(dir, "MANIFEST.tmp"), *final = path_in(dir, "MANIFEST.json");
    if (rename(tmp, final)) die("cannot finish MANIFEST.json");

    say(1, fingerprint);
    say(1, "\n");
    return 0;
}
