// averages of V_C over product states; classical minimum of sum V_C on a periodic L^3 lattice
#include "cube_energy.hpp"
#include <omp.h>
#include <random>
#include <algorithm>
#include <cstring>
struct Rng { std::mt19937_64 g; std::normal_distribution<float> n{0, 1}; std::uniform_real_distribution<double> u{0, 1}; Rng(uint64_t s) : g(s) {} };
static void unit(Rng& r, float* x, int d = 10) { float s = 0; for (int i = 0; i < d; i++) { x[i] = r.n(r.g); s += x[i] * x[i]; } s = 1 / sqrtf(s); for (int i = 0; i < d; i++) x[i] *= s; }
int main(int argc, char** argv) { Tab t("tables.bin"); std::string mode = argv[1]; omp_set_num_threads(14);
  if (mode == "prod") { long N = atol(argv[2]);                                         // argv: prod N then pairs type kappa ; psi^2 ~ exp(kappa c)
    for (int a = 3; a + 1 < argc; a += 2) { int type = atoi(argv[a]); double kap = atof(argv[a + 1]); const int M = 20001; std::vector<double> cdf(M); double z = 0, m1 = 0, z0 = 0, zh = 0;
      for (int i = 0; i < M; i++) { double c = -1 + 2. * i / (M - 1), w = pow(1 - c * c, 3.5), e = exp(kap * (c - 1)); z += w * e; m1 += w * e * c; z0 += w; zh += w * exp(.5 * kap * (c - 1)); cdf[i] = z; }
      double ov = zh * zh / (z * z0); std::vector<double> sum(14 * 8, 0); std::vector<long> cnt(14, 0);
#pragma omp parallel
      { int id = omp_get_thread_num(); Rng r(1000 * a + id + 77); double* S = &sum[id * 8]; vf F[8][8], V; float X[8][10][16];
        for (long b = 0; b < N / 16 / 14; b++) { for (int l = 0; l < 16; l++) for (int c = 0; c < 8; c++) { float x[10]; if (type == 0) unit(r, x); else { double u = r.u(r.g) * z; int i = std::lower_bound(cdf.begin(), cdf.end(), u) - cdf.begin(); float co = -1 + 2. * i / (M - 1), si = sqrtf(std::max(0.f, 1 - co * co)), y[9]; unit(r, y, 9); int ax = type == 1 ? 0 : c; for (int k = 0, j = 0; k < 10; k++) x[k] = k == ax ? co : si * y[j++]; } for (int k = 0; k < 10; k++) X[c][k][l] = x[k]; }
          for (int c = 0; c < 8; c++) for (int d = 0; d < 8; d++) { vf s = S1(0); for (int k = 0; k < 10; k++) { vf x, y; memcpy(&x, X[c][k], 64); memcpy(&y, X[d][k], 64); s += x * y; } F[c][d] = s; }
          vbar(t, F, V); for (int l = 0; l < 16; l++) { double v = V[l]; S[0] += v; S[1] += std::min(v, 1.); S[2] += std::min(v, 3.); S[3] += v > 1; } cnt[id] += 16; } }
      double s[4] = {}, e = 0; long n = 0; for (int i = 0; i < 14; i++) { for (int j = 0; j < 4; j++) s[j] += sum[i * 8 + j]; n += cnt[i]; e += pow(sum[i * 8] / cnt[i], 2); } double m = s[0] / n; e = sqrt(std::max(0., e / 14 - m * m) / 13);
      printf("type %d kappa %5.1f  <c>=%.3f  overlap^2=%.4f  <V>=%.4f(%.4f) <min(V,1)>=%.4f <min(V,3)>=%.4f P(V>1)=%.4f\n", type, kap, m1 / z, ov, m, e, s[1] / n, s[2] / n, s[3] / n); } }
  else { int L = atoi(argv[2]); double secs = atof(argv[3]); int N = L * L * L;                // classical minimum from 14 starts
    std::vector<double> best(14); std::vector<std::vector<float>> sol(14);
#pragma omp parallel
    { int id = omp_get_thread_num(); Rng r(id + 5); std::vector<float> X(N * 10); for (int i = 0; i < N; i++) { unit(r, &X[i * 10]); if (id >= 5 && id < 10) { int s = (i % L % 2) + 2 * (i / L % L % 2) + 4 * (i / L / L % 2); X[i * 10 + s] += 6; } if (id >= 10) X[i * 10] += 6; float q = 0; for (int k = 0; k < 10; k++) q += X[i * 10 + k] * X[i * 10 + k]; for (int k = 0; k < 10; k++) X[i * 10 + k] /= sqrtf(q); }
      auto site = [&](int x, int y, int z) { return ((x + L) % L) + L * (((y + L) % L) + L * ((z + L) % L)); };
      auto local = [&](int i, const float* a, const float* b, double* out) { vf F[8][8], V; int x = i % L, y = i / L % L, z = i / L / L; for (int o = 0; o < 8; o++) { const float* c[8]; int me = 0; for (int k = 0; k < 8; k++) { int d0 = (k >> 2) & 1, d1 = (k >> 1) & 1, d2 = k & 1, o0 = (o >> 2) & 1, o1 = (o >> 1) & 1, o2 = o & 1; int j = site(x + d0 - o0, y + d1 - o1, z + d2 - o2); c[k] = &X[j * 10]; if (k == o) me = k; }
          for (int w = 0; w < 2; w++) { c[me] = w ? b : a; for (int k = 0; k < 8; k++) for (int l = 0; l < 8; l++) { float s = 0; for (int q = 0; q < 10; q++) s += c[k][q] * c[l][q]; F[k][l][2 * o + w] = s; } } } vbar(t, F, V); out[0] = out[1] = 0; for (int o = 0; o < 8; o++) { out[0] += V[2 * o]; out[1] += V[2 * o + 1]; } };
      double t0 = omp_get_wtime(), step = .3; long acc = 0, tot = 0; while (omp_get_wtime() - t0 < secs) { double T = 1e-2 * pow(1e-5, (omp_get_wtime() - t0) / secs); for (int i = 0; i < N; i++) { float y[10], q = 0; for (int k = 0; k < 10; k++) { y[k] = X[i * 10 + k] + step * r.n(r.g) / 3; q += y[k] * y[k]; } q = 1 / sqrtf(q); for (int k = 0; k < 10; k++) y[k] *= q; double o[2]; local(i, &X[i * 10], y, o); tot++; if (o[1] < o[0] || r.u(r.g) < exp((o[0] - o[1]) / T)) { memcpy(&X[i * 10], y, 40); acc++; } } if (tot >= 20 * N) { double a = double(acc) / tot; step *= a > .4 ? 1.15 : a < .25 ? .85 : 1; step = std::min(step, 1.); acc = tot = 0; } }
      double E = 0; for (int i = 0; i < N; i++) { double o[2]; local(i, &X[i * 10], &X[i * 10], o); E += o[0]; } best[id] = E / 8 / N; sol[id] = X; }
    printf("L=%d classical minimum of V per node, 5 random, 5 eight-direction, 4 aligned starts:", L); for (double b : best) printf(" %.4f", b); printf("\n"); int b = std::min_element(best.begin(), best.end()) - best.begin(); FILE* h = fopen("data/frozen_lattice.bin", "wb"); fwrite(sol[b].data(), 4, N * 10, h); fclose(h);
    double m[3] = {}, n[3] = {}, M[10] = {}; for (int i = 0; i < N; i++) { for (int k = 0; k < 10; k++) M[k] += sol[b][i * 10 + k] / N; for (int d = 1; d < 8; d++) { int j = ((i % L + (d & 1)) % L) + L * (((i / L % L + (d >> 1 & 1)) % L) + L * ((i / L / L + (d >> 2)) % L)); double s = 0; for (int k = 0; k < 10; k++) s += sol[b][i * 10 + k] * sol[b][j * 10 + k]; int w = __builtin_popcount(d) - 1; m[w] += s; n[w]++; } } double q = 0; for (double x : M) q += x * x; printf("best: mean overlap edge %.3f face %.3f body %.3f, |M| = %.3f\n", m[0] / n[0], m[1] / n[1], m[2] / n[2], sqrt(q)); } }
