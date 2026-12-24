// V_C (direct formula, averaged over O(10), sum over the weighted points of tables.bin) and L_C (printed fit) at g0 = .01 for 16 cubes at once, from the Gram matrix of the eight corners
#pragma once
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <immintrin.h>
typedef float vf __attribute__((vector_size(64)));
static inline vf S1(float a) { return (vf)_mm512_set1_ps(a); }
static inline vf rt(vf a) { return (vf)_mm512_sqrt_ps((__m512)a); }
static inline vf mx(vf a, vf b) { return (vf)_mm512_max_ps((__m512)a, (__m512)b); }
static inline vf mn(vf a, vf b) { return (vf)_mm512_min_ps((__m512)a, (__m512)b); }
struct Diag { int k; float g[8][8]; }; struct Pair { int k, l; float g[8][8], out[8]; }; struct Pt { int K, k[4]; float a[4]; int e[4], o[6]; float w; };
struct Tab { int n[27], c[27][8]; std::vector<Diag> d; std::vector<Pair> p; std::vector<Pt> y;
  Tab(const char* f) { FILE* h = fopen(f, "rb"); if (!h) { perror(f); exit(1); } auto rd = [&](void* q, size_t s) { if (fread(q, s, 1, h) != 1) exit(2); };
    for (int i = 0; i < 27; i++) { rd(&n[i], 4); rd(c[i], 32); } int m[3]; rd(m, 12); d.resize(m[0]); p.resize(m[1]); y.resize(m[2]);
    for (auto& q : d) { rd(&q.k, 4); rd(q.g, 256); } for (auto& q : p) { rd(&q.k, 8); rd(q.g, 256); rd(q.out, 32); } for (auto& q : y) rd(&q, sizeof(Pt)); fclose(h); } };
template <int N> static inline void inv(const vf A[8][8], vf J[8][8]) {                  // symmetric positive N x N, floor on the pivots
  vf L[N][N], Li[N][N];
  for (int i = 0; i < N; i++) for (int j = 0; j <= i; j++) { vf s = A[i][j]; for (int k = 0; k < j; k++) s -= L[i][k] * L[j][k]; if (i == j) L[i][i] = S1(1.f) / rt(mx(s, S1(3e-7f))); else L[i][j] = s * L[j][j]; }
  for (int j = 0; j < N; j++) { Li[j][j] = L[j][j]; for (int i = j + 1; i < N; i++) { vf s = S1(0); for (int k = j; k < i; k++) s -= L[i][k] * Li[k][j]; Li[i][j] = s * L[i][i]; } }
  for (int i = 0; i < N; i++) for (int j = 0; j <= i; j++) { vf s = S1(0); for (int k = i; k < N; k++) s += Li[k][i] * Li[k][j]; J[i][j] = J[j][i] = s; }
}
static const float cV[14] = {18.0833e-3f, 5.26398e-3f, -44.9871e-3f, -7.18949e-3f, 16.0464e-3f, 123.241e-3f, 31.3967e-3f, 52.5536e-3f, .466871e-3f, 4.60928e-3f, .235733e-3f, -3.13632e-3f, -15.0422e-3f, -.391170e-3f};
static const float cL[14] = {23.9079e-5f, -32.9866e-5f, -47.9887e-5f, -14.7059e-5f, 188.407e-5f, 329.348e-5f, 111.616e-5f, 11.7335e-5f, -5.30730e-5f, 9.10288e-5f, 1.24242e-5f, 3.67447e-5f, 10.9902e-5f, -23.4913e-5f};
static inline void fits(const vf F[8][8], vf& V, vf& L) {
  vf m[4], s[4], w = S1(0), A[8][8], J[8][8]; for (int j = 0; j < 4; j++) m[j] = s[j] = S1(0);
  for (int a = 0; a < 8; a++) for (int b = 0; b < a; b++) { int j = __builtin_popcount(a ^ b); m[j] += F[a][b]; s[j] += F[a][b] * F[a][b]; if (j == 1) w += S1(1.02f) / (S1(1.02f) + F[a][b]); }
  for (int a = 0; a < 8; a++) for (int b = 0; b < 8; b++) A[a][b] = F[a][b] + S1(a == b ? .002f : 0.f);
  inv<8>(A, J); vf T = S1(0), t = S1(0), u = S1(0); for (int a = 0; a < 8; a++) { T += J[a][a]; vf r = S1(0); for (int b = 0; b < 8; b++) r += J[a][b]; t += r; u += r * r; }
  vf h = S1(1.f) / t; u = u * h; vf sb = (s[1] + s[2] + s[3]) / S1(28.f);
  vf f[14] = {S1(1.f), m[1] / S1(12.f), m[2] / S1(12.f), m[3] / S1(4.f), s[1] / S1(12.f), s[2] / S1(12.f), s[3] / S1(4.f), w / S1(12.f), T, u, T * rt(T), T * h, u * h, T * sb};
  V = L = S1(0); for (int i = 0; i < 14; i++) { V += S1(cV[i]) * f[i]; L += S1(cL[i]) * f[i]; } V = mx(V, S1(0)); L = mx(L, S1(0));
}
static inline void vbar(const Tab& t, const vf F[8][8], vf& V) {
  static thread_local std::vector<vf> buf; size_t nd = t.d.size(), np = t.p.size(); if (buf.size() < 3 * (nd + np)) buf.resize(3 * (nd + np)); vf *D = buf.data(), *P = D + 3 * nd;
  vf p[27][8], q[27][8], r[27], ri[27], Jl[27][8][8];
  for (int f = 0; f < 27; f++) { int n = t.n[f]; const int* c = t.c[f]; vf A[8][8]; for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) A[i][j] = F[c[i]][c[j]];
    if (n == 1) Jl[f][0][0] = S1(1.f); else if (n == 2) { vf e = S1(1.f) / mx(S1(1.f) - A[0][1] * A[0][1], S1(3e-7f)); Jl[f][0][0] = Jl[f][1][1] = e; Jl[f][0][1] = Jl[f][1][0] = -e * A[0][1]; } else if (n == 4) inv<4>(A, Jl[f]); else inv<8>(A, Jl[f]);
    vf w[8], s = S1(0); for (int i = 0; i < n; i++) { w[i] = S1(0); for (int j = 0; j < n; j++) w[i] += Jl[f][i][j]; s += w[i]; }
    r[f] = rt(mx(s, S1(1.f))); ri[f] = S1(1.f) / r[f]; for (int i = 0; i < n; i++) p[f][i] = w[i] * ri[f];
    for (int a = 0; a < 8; a++) { q[f][a] = S1(0); for (int i = 0; i < n; i++) q[f][a] += p[f][i] * F[c[i]][a]; } for (int i = 0; i < n; i++) q[f][c[i]] = ri[f]; }
  int last = -1; vf ma[8][8], mh[8][8], me[8][8];
  static thread_local std::vector<int> od, op; if (od.size() != nd) { od.clear(); op.clear(); for (int f = 0; f < 27; f++) for (size_t i = 0; i < nd; i++) if (t.d[i].k == f) od.push_back(i); for (int f = 0; f < 27; f++) for (int g = 0; g < 27; g++) for (size_t i = 0; i < np; i++) if (t.p[i].k == f && t.p[i].l == g) op.push_back(i); }
  for (int i : od) { const Diag& d = t.d[i]; int f = d.k, n = t.n[f]; const int* c = t.c[f];
    if (f != last) { last = f; vf r2 = ri[f] * ri[f]; for (int a = 0; a < n; a++) for (int b = 0; b <= a; b++) { vf pp = p[f][a] * p[f][b], Fab = F[c[a]][c[b]]; if (a != b) pp += pp; ma[a][b] = pp * Fab; me[a][b] = pp * r2; mh[a][b] = me[a][b] + S1(a == b ? 1.f : 2.f) * (Fab - r2) * Jl[f][a][b]; } }
    vf A = S1(0), H = S1(0), E = S1(0); for (int a = 0; a < n; a++) for (int b = 0; b <= a; b++) { vf g = S1(d.g[a][b]); A += g * ma[a][b]; H += g * mh[a][b]; E += g * me[a][b]; } D[3 * i] = A; D[3 * i + 1] = H; D[3 * i + 2] = E; }
  last = -1;
  for (int i : op) { const Pair& d = t.p[i]; int k = d.k, l = d.l, n = t.n[k], m = t.n[l]; const int *c = t.c[k], *e = t.c[l];
    if (k * 27 + l != last) { last = k * 27 + l; for (int a = 0; a < n; a++) for (int b = 0; b < m; b++) { vf pp = p[k][a] * p[l][b]; ma[a][b] = pp * F[c[a]][e[b]]; me[a][b] = pp * q[k][e[b]]; mh[a][b] = -pp * ri[l]; } }
    vf A = S1(0), U = S1(0), E = S1(0); for (int a = 0; a < n; a++) { E += S1(d.out[a]) * p[k][a]; for (int b = 0; b < m; b++) { vf g = S1(d.g[a][b]); A += g * ma[a][b]; U += g * me[a][b]; E += g * mh[a][b]; } } P[3 * i] = A; P[3 * i + 1] = U; P[3 * i + 2] = E; }
  V = S1(0);
  for (const Pt& y : t.y) { int K = y.K; vf R[4][4], Z2 = S1(0), tt[4], s = S1(0), s2 = S1(0);
    for (int i = 0; i < K; i++) { Z2 += S1(y.a[i] * y.a[i]); for (int j = i + 1; j < K; j++) { R[i][j] = R[j][i] = r[y.k[i]] * ri[y.k[j]]; Z2 += S1(2 * y.a[i] * y.a[j]) * R[i][j]; } }
    for (int m = 0; m < K; m++) { tt[m] = S1(0); for (int k = 0; k < m; k++) tt[m] += S1(y.a[k] * y.a[m]) * R[k][m]; for (int k = m + 1; k < K; k++) tt[m] -= S1(y.a[k] * y.a[m]) * R[k][m]; }
    for (int k = 0; k < K; k++) { const vf* d = D + 3 * y.e[k]; s += S1(y.a[k] * y.a[k]) * (S1(9 - t.n[y.k[k]]) * d[0] + d[1]); s2 += tt[k] * tt[k] * (d[0] - d[2]); }
    int o = 0; for (int k = 0; k < K; k++) for (int l = k + 1; l < K; l++, o++) { const vf* d = P + 3 * y.o[o]; vf rl = ri[y.k[l]], x = R[k][l]; s += S1(2 * y.a[k] * y.a[l]) * ((S1(10 - t.n[y.k[l]]) - x * x) * d[0] + x * D[3 * y.e[k] + 1] + (d[2] + x * d[1]) * rl); s2 += S1(2.f) * tt[k] * tt[l] * (x * d[0] - d[1] * rl); }
    vf z = S1(1.f) / Z2; V += S1(y.w) * z * (s - z * s2); }
}
