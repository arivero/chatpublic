// Frozen 27-rotor example and one independent replacement at each vertex.
// Keep the original application of M^*M. Only replace its driver.
#define MIRROR_NO_DRIVER
#include "mirror.cpp"
#undef MIRROR_NO_DRIVER
#include <stdexcept>

double norm2(const P& x) {
    double sum = 0;
    for (int c=0; c<NC; ++c)
        sum += double(x.re[c])*x.re[c] + double(x.im[c])*x.im[c];
    return sum;
}

void inspect(const char* label, int j, V e) {
    field();
    lowest(e, 450, .001);
    V me;
    MM(e, me);
    double lam = dot(e, me).real()/dot(e,e).real();
    axpy(me, e, -lam);
    double residual = sqrt(dot(me, me).real()/dot(e,e).real());
    F left;
    bwd(e.u, left);
    vector<double> prob(X.size(),0);
    for (size_t i=0; i<left.size(); ++i)
        prob[where_[i].first] += norm2(left[i]) + norm2(e.v[i]);
    double total = 0, ipr = 0;
    for (double p : prob) { total += p; ipr += p*p; }
    printf("%s %2d %.8f %.3g %.4f %.4f\n", label, j, sqrt(lam), residual,
           total*total/ipr, *max_element(prob.begin(),prob.end())/total);
    fflush(stdout);
}

int main(int argc, char** argv) {
    if (argc != 2) return 2;
    n=6; s=2; rule="tet"; sphere="S9"; setup(); geometry();
    X.resize(ns*ns*ns);
    FILE* fp = fopen(argv[1],"r");
    if (!fp) return 2;
    for (Vec& x : X) {
        double norm = 0;
        for (double& a : x) { if (fscanf(fp,"%lf",&a)!=1) return 2; norm+=a*a; }
        if (abs(norm-1) > 1e-9) throw runtime_error("unit vector expected");
    }
    fclose(fp);
    auto initial = X;
    rng.seed(317);
    field();
    V e = randv();
    lowest(e, 600, .0005);
    printf("field index sigma_Rayleigh residual_M*M effective_cells largest_cell_share\n");
    inspect("original", -1, e);
    inspect("fresh", -1, randv());
    for (size_t j=0; j<X.size(); ++j) {
        X=initial;
        X[j]=draw();
        inspect("reset", j, e);
    }
    return 0;
}
