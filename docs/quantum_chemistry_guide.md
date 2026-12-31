# Quantum chemistry & electronic structure

Everything needed to map a molecule onto qubits and find its energy: fermion-to-qubit encodings
(Jordan-Wigner, parity, Bravyi-Kitaev), molecular Hamiltonians, Hartree-Fock and full
configuration interaction, chemistry ansätze (UCCSD, Givens rotations), qubit tapering by Z2
symmetries, measurement grouping and Pauli decomposition, excited states, imaginary-time and
Krylov ground-state solvers, and reduced density matrices. Every routine is checked against exact
diagonalization or the canonical anticommutation relations.

All functions live under `qscope.algorithms.<module>`.

## Fermion-to-qubit mappings

The mappings differ in the Pauli weight (locality) of the resulting operators — Bravyi-Kitaev is
logarithmic where Jordan-Wigner is linear.

- `jordan_wigner.jw_annihilation(mode, n_modes)`, `jw_creation(...)`, `jw_number(...)`,
  `anticommutation_error(n_modes)` (checks `{a_i, a_j†} = δ_ij`).
- `fermion_mappings.jordan_wigner_annihilation(j, n)`, `parity_annihilation(...)`,
  `bravyi_kitaev_annihilation(...)`, `pauli_weight(operator)`, `satisfies_car(annihilators)`.

```python
from qscope.algorithms.jordan_wigner import anticommutation_error
from qscope.algorithms.fermion_mappings import (
    pauli_weight,
    jordan_wigner_annihilation,
    bravyi_kitaev_annihilation,
)

anticommutation_error(3)                          # -> 0.0   (CAR satisfied exactly)
pauli_weight(jordan_wigner_annihilation(3, 4))    # -> 4
pauli_weight(bravyi_kitaev_annihilation(3, 4))    # -> 3     (BK is more local)
```

## Molecular Hamiltonians, Hartree-Fock & FCI

- `molecular_hamiltonian.molecular_hamiltonian(one_body, two_body, mapping)`,
  `hartree_fock_energy(one_body, two_body, n_electrons)`,
  `fci_energy(hamiltonian, n_electrons, ...)`, `hubbard_dimer_hamiltonian(t, U)`,
  `number_operator(n, mapping)`.

```python
from qscope.algorithms.molecular_hamiltonian import hubbard_dimer_hamiltonian, fci_energy

H = hubbard_dimer_hamiltonian(t=1.0, U=4.0)
round(fci_energy(H, n_electrons=2), 4)    # -> -0.8284   (matches the exact dimer ground state)
```

## Ansätze, tapering & excited states

- `chemistry_ansatze.hartree_fock_state(...)`, `uccsd_operator(singles, doubles, n)`,
  `givens_rotation(theta, p, q, n)`, `conserves_particle_number(op, n)`.
- `qubit_tapering.z2_symmetry_generators(H)`, `taper_energy(H, label, sign)`,
  `spectrum_is_union_of_sectors(H, label)` — tapering that provably loses nothing.
- `excited_states.excited_spectrum_by_deflation(H, k, beta)`, `ssvqe_cost(...)`,
  `folded_spectrum_operator(H, omega)`, `subspace_energies(H, basis)`.

## Measurement grouping & Pauli decomposition

- `pauli_hamiltonian.decompose(H, atol)`, `pauli_matrix(label)`,
  `qubit_wise_commute(label_a, label_b)`, `symplectic_commute(x1, z1, x2, z2)` — symplectic Pauli
  decomposition utilities underlying tapering and grouping.
- `measurement_grouping.qubit_wise_commuting_groups(H)`, `commuting_groups(H)`,
  `is_valid_grouping(H, groups, qwc=...)`, `measurement_reduction(H)` — partition Hamiltonian
  terms into simultaneously measurable groups to reduce shot overhead.

## Ground-state solvers & reduced density matrices

- `vqe_solver.variational_ground_state(terms, ...)`, `tfim_hamiltonian(n)`,
  `heisenberg_hamiltonian(n)`.
- `imaginary_time.imaginary_time_evolution(hamiltonian, ...)`,
  `krylov.krylov_ground_energy(hamiltonian, dim)`, `krylov_spectrum(...)`.
- `rdm.one_particle_rdm(state)`, `two_particle_rdm(state)`, `natural_orbital_occupations(state)`,
  `energy_from_rdm(rdm1, rdm2, one_body, two_body)`.

## What this is verified against

- Mappings: the exact canonical anticommutation relations and analytic Pauli weights.
- Molecular energies: exact diagonalization (FCI) and the exactly-solvable Hubbard dimer.
- Tapering: the tapered spectrum equals the exact symmetry-sector spectrum.
- Measurement grouping: every group is valid (QWC or commuting), covers all terms, and reduces
  setting count versus naive term-by-term measurement.
- Imaginary-time / Krylov: convergence to the exact ground energy.
