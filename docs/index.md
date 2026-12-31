# QScope Documentation

**Version 1.5.0** - Python quantum circuit debugger, multi-engine simulator, Quantum Information, Quantum Chemistry, Topological QEC, NISQ Error Mitigation, QSVT, Tensor Networks, and Quantum Machine Learning

Welcome to the documentation for QScope, a Python library for quantum circuit debugging, performance analysis, topological quantum error correction, tensor-network simulation, quantum machine learning, and modern quantum algorithms.

**GitHub:** [github.com/Raunakg2005/qscope](https://github.com/Raunakg2005/qscope) &nbsp;·&nbsp; **PyPI:** [pypi.org/project/qscope](https://pypi.org/project/qscope/) &nbsp;·&nbsp; **Qiskit Ecosystem:** [qiskit.github.io/ecosystem](https://qiskit.github.io/ecosystem/p/221fc4a6/) &nbsp;·&nbsp; **Install:** `pip install qscope`

## What's New in v1.5.0

Theme: **Quantum Information & Resource Theories** — quantitative state distinguishability, entropy families, coherence, entanglement measures, majorization/LOCC convertibility, and entanglement witnesses, each verified against closed forms and Bell/Werner/product reference states:

- **Quantum State Distances & Fidelity** (`quantum_distances.py`) — trace distance, Uhlmann fidelity, Bures distance & angle, Hilbert-Schmidt distance, Fuchs-van de Graaf bounds, and quantum relative entropy.
- **Quantum Entropies & Correlations** (`quantum_entropies.py`) — von Neumann, Rényi, Tsallis, conditional entropy, quantum mutual information, and pure-state entanglement entropy.
- **Resource Theory of Coherence** (`coherence.py`) — `l1_coherence`, relative entropy of coherence, robustness of coherence, dephasing, and incoherence test.
- **Entanglement Measures** (`entanglement_measures.py`) — Wootters concurrence, entanglement of formation, tangle, and Schmidt coefficients & rank.
- **Majorization & LOCC Convertibility** (`majorization.py`) — majorization partial order, Nielsen's theorem (`nielsen_convertible`), and Schur-concavity entropy bounds.
- **Entanglement Witnesses & Realignment** (`entanglement_witness.py`) — witness expectation, Bell witness, and CCNR/realignment criterion (`realign`, `realignment_norm`, `realignment_criterion`).

See the [Quantum Information & Resource Theories Guide](quantum_information_theory_guide) and the [CHANGELOG](https://github.com/Raunakg2005/qscope/blob/main/CHANGELOG.md).

## What's New in v1.4.0

Theme: **Quantum Chemistry & Electronic Structure** — fermion-to-qubit encodings, molecular Hamiltonians, particle-conserving ansätze, tapering, measurement grouping, RDMs, and excited-state solvers, each verified against exact diagonalization or closed forms:

- **Fermion-to-Qubit Mappings** (`fermion_mappings.py`) — Jordan-Wigner, Parity, and Bravyi-Kitaev encodings, general GF(2) encodings, CAR verification, and Pauli weight metrics.
- **Molecular Hamiltonians, HF & FCI** (`molecular_hamiltonian.py`) — second-quantized Hamiltonians, `fci_energy`, `hartree_fock_energy`, `number_operator`, and `hubbard_dimer_hamiltonian`.
- **Particle-Conserving Ansätze** (`chemistry_ansatze.py`) — Hartree-Fock reference states, Givens rotations, UCCSD operators, and unitarity/particle-number symmetry checks.
- **Reduced Density Matrices** (`rdm.py`) — 1-RDM, 2-RDM, energy reconstruction from RDMs, and natural-orbital occupations.
- **Z2 Qubit Tapering** (`qubit_tapering.py`) — GF(2) symmetry discovery, sector projection, and spectrum-preserving qubit tapering.
- **Measurement Grouping & Pauli Decomposition** (`measurement_grouping.py`, `pauli_hamiltonian.py`) — QWC and general commuting partitions with shot-reduction metrics.
- **Excited-State Solvers** (`excited_states.py`) — folded-spectrum targeting, Rayleigh-Ritz subspace energies, SSVQE cost, and variational deflation.

See the [Quantum Chemistry Guide](quantum_chemistry_guide) and the [CHANGELOG](https://github.com/Raunakg2005/qscope/blob/main/CHANGELOG.md).

## What's New in v1.3.0

Theme: **Topological QEC & Scalable Decoders** — fault-tolerant topological codes and minimum-weight decoding:

- **Toric Code & MWPM Decoder** (`toric_code.py`) — 2 logical qubits on an `L × L` torus with syndrome extraction, X/Z decoders, and Minimum-Weight Perfect Matching (MWPM).
- **Surface Code & Color Code** (`surface_code.py`, `color_code.py`) — planar surface codes and topological color codes with logical operators.
- **CSS & Hypergraph Product Codes** (`css_code.py`) — general CSS code construction, hypergraph product codes, and combined CSS single-qubit Pauli decoder.

## What's New in v1.2.0

Theme: **Hardware Realism & Error Mitigation** — the NISQ capstone that completes the v0.8 → v1.2 roadmap. The full toolbox for getting signal out of noisy hardware, with each technique verified to recover the noise-free expectation on the density-matrix engine:

- **Zero-Noise Extrapolation (ZNE)** (`zero_noise_extrapolation`, `richardson_extrapolate`, `polynomial_extrapolate`, `exponential_extrapolate`, `adaptive_extrapolate`) — amplify the noise, measure at several scales and extrapolate back to zero, with Richardson, least-squares polynomial, exponential and automatic model selection.
- **Unitary Folding** (`fold_global`, `fold_gate_sequence`, `noise_scale_factor`, `folded_channel_expectation`) — global and local gate folding (`U → U (U†U)^k`) to scale noise by any factor.
- **Readout Error Mitigation** (`assignment_matrix`, `mitigate_readout`, `mitigate_expectation`, `tensored_assignment_matrix`, `iterative_bayesian_unfolding`, `constrained_readout_mitigate`, `calibrate_assignment_matrix`) — undo measurement bit-flips by assignment-matrix inversion, Bayesian unfolding or constrained least squares, with calibration from data.
- **Probabilistic Error Cancellation (PEC)** (`invert_pauli_channel`, `pec_mitigate`, `pec_sampling_overhead`, `channel_ptm`, `invert_channel_ptm`, `pec_mitigate_ptm`) — cancel a noise channel with a quasi-probability inverse, including its sampling cost `γ` and a general Pauli-transfer-matrix route.
- **Virtual Distillation** (`virtual_distillation`, `distillation_report`) — purification by `Tr(O ρ^m)/Tr(ρ^m)`, converging to the intended pure state without error correction.
- **Symmetry Verification** (`symmetry_project`, `symmetry_verified_expectation`) — post-select onto the correct symmetry sector (parity, stabilizers) to discard errors for free.
- **Pauli Twirling** (`pauli_twirl`, `coherent_error_kraus`) — turn coherent over-rotations into stochastic Pauli noise with the same average fidelity.
- **Clifford Data Regression (CDR)** (`cdr_mitigate`, `fit_cdr_model`) — learn the noise correction from classically simulable near-Clifford training circuits.
- **Dynamical Decoupling** (`cpmg_sequence`, `xy4_sequence`, `udd_sequence`, `switching_function_moments`, `dd_coherence`) — CPMG, XY4 and Uhrig pulse sequences with a filter-function coherence model.

See [Error mitigation II](error_mitigation_advanced_guide), the [Quantum Algorithms Guide](quantum_algorithms_guide), and the [CHANGELOG](https://github.com/Raunakg2005/qscope/blob/main/CHANGELOG.md).

## What's New in v1.1.0

Theme: **Quantum Singular Value Transformation (QSVT) & Modern Algorithm Primitives** — the unifying framework behind modern quantum algorithms, verified at every level:

- **Quantum Signal Processing (QSP)** (`qsp_unitary`, `qsp_response`, `chebyshev_via_qsp`, `signal_operator`) — one-qubit signal transformation engine producing designable polynomials via interleaved signal and phase rotations. Zero phases recover Chebyshev polynomials $T_d(x)$ to machine precision.
- **Block Encoding & Qubitization** (`block_encode`, `qubitization_walk`, `chebyshev_of_matrix`) — embedding arbitrary non-unitary Hermitian matrices into unitaries ($\langle 0|U|0\rangle = A$), with the qubitization walk generating matrix Chebyshev polynomials $T_d(A) = \langle 0|W^d|0\rangle$.
- **Linear Combination of Unitaries (LCU)** (`lcu_block_encoding`, `lcu_matrix`) — exact PREPARE and SELECT state preparation for Pauli expansions and Hamiltonians ($H = \sum \alpha_k U_k$).
- **Quantum Singular Value Transformation (QSVT)** (`qsvt_transform`, `qsvt_scalar_response`) — the grand unification paradigm, applying polynomial matrix functions eigenvalue-by-eigenvalue ($P(A) = \sum_i P(\lambda_i)|v_i\rangle\langle v_i|$).
- **Quantum Linear Systems via QSVT** (`solve_linear_system_qsvt`, `matrix_inverse_qsvt`) — optimal polynomial inversion solving $A x = b$ without phase estimation, matching exact classical solutions.
- **Matrix Functions & Hamiltonian Simulation** (`matrix_function_chebyshev`, `hamiltonian_simulation_qsvt`, `matrix_exp_qsvt`, `matrix_log_qsvt`, `matrix_sqrt_qsvt`) — smooth matrix functions and real-time unitary evolution $e^{-i H t}$ with geometric Chebyshev convergence.
- **Spectral Filtering & Projectors** (`spectral_projector_qsvt`, `ground_state_projector_qsvt`, `bandpass_filter_qsvt`, `pseudo_inverse_qsvt`) — ground-state projection, sign functions, and regularized inverses.
- **Kernel Polynomial Method (KPM) & Spectral Estimation** (`spectral_moments`, `density_of_states_kpm`, `eigenvalue_count_in_interval`, `trace_of_function`) — Jackson-damped Chebyshev moment estimation of density of states and eigenvalue counting without full diagonalization.
- **Amplitude Amplification as QSVT** (`amplitude_amplification_qsvt`) — generalized Grover search unified under odd Chebyshev polynomials.

See the [QSVT Guide](qsvt_guide) and the [CHANGELOG](https://github.com/Raunakg2005/qscope/blob/main/CHANGELOG.md).

## What's New in v1.0.0

Scale & tensor networks — **breaking the exponential state-vector wall**:

- **Matrix Product State Simulator (`MPS`)** — `O(n·χ²)` memory instead of `2ⁿ`. Represents large, lightly-entangled quantum systems (e.g. **100-qubit GHZ states**, area-law ground states) with exact single-qubit gates, SVD-truncated two-qubit gates, and long-range connectivity via SWAP networks.
- **Matrix Product Operators (`MPO`)** — compact tensor chains for TFIM (`tfim_mpo`) and Heisenberg (`heisenberg_mpo`) models; evaluate `<ψ|H|ψ>` in `O(n·χ²·D²)` time without dense matrices.
- **TEBD Real-Time Dynamics** (`tebd_tfim`, `tebd_magnetization`) — Trotterized time evolution on the MPS engine with automatic SVD bond truncation.
- **Imaginary-Time DMRG-Style Ground States** (`imaginary_tebd_ground_state`) — cool MPS into true ground states on 24+ qubit chains unreachable by dense diagonalizers.
- **Arbitrary Pauli & Energy Readout** — `MPS.expectation_pauli` and `MPS.energy` evaluate arbitrary Pauli strings and Hamiltonians by tensor contraction.
- **Born-Rule Measurement Sampling** (`MPS.sample`) — sequential conditional sampling with precomputed environments, drawing shots directly from the MPS.
- **Circuit-to-MPS Converter** (`MPS.from_circuit`) — execute `QuantumCircuit` instances directly on the tensor-network engine.

See the [Matrix Product States Guide](mps_guide) and the
[CHANGELOG](https://github.com/Raunakg2005/qscope/blob/main/CHANGELOG.md) for the full list.

## What's New in v0.9.1

Correctness patch: `DepolarizingNoise.get_kraus_operators()` now implements the same
channel as `apply()` and the class docstring (the Pauli-error convention
`ρ → (1−p)ρ + (p/3)(XρX + YρY + ZρZ)`). The old `√(p/4)` weighting made
`StochasticNoiseSampler`'s sampled depolarizing noise `4/3×` too strong for a given `p`;
trace preservation is unchanged. See the
[CHANGELOG](https://github.com/Raunakg2005/qscope/blob/main/CHANGELOG.md).

## What's New in v0.9.0

Quantum chemistry, many-body physics & advanced simulation: fermionic systems
(Jordan-Wigner, Fermi-Hubbard, the Kitaev chain), ground/excited-state solvers
(chemistry-via-VQE, imaginary-time cooling, Krylov/Lanczos, adiabatic evolution),
finite-temperature physics (Gibbs states & thermodynamics), quantum dynamics (Trotter
error scaling, Loschmidt echo & DQPTs, OTOC scrambling, entanglement growth), quantum
chaos (level statistics), metrology (spin squeezing, mixed-state QFI), and the modern
measurement/tensor-network toolkit (classical shadows, Schmidt decomposition & the area
law). Open systems, noise, and fault tolerance shipped in v0.8.0.

See the [Algorithms guide](quantum_algorithms_guide) and the
[CHANGELOG](https://github.com/Raunakg2005/qscope/blob/main/CHANGELOG.md)
for the full list.

## What's New in v0.6.1

- **Faster simulator** - gate application is O(2ⁿ) per gate (was O(4ⁿ)), plus
  optional **GPU state-vector simulation** (`get_statevector(use_gpu=True)`).
- **Genuinely quantum QML** - the quantum kernel/QSVM, hybrid PyTorch/TensorFlow
  layers, Quantum GAN, Quantum RL, and error mitigation (PEC, CDR, QNG, ZNE) are
  now real circuit-based implementations with real gradients (each verified).
- **Robust imports** - a broken optional dependency no longer breaks
  `import qscope`.

See the [CHANGELOG](https://github.com/Raunakg2005/qscope/blob/main/CHANGELOG.md) for the full list.

## Features

- 🐛 Step-through debugging
- 🔍 State inspection
- 📊 Circuit profiling
- 🚀 GPU-accelerated state-vector simulation (CuPy)
- 🔗 Qiskit / PennyLane / Cirq integration
- 🧠 Quantum Machine Learning (QNN, AutoML, quantum kernels, hybrid models)
- ⚗️ VQE for molecular chemistry
- 🎯 QAOA for optimization (with a MaxCut solver)
- 📚 Quantum algorithms library (Shor, Grover, QPE, HHL, QEC, Trotter, ...)
- 🧮 Clifford / stabilizer simulator (hundreds of qubits)

## Quick Start

### Installation

```bash
pip install qscope
```

### Basic Debugging

```python
from qscope import QuantumCircuit, QuantumDebugger

# Create a Bell state
qc = QuantumCircuit(2)
qc.h(0)
qc.cnot(0, 1)

# Debug step-by-step
debugger = QuantumDebugger(qc)
debugger.step()
print(debugger.get_current_state())
```

### Quantum Machine Learning

```python
from qscope.qml import VQE, h2_hamiltonian, hardware_efficient_ansatz

# VQE for H2 molecule
H = h2_hamiltonian()
vqe = VQE(H, hardware_efficient_ansatz, num_qubits=2)
result = vqe.run(initial_params)
print(f"Ground state: {result['ground_state_energy']:.6f} Hartree")
```

### GPU-Accelerated Simulation

```python
from qscope import QuantumCircuit

qc = QuantumCircuit(20)
for q in range(20):
    qc.h(q)
for q in range(19):
    qc.cnot(q, q + 1)

# Run the whole circuit on the GPU (requires CuPy + a CUDA GPU).
# precision='single' (complex64) is dramatically faster on consumer GPUs;
# 'double' (complex128, default) is bit-identical to the CPU result.
state = qc.get_statevector(use_gpu=True, precision="single")
```

## Contents

```{toctree}
:maxdepth: 2
:caption: User Guide

quickstart
examples
```

```{toctree}
:maxdepth: 2
:caption: Algorithms & Advanced QML

algorithms_overview
quantum_algorithms_guide
quantum_chemistry_guide
quantum_information_theory_guide
qsvt_guide
advanced_qml_guide
quantum_rl_guide
advanced_algorithms_guide
stabilizer_guide
density_matrix_guide
qec_noise_guide
mps_guide
```

```{toctree}
:maxdepth: 2
:caption: Quantum Machine Learning

qnn_guide
hybrid_models_guide
quantum_kernels_guide
ansatz_guide
optimizers_guide
dataset_guide
hamiltonians_guide
transfer_learning_guide
```

```{toctree}
:maxdepth: 2
:caption: Error Mitigation & Noise

error_mitigation_guide
zne_guide
error_mitigation_advanced_guide
hardware_profiles
```

```{toctree}
:maxdepth: 2
:caption: Hardware & Performance

gpu_guide
hardware_backends_guide
circuit_optimization_guide
```

```{toctree}
:maxdepth: 2
:caption: API Reference

modules
algorithms_api
api
api_reference
qml_api
```

## Indices and tables

* {ref}`genindex`
* {ref}`modindex`
* {ref}`search`
