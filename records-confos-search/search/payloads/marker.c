/* SPDX-License-Identifier: MIT */
#include <stdio.h>
int main(int argc, char **argv) {
    if (argc != 2) return 2;
    FILE *f = fopen(argv[1], "wx");
    if (!f) return 3;
    fputs("search-marker\n", f);
    return fclose(f) ? 4 : 0;
}
