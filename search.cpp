// Does there exist a sequence of period 22 or 26 with constant periodic autocorrelation +2?
// Mertens and Bessenrodt (1997) admit both (their eq. 37); theorem 1 of the note excludes them.
#include <cstdio>
#include <cstdint>
#include <cstdlib>
int main(int argc, char** argv) {
    int N = atoi(argv[1]);
    long total = 0, halladas = 0;
    uint32_t mask = (N == 32) ? 0xFFFFFFFFu : ((1u << N) - 1);
    for (uint32_t m = 0; m < (1u << (N - 1)); m++) {   // A_0 = +1 fixed
        uint32_t A = m << 1;                           // bit 1 = negative sign
        bool ok = true;
        for (int s = 1; s < N && ok; s++) {
            uint32_t rot = ((A >> s) | (A << (N - s))) & mask;
            int dif = __builtin_popcount((A ^ rot) & mask);
            if (N - 2 * dif != 2) ok = false;          // PAF(s) must be exactly +2
        }
        total++;
        if (ok) { halladas++; if (halladas <= 3) printf("   found: %08x\n", A); }
    }
    printf("N=%d · searched %ld sequences · with PAF = +2 at every nonzero shift: %ld\n", N, total, halladas);
    return 0;
}
