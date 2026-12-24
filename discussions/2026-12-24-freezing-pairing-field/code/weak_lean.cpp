// Model II (Craig, eq. S156): H = sum V_C + rho sum(1 - D P D) on a periodic L^3 lattice of nodes, continuous imaginary time, periodic (trace at beta).
// vmode 0: V_C from the direct formula (S154), 1: printed fit. lmode 1: printed fit for L_C, 0: D = 1, 2: L_C(fit) only where the fit is trusted (T < 150).
#include "split_energy.hpp"
#include <random>
#include <algorithm>
#include <array>
#include <chrono>
#include <cstring>
struct Seg { double t; int id; }; struct Iv { double t; float V, L; int id[8]; int who; };
static std::mt19937_64 g; static std::uniform_real_distribution<double> U(0, 1); static std::normal_distribution<float> G(0, 1);
static std::vector<std::array<float, 12>> X; static std::vector<int> freeId; static Tab* tab; static int vmode, lmode; static float S_, SL_, CZ, CW; static int orb; static long nev = 0;
static int newId() { if (freeId.empty()) { X.push_back({}); return X.size() - 1; } int i = freeId.back(); freeId.pop_back(); return i; }
static void nrm(float* x) { if (orb) { float a = 0, b = 0; for (int i = 0; i < 10; i++) (i % 5 < 3 ? a : b) += x[i] * x[i]; a = sqrtf(.6f / a); b = sqrtf(.4f / b); for (int i = 0; i < 10; i++) x[i] *= i % 5 < 3 ? a : b; return; } float s = 0; for (int i = 0; i < 10; i++) s += x[i] * x[i]; s = 1 / sqrtf(s); for (int i = 0; i < 10; i++) x[i] *= s; }
static void uni(float* x) { for (int i = 0; i < 10; i++) x[i] = G(g); nrm(x); }
static std::vector<std::array<int, 8>> q_; static std::vector<float> qV, qL;
static void evalAll() { size_t n = q_.size(); qV.resize(n); qL.resize(n); nev += n; alignas(64) float b[8][10][16];
  for (size_t s = 0; s < n; s += 16) { for (int l = 0; l < 16; l++) { const auto& q = q_[std::min(s + l, n - 1)]; for (int c = 0; c < 8; c++) { const float* x = X[q[c]].data(); for (int k = 0; k < 10; k++) b[c][k][l] = x[k]; } }
    vf F[8][8], Fz[8][8], Fw[8][8], V, L, W; for (int a = 0; a < 8; a++) for (int c = 0; c <= a; c++) { vf t = S1(0), u = S1(0); for (int k = 0; k < 10; k++) (k % 5 < 3 ? t : u) += *(vf*)b[a][k] * *(vf*)b[c][k]; Fz[a][c] = Fz[c][a] = t; Fw[a][c] = Fw[c][a] = u; F[a][c] = F[c][a] = t + u; }
    if (vmode == 0) { vsplit(*tab, Fz, Fw, CZ, CW, V); if (lmode) fits(F, W, L); else L = S1(0); } else fits(F, V, L);
    if (lmode == 0) L = S1(0); V *= S1(S_); L = mn(L * S1(SL_), S1(4.f)); for (int l = 0; l < 16 && s + l < n; l++) { qV[s + l] = V[l] > 0 || vmode ? std::min(V[l], 1e6f) : 1e6f; /* direct formula: a cube energy is positive, so rounding errors of nearly degenerate cubes are rejected */ qL[s + l] = L[l]; } } }
static const double kap[2] = {15, 80}; static double lzk[2];
static double dens(const float* a, const float* b) { if (orb) return 1; double c = 0; for (int i = 0; i < 10; i++) c += a[i] * b[i]; return .5 + .25 * exp(kap[0] * c - lzk[0]) + .25 * exp(kap[1] * c - lzk[1]); }
static void vmf(const float* m, double k, float* x) { float v[10]; double b = (-2 * k + sqrt(4 * k * k + 81)) / 9, x0 = (1 - b) / (1 + b), c = k * x0 + 9 * log(1 - x0 * x0), w; static std::gamma_distribution<double> Ga(4.5, 1.); while (true) { double p = Ga(g), q = Ga(g), z = p / (p + q); w = (1 - (1 + b) * z) / (1 - (1 - b) * z); if (k * w + 9 * log(1 - x0 * w) - c >= log(U(g))) break; } double p = 0, s = 0; for (int i = 0; i < 10; i++) { v[i] = G(g); p += v[i] * m[i]; } for (int i = 0; i < 10; i++) { v[i] -= p * m[i]; s += v[i] * v[i]; } s = sqrt((1 - w * w) / s); for (int i = 0; i < 10; i++) x[i] = w * m[i] + s * v[i]; nrm(x); }

// does a common weak direction lower the colour energy of a cube? independent rotors, random colour part, weak part in the exact resetting state on S^3 with lean m: density 1/(b-c)^2, b=(1+m^2)/(2m)
int main(int argc, char** argv) { long n = atol(argv[1]); g.seed(atol(argv[2])); orb = 1; vmode = 0; lmode = 1; S_ = 1; SL_ = 1; Tab T("tables.bin"); tab = &T; int K = 4000;
  for (double m : {0., .1, .2, .3, .4, .5, .6, .7, .8, .9}) { std::vector<double> cdf(K + 1, 0.); double b = m > 0 ? (1 + m * m) / (2 * m) : 1e9; for (int k = 0; k < K; k++) { double th = M_PI * (k + .5) / K, c = cos(th); cdf[k + 1] = cdf[k] + sin(th) * sin(th) / ((b - c) * (b - c)); }
    double S[3] = {}, Q[3] = {}, lean = 0; long tot = 0;
    for (long r = 0; r < n; r += 160) { q_.clear(); X.clear(); freeId.clear(); for (int c = 0; c < 160; c++) { std::array<int, 8> a; for (int o = 0; o < 8; o++) { int id = newId(); float* x = X[id].data(); uni(x); double u = U(g) * cdf[K]; int k = std::upper_bound(cdf.begin(), cdf.end(), u) - cdf.begin() - 1; double th = M_PI * (k + (u - cdf[k]) / (cdf[k + 1] - cdf[k])) / K, cc = cos(th), ss = sin(th); double v[3], p = 0; for (double& y : v) { y = G(g); p += y * y; } p = ss / sqrt(p); double R = sqrt(.4); x[3] = R * cc; x[4] = R * p * v[0]; x[8] = R * p * v[1]; x[9] = R * p * v[2]; lean += cc; a[o] = id; } q_.push_back(a); }
      std::vector<float> vz, vw; CZ = 1; CW = 0; evalAll(); vz = qV; CZ = 0; CW = 1; evalAll(); vw = qV; for (int c = 0; c < 160; c++) { double y[3] = {vz[c], vw[c], qL[c]}; for (int k = 0; k < 3; k++) { S[k] += y[k]; Q[k] += y[k] * y[k]; } } tot += 160; }
    printf("m %.1f (%.3f)", m, lean / tot / 8); const char* nm[3] = {"colour/c_z", "weak/c_w", "loss"}; for (int k = 0; k < 3; k++) { double a = S[k] / tot; printf("  %s %.5f(%.5f)", nm[k], a, sqrt((Q[k] / tot - a * a) / tot)); } printf("\n"); fflush(stdout); } }
