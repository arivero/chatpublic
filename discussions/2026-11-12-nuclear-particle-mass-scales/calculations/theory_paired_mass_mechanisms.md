# Algebra for the two paired mechanisms

The executable checks the integer lattice map, the fourth charge direction, the parallelogram and mirror identities, and the small-isospin curvature. It verifies the scalar valley's zero mode and orthogonal mass, the one-loop gauge–Yukawa and quartic reduction conditions, and the common and relative heavy-threshold responses. It prints one success flag for each construction. The identities test the algebra of the proposed models. [Script](theory_paired_mass_mechanisms.py) · [Output](theory_paired_mass_mechanisms_output.txt) · [Physics and outstanding matching conditions](../notes/paired_mass_mechanisms.md)

    python3 -I calculations/theory_paired_mass_mechanisms.py | diff - calculations/theory_paired_mass_mechanisms_output.txt
