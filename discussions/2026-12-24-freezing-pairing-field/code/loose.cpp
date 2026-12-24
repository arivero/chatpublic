// one rotor in a frozen environment: G1 = < 1/(v1(X) - v1min) > over the sphere, v1 = sum over its 8 cubes at g0=.01. Frozen while rho G1 < (g0/.01)^2
#include "cube_energy.hpp"
#include <omp.h>
#include <random>
#include <cstring>
#include <algorithm>
int main(int argc, char** argv) { Tab t("tables.bin"); omp_set_num_threads(14); int L = 4, N = 64; std::vector<float> A(N * 10), B(N * 10, 0.f); FILE* h = fopen("data/frozen_lattice.bin", "rb"); if (!h || fread(A.data(), 4, N * 10, h) != size_t(N * 10)) return 1; fclose(h);
  for (int i = 0; i < N; i++) B[i * 10 + (i % L % 2) + 2 * (i / L % L % 2) + 4 * (i / L / L % 2)] = 1;
  for (int env = 0; env < 2; env++) { const std::vector<float>& X = env ? B : A;
    auto site = [&](int x, int y, int z) { return ((x + L) % L) + L * (((y + L) % L) + L * ((z + L) % L)); };
    auto v1 = [&](int i, const float* a, const float* b, double* out) { vf F[8][8], V; int x = i % L, y = i / L % L, z = i / L / L; for (int o = 0; o < 8; o++) { const float* c[8]; for (int k = 0; k < 8; k++) c[k] = &X[site(x + ((k >> 2) & 1) - ((o >> 2) & 1), y + ((k >> 1) & 1) - ((o >> 1) & 1), z + (k & 1) - (o & 1)) * 10]; for (int w = 0; w < 2; w++) { c[o] = w ? b : a; for (int k = 0; k < 8; k++) for (int l = 0; l < 8; l++) { float s = 0; for (int q = 0; q < 10; q++) s += c[k][q] * c[l][q]; F[k][l][2 * o + w] = s; } } } vbar(t, F, V); out[0] = out[1] = 0; for (int o = 0; o < 8; o++) { out[0] += V[2 * o]; out[1] += V[2 * o + 1]; } };
    double v0 = 1e9; std::vector<double> g(14, 0), m(14, 0), lo(14, 1e9); long n = 120000;
#pragma omp parallel
    { int id = omp_get_thread_num(); std::mt19937_64 r(id + 3 + 100 * env); std::normal_distribution<float> G; int i = (id * 5) % N; double o[2]; float best[10]; memcpy(best, &X[i * 10], 40); v1(i, best, best, o); double e = o[0]; float st = .1; for (int k = 0; k < 6000; k++) { float y[10], q = 0; for (int j = 0; j < 10; j++) { y[j] = best[j] + st * G(r) / 3; q += y[j] * y[j]; } for (int j = 0; j < 10; j++) y[j] /= sqrtf(q); v1(i, best, y, o); if (o[1] < o[0]) { memcpy(best, y, 40); e = o[1]; } else st = std::max(st * .997f, 1e-3f); }
      lo[id] = e;
      for (long k = 0; k < n / 2; k++) { float a[10], b[10], p = 0, q = 0; for (int j = 0; j < 10; j++) { a[j] = G(r); b[j] = G(r); p += a[j] * a[j]; q += b[j] * b[j]; } for (int j = 0; j < 10; j++) { a[j] /= sqrtf(p); b[j] /= sqrtf(q); } v1(i, a, b, o); g[id] += 1 / std::max(o[0] - e, 1e-4) + 1 / std::max(o[1] - e, 1e-4); m[id] += o[0] + o[1]; } }
    double s = 0, s2 = 0, mm = 0, l = 0; for (int i = 0; i < 14; i++) { s += g[i] / n / 14; s2 += pow(g[i] / n, 2) / 14; mm += m[i] / n / 14; l += lo[i] / 14; } printf("%s environment: v1 minimum %.3f, random average %.3f, G1 = %.3f(%.3f): one rotor stays frozen for g0 > %.4f sqrt(rho/2)\n", env ? "eight-direction" : "aligned (classical minimum)", l, mm, s, sqrt(std::max(0., s2 - s * s) / 13), .01 * sqrt(2 * s)); } }
