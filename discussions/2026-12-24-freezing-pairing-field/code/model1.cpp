// Rotors on S^(NC-1), default ten components; compile with -DNC=4 for S^3. Model I: H = rho sum(1-P) - J sum X.X' on L^3, continuous imaginary time, periodic. Directions integrated out in insertions and deletions of resets.
#include <cstdio>
#ifndef NC
#define NC 10
#endif
#include <cstdlib>
#include <cmath>
#include <vector>
#include <random>
#include <algorithm>
#include <cstring>
#include <array>
#include <chrono>
typedef double V10[NC];
struct Ev { double t; double x[NC]; };
static std::mt19937_64 g; static std::uniform_real_distribution<double> U(0, 1); static std::normal_distribution<double> G; static std::gamma_distribution<double> Ga((NC - 1) / 2., 1.);
static const double NU = NC / 2. - 1, MU = 4 * NU * NU; static double asy(double h) { double u = 1 / (8 * h); return lgamma(NC / 2.) + NU * log(2 / h) + h - .5 * log(2 * M_PI * h) + log(1 - (MU - 1) * u + (MU - 1) * (MU - 9) * u * u / 2 - (MU - 1) * (MU - 9) * (MU - 25) * u * u * u / 6); }
static double lz_exact(double h) { if (h < 1e-6) return 0; if (h > 600) return asy(h); return lgamma(NC / 2.) + NU * log(2 / h) + log(std::cyl_bessel_i(NU, h)); }
static std::vector<double> tab; static const double DH = .02, HM = 120;
static double lz(double h) { if (h >= HM - 1) return asy(h); double q = h / DH; int i = int(q); q -= i; double a = tab[i], b = tab[i + 1], c = i ? tab[i - 1] : tab[1], d = tab[i + 2]; return a + q * (.5 * (b - c) + q * (c - 2.5 * a + 2 * b - .5 * d + q * (.5 * (d - c) + 1.5 * (a - b)))); }
static void vmf(const double* H, double* x) { double k = 0; for (int i = 0; i < NC; i++) k += H[i] * H[i]; k = sqrt(k); double v[NC], s = 0, w; for (int i = 0; i < NC; i++) v[i] = G(g);
  if (k < 1e-9) { for (double q : v) s += q * q; s = sqrt(s); for (int i = 0; i < NC; i++) x[i] = v[i] / s; return; }
  const double Q = NC - 1; double b = Q / (2 * k + sqrt(4 * k * k + Q * Q)), x0 = (1 - b) / (1 + b), c = k * x0 + Q * log(1 - x0 * x0); while (true) { double a1 = Ga(g), a2 = Ga(g), z = a1 / (a1 + a2); w = (1 - (1 + b) * z) / (1 - (1 - b) * z); if (k * w + Q * log(1 - x0 * w) - c >= log(U(g))) break; }
  double p = 0; for (int i = 0; i < NC; i++) p += v[i] * H[i] / k; for (int i = 0; i < NC; i++) { v[i] -= p * H[i] / k; s += v[i] * v[i]; } s = sqrt((1 - w * w) / s); for (int i = 0; i < NC; i++) x[i] = w * H[i] / k + s * v[i]; }
int main(int argc, char** argv) { if (argc < 9) { printf("L rho J beta start sweeps therm seed\n"); return 1; } int L = atoi(argv[1]); double rho = atof(argv[2]), J = atof(argv[3]), beta = atof(argv[4]); int start = atoi(argv[5]), sweeps = atoi(argv[6]), therm = atoi(argv[7]); g.seed(atol(argv[8]));
  tab.resize(int(HM / DH) + 5); for (size_t i = 0; i < tab.size(); i++) tab[i] = lz_exact(i * DH);
  bool two = L == 1; int N = two ? 2 : L * L * L; std::vector<std::vector<Ev>> w(N); std::vector<std::vector<int>> nb(N);
  if (two) { nb[0] = {1}; nb[1] = {0}; } else for (int i = 0; i < N; i++) { int x = i % L, y = i / L % L, z = i / L / L; auto s = [&](int a, int b, int c) { return ((a + L) % L) + L * (((b + L) % L) + L * ((c + L) % L)); }; nb[i] = {s(x + 1, y, z), s(x - 1, y, z), s(x, y + 1, z), s(x, y - 1, z), s(x, y, z + 1), s(x, y, z - 1)}; }
  std::vector<char> none(N, 0); double zero[NC] = {};
  for (int i = 0; i < N; i++) { int n = start ? 0 : std::poisson_distribution<int>(rho * beta)(g); none[i] = n == 0; for (int k = 0; k < std::max(n, 1); k++) { Ev e; e.t = n ? U(g) * beta : 0; if (start) { for (int q = 0; q < NC; q++) e.x[q] = q == 0; } else vmf(zero, e.x); w[i].push_back(e); } std::sort(w[i].begin(), w[i].end(), [](const Ev& a, const Ev& b) { return a.t < b.t; }); }
  auto at = [&](int i, double t) -> const double* { auto& v = w[i]; int k = std::upper_bound(v.begin(), v.end(), t, [](double a, const Ev& e) { return a < e.t; }) - v.begin(); return v[k ? k - 1 : v.size() - 1].x; };
  std::vector<double> T; std::vector<std::array<double, NC>> C, F; std::vector<double> bE, bA, bM, bR; double sE = 0, sA = 0, sM = 0, sR = 0, sF = 0; int cnt = 0, nb_ = std::max(1, (sweeps - therm) / 20);
  auto t0 = std::chrono::steady_clock::now();
  for (int sw = 0; sw < sweeps; sw++) { for (int c = 0; c < N; c++) {
      T.clear(); T.push_back(0); for (int j : nb[c]) if (!none[j]) for (auto& e : w[j]) T.push_back(e.t); std::sort(T.begin(), T.end()); T.erase(std::unique(T.begin(), T.end()), T.end()); size_t m = T.size(); T.push_back(beta); F.assign(m, std::array<double, NC>{}); C.assign(m + 1, std::array<double, NC>{});
      for (int j : nb[c]) { size_t k = 0, q = 0; const double* x = w[j].back().x; for (k = 0; k < m; k++) { while (q < w[j].size() && w[j][q].t <= T[k]) x = w[j][q++].x; for (int d = 0; d < NC; d++) F[k][d] += J * x[d]; } }
      for (size_t k = 0; k < m; k++) for (int d = 0; d < NC; d++) C[k + 1][d] = C[k][d] + F[k][d] * (T[k + 1] - T[k]);
      auto cum = [&](double t, double* o) { size_t k = std::upper_bound(T.begin(), T.begin() + m, t) - T.begin() - 1; for (int d = 0; d < NC; d++) o[d] = C[k][d] + F[k][d] * (t - T[k]); };
      auto seg = [&](double a, double b, double* o) { double p[NC], q[NC]; cum(a, p); if (b <= beta) cum(b, q); else { cum(b - beta, q); for (int d = 0; d < NC; d++) q[d] += C[m][d]; } if (b == beta) for (int d = 0; d < NC; d++) q[d] = C[m][d]; double s = 0; for (int d = 0; d < NC; d++) { o[d] = q[d] - p[d]; s += o[d] * o[d]; } return lz(sqrt(s)); };
      auto& v = w[c]; int ops = 3 + int(1.5 * rho * beta); for (int o = 0; o < ops; o++) { int n = none[c] ? 0 : v.size(); double H[NC], H1[NC], H2[NC];
        if (U(g) < .5) { double t = U(g) * beta; if (n == 0) { if (U(g) < rho * beta) { none[c] = 0; v[0].t = t; seg(t, t + beta, H); vmf(H, v[0].x); } continue; }
          int k = std::upper_bound(v.begin(), v.end(), t, [](double a, const Ev& e) { return a < e.t; }) - v.begin() - 1; if (k < 0) k = n - 1; double a = v[k].t, tt = t < a ? t + beta : t, b = k + 1 < n ? v[k + 1].t : v[0].t + beta; double A = seg(a, tt, H1) + ((tt >= beta) ? seg(tt - beta, b - beta, H2) : seg(tt, b, H2)) - seg(a, b, H); if (log(U(g)) < A + log(rho * beta / (n + 1))) { Ev e; e.t = t; vmf(H1, v[k].x); vmf(H2, e.x); v.insert(std::upper_bound(v.begin(), v.end(), t, [](double a, const Ev& e) { return a < e.t; }), e); } }
        else if (n == 1) { if (U(g) * rho * beta < 1) none[c] = 1; seg(0, beta, H); vmf(H, v[0].x); }
        else if (n > 1) { int k = int(U(g) * n), p = (k + n - 1) % n; double a = v[p].t, t = v[k].t, b = v[(k + 1) % n].t; if (t < a) t += beta; while (b <= t) b += beta; if (n == 2) b = a + beta; double A = seg(a, b, H) - seg(a, t, H1) - ((t >= beta) ? seg(t - beta, b - beta, H2) : seg(t, b, H2)); if (log(U(g)) < A + log(n / (rho * beta))) { vmf(H, v[p].x); v.erase(v.begin() + k); } } }
      int n = none[c] ? 0 : v.size(); for (int k = 0; k < std::max(n, 1); k++) { double H[NC]; double a = v[k].t, b = n <= 1 ? a + beta : (k + 1 < n ? v[k + 1].t : v[0].t + beta); seg(a, b, H); vmf(H, v[k].x); } }
    if (sw >= therm) { double al = 0, M2 = 0; long ev = 0, fr = 0; int nt = 4; for (int k = 0; k < nt; k++) { double t = U(g) * beta, M[NC] = {}; for (int i = 0; i < N; i++) { const double* x = at(i, t); for (int d = 0; d < NC; d++) M[d] += x[d]; for (size_t q = 0; q < nb[i].size(); q += 2) { const double* y = at(nb[i][q], t); for (int d = 0; d < NC; d++) al += x[d] * y[d]; } } for (double q : M) M2 += q * q; } al /= two ? 2 * nt : nt; M2 /= nt; for (int i = 0; i < N; i++) { ev += none[i] ? 0 : w[i].size(); fr += none[i]; }
      int bonds = two ? 1 : 3 * N; double E = (rho * N - ev / beta - J * al) / N; if (two) E *= 2; sE += E; sA += al / bonds; sM += M2 / N / N; sR += ev / beta / N; sF += double(fr) / N; cnt++; if (cnt == nb_) { bE.push_back(sE / cnt); bA.push_back(sA / cnt); bM.push_back(sM / cnt); bR.push_back(sR / cnt); sE = sA = sM = sR = 0; cnt = 0; } } }
  auto av = [](std::vector<double>& b, double& e) { double m = 0, s = 0; for (double x : b) m += x / b.size(); for (double x : b) s += (x - m) * (x - m); e = sqrt(s / b.size() / std::max<size_t>(1, b.size() - 1)); return m; };
  double e1, e2, e3, e4, E = av(bE, e1), A = av(bA, e2), M = av(bM, e3), R = av(bR, e4); printf("L %d rho %g J %.4f beta %g start %d E %.5f %.5f align %.5f %.5f M2 %.5f %.5f rate %.4f %.4f frozen %.3f sec %.0f\n", L, rho, J, beta, start, E, e1, A, e2, M, e3, R, e4, sF / (sweeps - therm), std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count()); }
