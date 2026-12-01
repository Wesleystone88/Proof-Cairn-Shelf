/* The walk of tools/spine.py, compiled: each reached declaration's direct uses.
 *
 * Usage:  spine-walk INDEX TOPDECL NDECL NNAME NCONST NEXPR OUT
 * INDEX is a pcs-index/1 folder (INDEX.md). TOPDECL is the top's declaration row.
 * Run by tools/spine_fast.py, which passes the counts from the index header.
 *
 * Visits declaration rows from the top down to 0, as tools/spine.py does, and only
 * those somebody reached has used. For each it writes, as little-endian u32:
 *     d  k  u1 ... uk        the k declarations row d uses directly, itself excluded
 * and at the end  0xFFFFFFFF  n  name1 ... namen,  the constants used that no row
 * defines. The rules are spine.py's: B is used by A when B's name is a constant in
 * A's type or value, or A projects a field out of B; for an inductive block the
 * types of its constants and its recursor rules are walked.
 *
 * Exit: 0 done; 2 a use points at the same or a later row ("forward use"); 3 I/O.
 *
 * No C headers are included (the clang that ships with Lean on Windows has none);
 * the few functions used are declared below.
 */
typedef __SIZE_TYPE__ size_t;
typedef __UINT8_TYPE__ u8;
typedef __UINT32_TYPE__ u32;
typedef __UINT64_TYPE__ u64;
#define NULL ((void *)0)

typedef struct sw_file FILE;
FILE *fopen(const char *, const char *);
int fclose(FILE *);
size_t fread(void *, size_t, size_t, FILE *);
size_t fwrite(const void *, size_t, size_t, FILE *);
int ferror(FILE *);
int snprintf(char *, size_t, const char *, ...);
int printf(const char *, ...);
int fflush(FILE *);
void *malloc(size_t);
void *calloc(size_t, size_t);
void *realloc(void *, size_t);
__attribute__((noreturn)) void exit(int);
unsigned long long strtoull(const char *, char **, int);

#ifdef _WIN32
void *CreateFileA(const char *, u32, u32, void *, u32, u32, void *);
void *CreateFileMappingA(void *, void *, u32, u32, u32, const char *);
void *MapViewOfFile(void *, u32, u32, u32, size_t);
#else
int open(const char *, int, ...);
void *mmap(void *, size_t, int, int, int, long);
#endif

#define NONE 0xFFFFFFFFu
#define INDUCTIVE 5

static void die(const char *what)
{
    printf("error: %s\n", what);
    exit(3);
}

static const char *path_of(const char *folder, const char *name)
{
    static char p[4096];
    snprintf(p, sizeof p, "%s/%s", folder, name);
    return p;
}

/* a whole small file in memory */
static u8 *slurp(const char *folder, const char *name, u64 bytes)
{
    u8 *buf = malloc(bytes ? bytes : 1);
    FILE *f = fopen(path_of(folder, name), "rb");
    if (!buf || !f) die(name);
    u64 got = 0;
    while (got < bytes) {
        size_t want = bytes - got > (1u << 24) ? (1u << 24) : (size_t)(bytes - got);
        size_t n = fread(buf + got, 1, want, f);
        if (!n) die(name);
        got += n;
    }
    fclose(f);
    return buf;
}

/* a large file, mapped read-only */
static const u8 *map_file(const char *folder, const char *name, u64 bytes)
{
    const char *p = path_of(folder, name);
#ifdef _WIN32
    void *file = CreateFileA(p, 0x80000000u, 1, NULL, 3, 0x80 | 0x10000000u, NULL);
    if (file == (void *)-1) die(name);
    void *map = CreateFileMappingA(file, NULL, 2, 0, 0, NULL);
    if (!map) die(name);
    const u8 *view = MapViewOfFile(map, 4, 0, 0, 0);
    if (!view) die(name);
    (void)bytes;
    return view;
#else
    int fd = open(p, 0);
    if (fd < 0) die(name);
    void *view = mmap(NULL, bytes, 1, 2, fd, 0);
    if (view == (void *)-1) die(name);
    return view;
#endif
}

static inline u32 rd32(const u8 *p)
{
    u32 v;
    __builtin_memcpy(&v, p, 4);
    return v;
}

typedef struct { u32 *v; size_t n, cap; } list;

static void push(list *l, u32 x)
{
    if (l->n == l->cap) {
        l->cap = l->cap ? 2 * l->cap : 1024;
        l->v = realloc(l->v, l->cap * sizeof *l->v);
        if (!l->v) die("out of memory");
    }
    l->v[l->n++] = x;
}

int main(int argc, char **argv)
{
    if (argc != 8) die("usage: spine-walk INDEX TOPDECL NDECL NNAME NCONST NEXPR OUT");
    const char *ix = argv[1];
    u32 top = (u32)strtoull(argv[2], NULL, 10);
    u64 ndecl = strtoull(argv[3], NULL, 10), nname = strtoull(argv[4], NULL, 10);
    u64 nconst = strtoull(argv[5], NULL, 10), nexpr = strtoull(argv[6], NULL, 10);
    if (top >= ndecl) die("the top is not a declaration row");

    /* row layouts: decl <BIIIIII>, const <IIBI>, rule <IIII>, let <II>, expr <BIII> */
    FILE *f = fopen(path_of(ix, "decl.rows"), "rb");
    if (!f) die("decl.rows");
    fclose(f);
    u8 *decl = slurp(ix, "decl.rows", 25 * ndecl);
    u8 *cons = slurp(ix, "const.rows", 13 * nconst);
    u64 nrule = 0, nlet = 0;
    /* rule.rows and let.rows are mapped: their sizes need not be passed */
    const u8 *rules = NULL, *lets = NULL;
    {
        FILE *r = fopen(path_of(ix, "rule.rows"), "rb");
        FILE *l = fopen(path_of(ix, "let.rows"), "rb");
        if (!r || !l) die("rule.rows or let.rows");
        static u8 chunk[1 << 16];
        size_t n;
        u64 rb = 0, lb = 0;
        while ((n = fread(chunk, 1, sizeof chunk, r)) > 0) rb += n;
        while ((n = fread(chunk, 1, sizeof chunk, l)) > 0) lb += n;
        fclose(r);
        fclose(l);
        nrule = rb / 16;
        nlet = lb / 8;
        rules = slurp(ix, "rule.rows", rb);
        lets = slurp(ix, "let.rows", lb);
    }
    const u8 *expr = map_file(ix, "expr.rows", 13 * nexpr);

    u32 *decl_of = malloc(nname * sizeof *decl_of);
    u32 *stamp = calloc(ndecl, sizeof *stamp);
    u8 *reached = calloc(ndecl, 1), *undefined = calloc(nname, 1);
    u64 *seen = calloc(nexpr / 64 + 1, sizeof *seen);
    if (!decl_of || !stamp || !reached || !undefined || !seen) die("out of memory");
    for (u64 i = 0; i < nname; i++) decl_of[i] = NONE;
    for (u64 d = 0; d < ndecl; d++) {
        u32 first = rd32(decl + 25 * d + 17);
        u64 end = d + 1 < ndecl ? rd32(decl + 25 * (d + 1) + 17) : nconst;
        for (u64 k = first; k < end; k++) decl_of[rd32(cons + 13 * k)] = (u32)d;
    }

    FILE *out = fopen(argv[7], "wb");
    if (!out) die("cannot write the output");
    list stack = {0}, touched = {0}, uses = {0};
    u64 done = 0, edges = 0, visits = 0;
    reached[top] = 1;
    for (u64 d = (u64)top + 1; d-- > 0;) {
        if (!reached[d]) continue;
        const u8 *row = decl + 25 * d;
        stack.n = touched.n = uses.n = 0;
        if (row[0] == INDUCTIVE) {
            u64 first = rd32(row + 17), end = d + 1 < ndecl ? rd32(decl + 25 * (d + 1) + 17) : nconst;
            for (u64 k = first; k < end; k++) push(&stack, rd32(cons + 13 * k + 9));
            u64 r0 = rd32(row + 21), r1 = d + 1 < ndecl ? rd32(decl + 25 * (d + 1) + 21) : nrule;
            for (u64 k = r0; k < r1; k++) push(&stack, rd32(rules + 16 * k + 12));
        } else {
            u32 type = rd32(row + 5), value = rd32(row + 9);
            push(&stack, type);
            if (value != NONE) push(&stack, value);
        }
        while (stack.n) {
            u32 e = stack.v[--stack.n];
            if (e >= nexpr) die("expression id out of range");
            u64 bit = (u64)1 << (e & 63);
            if (seen[e >> 6] & bit) continue;
            seen[e >> 6] |= bit;
            push(&touched, e);
            const u8 *x = expr + 13 * (u64)e;
            u32 kind = x[0] & 15, a = rd32(x + 1), b = rd32(x + 5), c = rd32(x + 9);
            if (kind == 2 || kind == 7) {                       /* const, proj */
                if (a >= nname) die("name id out of range");
                u32 t = decl_of[a];
                if (t == NONE) {
                    undefined[a] = 1;
                } else if (t != d && stamp[t] != (u32)d + 1) {
                    stamp[t] = (u32)d + 1;
                    push(&uses, t);
                }
                if (kind == 7) push(&stack, c);
            } else if (kind == 3 || kind == 4 || kind == 5) {   /* app, lam, forallE */
                push(&stack, a);
                push(&stack, b);
            } else if (kind == 6) {                             /* letE */
                if (c >= nlet) die("let id out of range");
                push(&stack, a);
                push(&stack, b);
                push(&stack, rd32(lets + 8 * (u64)c));
            } else if (kind == 8) {                             /* mdata */
                push(&stack, a);
            }
        }
        for (size_t i = 0; i < touched.n; i++) seen[touched.v[i] >> 6] = 0;
        for (size_t i = 0; i < uses.n; i++) {
            if (uses.v[i] >= d) {
                printf("forward use: row %llu uses row %u\n", (unsigned long long)d, uses.v[i]);
                return 2;
            }
            reached[uses.v[i]] = 1;
        }
        u32 head[2] = {(u32)d, (u32)uses.n};
        if (fwrite(head, 4, 2, out) != 2 || fwrite(uses.v, 4, uses.n, out) != uses.n) die("write failed");
        done++;
        edges += uses.n;
        visits += touched.n;
        if (done % 100000 == 0) {
            printf("  %llu declarations, %llu uses, %llu expression visits, at row %llu\n",
                   (unsigned long long)done, (unsigned long long)edges, (unsigned long long)visits,
                   (unsigned long long)d);
            fflush(NULL);
        }
    }
    stack.n = 0;
    for (u64 i = 0; i < nname; i++)
        if (undefined[i]) push(&stack, (u32)i);
    u32 head[2] = {NONE, (u32)stack.n};
    if (fwrite(head, 4, 2, out) != 2 || fwrite(stack.v, 4, stack.n, out) != stack.n) die("write failed");
    if (ferror(out) || fclose(out)) die("write failed");
    printf("walked %llu declarations, %llu uses, %llu expression visits\n", (unsigned long long)done,
           (unsigned long long)edges, (unsigned long long)visits);
    return 0;
}
