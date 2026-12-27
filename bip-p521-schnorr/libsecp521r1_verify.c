#define _POSIX_C_SOURCE 200809L
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "secp521r1.h"
#include "secp521r1_schnorrsig.h"
/* Verifies with libsecp521r1 as bip-tapscript-c2 implementations call it:
 * a 66-byte key and a 132-byte signature only. Reads lines of
 * <pubkey hex> <message hex, or - for empty> <signature hex> from stdin
 * and prints 1 or 0 for each. Build: see differential.py. */
static int hexval(char c) {
    if (c >= '0' && c <= '9') return c - '0';
    if (c >= 'a' && c <= 'f') return c - 'a' + 10;
    if (c >= 'A' && c <= 'F') return c - 'A' + 10;
    return -1;
}
/* Decodes the NUL-terminated hex string h into o, which holds strlen(h) / 2
 * bytes. Returns 0, or -1 for an odd length or a non-hex character. */
static int unhex(const char *h, unsigned char *o) {
    size_t n = strlen(h), i;
    if (n % 2) return -1;
    for (i = 0; i < n / 2; i++) {
        int hi = hexval(h[2 * i]), lo = hexval(h[2 * i + 1]);
        if (hi < 0 || lo < 0) return -1;
        o[i] = (unsigned char)(hi * 16 + lo);
    }
    return 0;
}
int main(void) {
    char *line = NULL;
    size_t cap = 0;
    ssize_t len;
    secp521r1_selftest(); /* before the static context is used */
    while ((len = getline(&line, &cap, stdin)) != -1) {
        char *a, *m, *s, *extra;
        unsigned char *pk, *msg, *sig;
        size_t pl, ml, sl;
        int ok, bad;
        secp521r1_pubkey p;
        while (len > 0 && (line[len - 1] == '\n' || line[len - 1] == '\r')) line[--len] = 0;
        a = strtok(line, " ");
        m = strtok(NULL, " ");
        s = strtok(NULL, " ");
        extra = strtok(NULL, " ");
        if (!a || !m || !s || extra) {
            fprintf(stderr, "malformed line: expected three space-separated fields\n");
            free(line);
            return 1;
        }
        pl = strlen(a) / 2;
        ml = strcmp(m, "-") ? strlen(m) / 2 : 0;
        sl = strlen(s) / 2;
        pk = malloc(pl + 1);
        msg = malloc(ml + 1);
        sig = malloc(sl + 1);
        if (!pk || !msg || !sig) {
            fprintf(stderr, "out of memory\n");
            free(pk); free(msg); free(sig); free(line);
            return 1;
        }
        bad = unhex(a, pk) < 0 || unhex(s, sig) < 0 || (strcmp(m, "-") && unhex(m, msg) < 0);
        if (bad) {
            fprintf(stderr, "malformed line: odd-length or non-hex field\n");
            free(pk); free(msg); free(sig); free(line);
            return 1;
        }
        ok = pl == 66 && sl == 132 && secp521r1_ec_pubkey_parse(secp521r1_context_static, &p, pk, 66) &&
             secp521r1_schnorrsig_verify(secp521r1_context_static, sig, msg, ml, &p);
        printf("%d\n", ok);
        free(pk); free(msg); free(sig);
    }
    free(line);
    return 0;
}
