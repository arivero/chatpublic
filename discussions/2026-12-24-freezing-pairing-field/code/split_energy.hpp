// cube energy for separate groups on the colour (6) and weak (4) components, closed formula averaged over O(6) x O(4), 16 cubes at once
#pragma once
#include "cube_energy.hpp"
static inline void vsplit(const Tab& t, const vf Fz[8][8], const vf Fw[8][8], float cz, float cw, vf& V) {
  static thread_local std::vector<vf> buf; size_t nd = t.d.size(), np = t.p.size(); if (buf.size() < 2 * (nd + np)) buf.resize(2 * (nd + np)); vf *D = buf.data(), *P = D + 2 * nd;
  struct Face { vf J[8][8], p[8], r, ri, q[2][8], tr[2], be[2][8], R[2][8][8]; int n; const int* c; }; static thread_local std::vector<Face> fs(27); static std::vector<char> used; if (used.empty()) { std::vector<char> u(27, 0); for (auto& d : t.d) u[d.k] = 1; for (auto& d : t.p) u[d.k] = u[d.l] = 1; used = u; }
  const float cr[2] = {cz, cw}; const float nr[2] = {6, 4};
  for (int f = 0; f < 27; f++) { if (!used[f]) continue; Face& a = fs[f]; int n = a.n = t.n[f]; const int* c = a.c = t.c[f]; vf A[8][8]; for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) A[i][j] = Fz[c[i]][c[j]] + Fw[c[i]][c[j]];
    if (n == 1) a.J[0][0] = S1(1.f); else if (n == 2) { vf e = S1(1.f) / mx(S1(1.f) - A[0][1] * A[0][1], S1(3e-7f)); a.J[0][0] = a.J[1][1] = e; a.J[0][1] = a.J[1][0] = -e * A[0][1]; } else if (n == 4) inv<4>(A, a.J); else inv<8>(A, a.J);
    vf w[8], s = S1(0); for (int i = 0; i < n; i++) { w[i] = S1(0); for (int j = 0; j < n; j++) w[i] += a.J[i][j]; s += w[i]; } a.r = rt(mx(s, S1(1.f))); a.ri = S1(1.f) / a.r; for (int i = 0; i < n; i++) a.p[i] = w[i] * a.ri;
    for (int r = 0; r < 2; r++) { const vf(*X)[8] = r ? Fw : Fz; vf H[8][8]; for (int i = 0; i < n; i++) for (int e = 0; e < 8; e++) { H[i][e] = S1(0); for (int j = 0; j < n; j++) H[i][e] += a.J[i][j] * X[c[j]][e]; }
      for (int e = 0; e < 8; e++) { a.q[r][e] = S1(0); for (int i = 0; i < n; i++) a.q[r][e] += a.p[i] * X[c[i]][e]; } a.tr[r] = S1(0); for (int i = 0; i < n; i++) { a.tr[r] += H[i][c[i]]; a.be[r][i] = H[i][c[i]]; }
      for (int e = 0; e < 8; e++) for (int g = 0; g <= e; g++) { vf q = X[e][g]; for (int i = 0; i < n; i++) q -= X[e][c[i]] * H[i][g]; a.R[r][e][g] = a.R[r][g][e] = q; } } }
  auto block = [&](const Face& k, const Face& l, bool same, vf M[8][8], vf N[8][8], const int* where) { // where: position of the corners of k inside l
    vf rk = k.r * l.ri; for (int i = 0; i < k.n; i++) for (int j = 0; j < l.n; j++) M[i][j] = N[i][j] = S1(0);
    for (int r = 0; r < 2; r++) { if (cr[r] == 0) continue; const vf(*X)[8] = r ? Fw : Fz; vf cc = S1(cr[r]), pkl = S1(0), pll = S1(0); for (int j = 0; j < l.n; j++) { pkl += k.q[r][l.c[j]] * l.p[j]; pll += l.q[r][l.c[j]] * l.p[j]; }
      vf br[8], b2[8]; for (int j = 0; j < l.n; j++) { vf s = S1(0); for (int e = 0; e < l.n; e++) s += l.q[r][l.c[e]] * l.J[e][j]; br[j] = s - l.p[j] * pll + l.p[j] * rk * pkl; b2[j] = l.be[r][j] - l.p[j] * l.q[r][l.c[j]] + l.p[j] * rk * k.q[r][l.c[j]]; }
      for (int i = 0; i < k.n; i++) { vf s = S1(0); for (int e = 0; e < k.n; e++) s += l.q[r][k.c[e]] * k.J[e][i]; br[where[i]] -= s; b2[where[i]] -= k.be[r][i]; }
      vf nt = S1(nr[r]) - l.tr[r];
      for (int i = 0; i < k.n; i++) { int a = k.c[i]; vf pq = k.p[i] * l.q[r][a]; for (int j = 0; j < l.n; j++) { int b = l.c[j]; vf x = X[a][b], pp = k.p[i] * l.p[j]; M[i][j] += cc * (x * (pp * nt - k.p[i] * br[j]) - pp * l.R[r][a][b] + pq * b2[j] - pp * S1(0)); N[i][j] += cc * (x * pp * pkl - pq * k.q[r][b] * l.p[j]); } for (int e = 0; e < k.n; e++) { int b = k.c[e]; M[i][where[e]] += cc * (k.J[i][e] - k.p[i] * k.p[e]) * (X[a][b] * pkl - l.q[r][a] * k.q[r][b]); } } } (void)same; };
  static thread_local std::vector<int> od, op; if (od.size() != nd) { od.clear(); op.clear(); for (int f = 0; f < 27; f++) for (size_t i = 0; i < nd; i++) if (t.d[i].k == f) od.push_back(i); for (int f = 0; f < 27; f++) for (int g = 0; g < 27; g++) for (size_t i = 0; i < np; i++) if (t.p[i].k == f && t.p[i].l == g) op.push_back(i); }
  int last = -1; vf M[8][8], N[8][8]; int id[8] = {0, 1, 2, 3, 4, 5, 6, 7};
  for (int i : od) { const Diag& d = t.d[i]; const Face& k = fs[d.k]; if (d.k != last) { last = d.k; block(k, k, true, M, N, id); } vf A = S1(0), B = S1(0); for (int a = 0; a < k.n; a++) for (int b = 0; b < k.n; b++) { vf g = S1(d.g[a][b]); A += g * M[a][b]; B += g * N[a][b]; } D[2 * i] = A; D[2 * i + 1] = B; }
  last = -1; for (int i : op) { const Pair& d = t.p[i]; const Face &k = fs[d.k], &l = fs[d.l]; if (d.k * 27 + d.l != last) { last = d.k * 27 + d.l; int wh[8]; for (int a = 0; a < k.n; a++) for (int b = 0; b < l.n; b++) if (l.c[b] == k.c[a]) wh[a] = b; block(k, l, false, M, N, wh); } vf A = S1(0), B = S1(0); for (int a = 0; a < k.n; a++) for (int b = 0; b < l.n; b++) { vf g = S1(d.g[a][b]); A += g * M[a][b]; B += g * N[a][b]; } P[2 * i] = A; P[2 * i + 1] = B; }
  V = S1(0); for (const Pt& y : t.y) { int K = y.K; vf R[4][4], Z2 = S1(0), tt[4], s = S1(0), s2 = S1(0); for (int i = 0; i < K; i++) { Z2 += S1(y.a[i] * y.a[i]); for (int j = i + 1; j < K; j++) { R[i][j] = R[j][i] = fs[y.k[i]].r * fs[y.k[j]].ri; Z2 += S1(2 * y.a[i] * y.a[j]) * R[i][j]; } }
    for (int m = 0; m < K; m++) { tt[m] = S1(0); for (int k = 0; k < m; k++) tt[m] += S1(y.a[k] * y.a[m]) * R[k][m]; for (int k = m + 1; k < K; k++) tt[m] -= S1(y.a[k] * y.a[m]) * R[k][m]; }
    for (int k = 0; k < K; k++) { s += S1(y.a[k] * y.a[k]) * D[2 * y.e[k]]; s2 += tt[k] * tt[k] * D[2 * y.e[k] + 1]; } int o = 0; for (int k = 0; k < K; k++) for (int l = k + 1; l < K; l++, o++) { s += S1(2 * y.a[k] * y.a[l]) * P[2 * y.o[o]]; s2 += S1(2.f) * tt[k] * tt[l] * P[2 * y.o[o] + 1]; } vf z = S1(1.f) / Z2; V += S1(y.w) * z * (s - z * s2); }
  V *= S1(9.f / 2.4f);                                                                   // the tables contain the factor 2.4/9 of SU(5)
}
