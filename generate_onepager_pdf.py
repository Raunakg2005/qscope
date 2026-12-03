import os
import fitz
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    HRFlowable,
)
from reportlab.lib.styles import ParagraphStyle

def generate_quantum_debugger_onepager():
    pdf_path = "QuantumDebugger_Overview.pdf"
    png_path = "QuantumDebugger_Overview.png"

    # A4 Page: 595.27 x 841.89 points
    # Printable area: margins 22pt horizontal, 15pt top, 14pt bottom -> Height: 812.89pt
    doc = SimpleDocTemplate(
        pdf_path,
        pagesize=A4,
        leftMargin=22,
        rightMargin=22,
        topMargin=15,
        bottomMargin=14,
    )

    # -------------------------------------------------------------
    # PURE MONOCHROME TYPOGRAPHY (Academic / Technical Spec Sheet)
    # -------------------------------------------------------------
    style_main_title = ParagraphStyle(
        "MainTitle",
        fontName="Helvetica-Bold",
        fontSize=14.5,
        leading=16.5,
        textColor=colors.black,
    )
    style_subtitle = ParagraphStyle(
        "SubTitle",
        fontName="Helvetica-Bold",
        fontSize=8.5,
        leading=10.5,
        textColor=colors.HexColor("#1A1A1A"),
    )
    style_author_meta = ParagraphStyle(
        "AuthorMeta",
        fontName="Helvetica",
        fontSize=7.0,
        leading=9.2,
        textColor=colors.HexColor("#333333"),
    )
    style_header_links = ParagraphStyle(
        "HeaderLinks",
        fontName="Helvetica",
        fontSize=7.0,
        leading=9.2,
        alignment=2, # Right aligned
        textColor=colors.black,
    )

    # Metrics Bar
    style_stat_num = ParagraphStyle(
        "StatNum",
        fontName="Helvetica-Bold",
        fontSize=9.2,
        leading=11.2,
        alignment=1, # Centered
        textColor=colors.black,
    )
    style_stat_lbl = ParagraphStyle(
        "StatLbl",
        fontName="Helvetica",
        fontSize=6.4,
        leading=8.0,
        alignment=1, # Centered
        textColor=colors.HexColor("#444444"),
    )

    # Section Headers
    style_sec_header = ParagraphStyle(
        "SecHeader",
        fontName="Helvetica-Bold",
        fontSize=8.6,
        leading=10.6,
        textColor=colors.black,
    )

    # Body Item Text - Calibrated for full page height & maximum readability
    style_body_text = ParagraphStyle(
        "BodyText",
        fontName="Helvetica",
        fontSize=7.4,
        leading=9.5,
        textColor=colors.HexColor("#111111"),
    )

    # Code Snippet Text
    style_code = ParagraphStyle(
        "CodeText",
        fontName="Courier",
        fontSize=6.8,
        leading=8.8,
        textColor=colors.HexColor("#111111"),
    )

    # Footer
    style_footer_left = ParagraphStyle(
        "FooterLeft",
        fontName="Helvetica",
        fontSize=6.8,
        leading=8.8,
        textColor=colors.HexColor("#333333"),
    )
    style_footer_right = ParagraphStyle(
        "FooterRight",
        fontName="Helvetica",
        fontSize=6.8,
        leading=8.8,
        alignment=2,
        textColor=colors.HexColor("#333333"),
    )

    story = []

    # -------------------------------------------------------------
    # 1. HEADER BLOCK (No License: MIT, No duplicate links)
    # -------------------------------------------------------------
    linkedin_url = "https://www.linkedin.com/in/raunak-kumar-gupta-7b3503270/"
    supervisor_url = "https://www.linkedin.com/in/dr-vaibhav-vasani-phd-460a4162/"
    pypi_url = "https://pypi.org/project/quantum-debugger/"
    docs_url = "https://quantum-debugger.readthedocs.io/en/latest/"
    github_url = "https://github.com/Raunakg2005/quantum-debugger"

    header_left = [
        Paragraph("QUANTUM DEBUGGER &nbsp;<font size=8.5>| &nbsp;Technical Architecture &amp; Specification</font>", style_main_title),
        Spacer(1, 2),
        Paragraph("<b>Interactive Circuit Debugger, Multi-Engine Quantum Simulator &amp; Unified Algorithms Framework</b>", style_subtitle),
        Spacer(1, 2),
        Paragraph(
            "<b>Author:</b> Raunak Kumar Gupta &nbsp;|&nbsp; <b>Supervisor:</b> Dr. Vaibhav Prakash Vasani"
            "<br/><b>Affiliation:</b> Department of Computer Engineering, K.J. Somaiya School of Engineering, Mumbai, India",
            style_author_meta
        ),
    ]

    header_right = [
        Paragraph("<b>Release:</b> v1.1.0 &nbsp;|&nbsp; <b>Status:</b> Production Ready", style_header_links),
        Paragraph("<b>Runtime:</b> Python 3.9 &ndash; 3.12 (Cross-Platform / GPU CuPy)", style_header_links),
        Paragraph("<b>Verification:</b> 2,468 Tests &nbsp;|&nbsp; 100% CI Automated Pass Rate", style_header_links),
    ]

    header_table = Table([[header_left, header_right]], colWidths=[355, 196])
    header_table.setStyle(TableStyle([
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('LEFTPADDING', (0, 0), (-1, -1), 0),
        ('RIGHTPADDING', (0, 0), (-1, -1), 0),
        ('TOPPADDING', (0, 0), (-1, -1), 0),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 1),
    ]))
    story.append(header_table)
    story.append(Spacer(1, 3))
    story.append(HRFlowable(width="100%", thickness=1.2, color=colors.black, spaceBefore=0, spaceAfter=4))

    # -------------------------------------------------------------
    # 2. KEY ARCHITECTURAL METRICS BAR
    # -------------------------------------------------------------
    metrics_data = [
        [
            [Paragraph("<b>2,468 Tests</b>", style_stat_num), Paragraph("100% Pass Rate<br/>Automated CI Suite", style_stat_lbl)],
            [Paragraph("<b>4 Simulation Engines</b>", style_stat_num), Paragraph("State-Vector, MPS, Tableau,<br/>Density Matrix", style_stat_lbl)],
            [Paragraph("<b>100+ Qubits</b>", style_stat_num), Paragraph("MPS Tensor Networks<br/>O(n&middot;&chi;<sup>2</sup>) Memory Scaling", style_stat_lbl)],
            [Paragraph("<b>Full QSVT Stack</b>", style_stat_num), Paragraph("QSP, LCU, Qubitization<br/>&amp; Linear Systems", style_stat_lbl)],
            [Paragraph("<b>AutoML Engine</b>", style_stat_num), Paragraph("1-Line AutoQNN Neural<br/>Architecture Search", style_stat_lbl)],
            [Paragraph("<b>Hardware &amp; Bridges</b>", style_stat_num), Paragraph("IBM Quantum, AWS Braket,<br/>Qiskit, PennyLane, Cirq", style_stat_lbl)],
        ]
    ]
    metrics_table = Table(metrics_data, colWidths=[91, 92, 92, 92, 92, 92])
    metrics_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor("#FAFAFA")),
        ('BOX', (0, 0), (-1, -1), 0.75, colors.black),
        ('INNERGRID', (0, 0), (-1, -1), 0.5, colors.HexColor("#CCCCCC")),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 3.0),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3.0),
        ('LEFTPADDING', (0, 0), (-1, -1), 2),
        ('RIGHTPADDING', (0, 0), (-1, -1), 2),
    ]))
    story.append(metrics_table)
    story.append(Spacer(1, 5))

    # -------------------------------------------------------------
    # 3. BALANCED TWO-COLUMN BODY MODULES
    # -------------------------------------------------------------
    pad_y = 6.0
    spacer_sec = 6.5
    spacer_item = 3.5

    def make_section(title, items, col_width=272):
        content = [
            Paragraph(f"<b>{title.upper()}</b>", style_sec_header),
            Spacer(1, 1),
            HRFlowable(width="100%", thickness=0.6, color=colors.black, spaceBefore=0, spaceAfter=2.5),
        ]
        for name, desc in items:
            text = f"<b>&bull; {name}:</b> {desc}"
            content.append(Paragraph(text, style_body_text))
            content.append(Spacer(1, spacer_item))
        
        t = Table([[content]], colWidths=[col_width])
        t.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, -1), colors.white),
            ('BOX', (0, 0), (-1, -1), 0.5, colors.HexColor("#999999")),
            ('LEFTPADDING', (0, 0), (-1, -1), 5),
            ('RIGHTPADDING', (0, 0), (-1, -1), 5),
            ('TOPPADDING', (0, 0), (-1, -1), pad_y),
            ('BOTTOMPADDING', (0, 0), (-1, -1), pad_y),
        ]))
        return t

    # SECTION 1: 4 SIMULATION ENGINES (5 items)
    sec1 = make_section(
        "1. Multi-Engine Simulation Core",
        [
            ("State-Vector Simulator", "Exact 2<sup>n</sup> state evolution using tensor contraction (O(2<sup>n</sup>) per gate vs naive O(4<sup>n</sup>)). Optional CuPy GPU acceleration yields 50&ndash;75x speedup at 20&ndash;22 qubits in complex64 with auto Windows CUDA DLL discovery."),
            ("Matrix Product States (MPS - v1.0)", "Breaks the exponential wall with O(n&middot;&chi;<sup>2</sup>) memory. Simulates 100-qubit GHZ states, TFIM and Heisenberg MPO Hamiltonians, SVD bond truncation, and arbitrary connectivity via SWAP-network routing."),
            ("TEBD Dynamics &amp; Ground States", "Time-Evolving Block Decimation for real-time quench dynamics (tebd_magnetization) and DMRG-style imaginary-time cooling (imaginary_tebd_ground_state) on 24&ndash;40 site chains."),
            ("Clifford / Stabilizer Tableau (v0.7)", "Aaronson-Gottesman binary tableau simulator. Executes Clifford circuits, cluster/graph states, and randomized benchmarking over hundreds of qubits in milliseconds."),
            ("Density Matrix Simulator (v0.8)", "Exact open-system master equation evolution. Supports Kraus channels (depolarizing, amplitude/phase damping, thermal relaxation), Lindblad equations, Choi matrices, process fidelities, and CPTP verification."),
        ]
    )

    # SECTION 2: QSVT & MODERN PRIMITIVES (6 items)
    sec2 = make_section(
        "2. Grand Unification via QSVT (v1.1.0)",
        [
            ("Quantum Signal Processing (QSP)", "1-qubit algebraic engine mapping scalar inputs x in [-1, 1] to designable degree-d polynomials P(x) via alternating signal rotations W(x) and Z-phase rotations (&phi;<sub>0</sub>, ..., &phi;<sub>d</sub>)."),
            ("Block Encoding &amp; Qubitization Walk", "Embeds arbitrary non-unitary matrices in unitaries (&lang;0|U|0&rang; = A). Walk operator W = U(2&Pi; &minus; I) exactly realizes matrix Chebyshev polynomials: &lang;0|W<sup>d</sup>|0&rang; = T<sub>d</sub>(A)."),
            ("Linear Combination of Unitaries (LCU)", "Exact PREPARE and SELECT oracles for arbitrary Pauli expansions H = &sum; &alpha;<sub>k</sub> U<sub>k</sub>, yielding exact normalized block encodings without Trotter error."),
            ("Quantum Linear Systems (Ax = b)", "High-precision polynomial inversion approximating 1/x over spectral gap. Matches exact classical solutions to &lt; 1e-5 without costly quantum phase estimation (HHL alternative)."),
            ("Hamiltonian Simulation &amp; Matrix Functions", "Real-time unitary simulation e<sup>-iHt</sup> and matrix functions (cos, sin, exp, log, sqrt, sign, projectors) with proven geometric Chebyshev convergence."),
            ("Kernel Polynomial Method (KPM)", "Computes Jackson-damped Chebyshev moments to reconstruct continuous spectral density of states (DOS) and count eigenvalues within intervals without diagonalization."),
        ]
    )

    # SECTION 3: ALGORITHMS, MANY-BODY & VERIFICATION (5 items)
    sec3 = make_section(
        "3. Algorithms, Many-Body Physics &amp; Protocols",
        [
            ("Oracle Search &amp; Optimization", "Grover unstructured search, Grover boolean 3-SAT constraint solver (grover_solve), and Durr-Hoyer adaptive minimization (grover_minimize)."),
            ("Fourier, Arithmetic &amp; Phase Estimation", "Quantum Fourier Transform (QFT), standard &amp; iterative Kitaev QPE, Shor prime factoring (shor_factor), Draper QFT adders/subtractors, and KAK Cartan decomposition."),
            ("Many-Body Physics &amp; Topologies", "Jordan-Wigner fermion mapping, Fermi-Hubbard lattice model, Kitaev topological chain with Majorana zero modes, Loschmidt echo, DQPT, and OTOC scrambling."),
            ("Nonlocality, Metrology &amp; Shadows", "Bell-CHSH &amp; GHZ-Mermin nonlocality tests, Quantum Fisher Information (QFI), spin squeezing (OAT), and Classical Shadows observable estimation from O(log M) snapshots."),
            ("Quantum Error Correction (QEC) &amp; QKD", "Syndrome extraction and recovery for 5-qubit code, Steane 7-qubit CSS code, Shor 9-qubit code, and BB84 quantum key distribution protocol with eavesdropping detection."),
        ]
    )

    # SECTION 4: QUANTUM MACHINE LEARNING & AUTOML (5 items)
    sec4 = make_section(
        "4. Quantum Machine Learning (QML) &amp; AutoML",
        [
            ("One-Line AutoML (auto_qnn)", "Fully automated quantum machine learning: automatically determines optimal qubit counts, evaluates 8 ansatz architectures, tunes hyperparameters, and refits winning models."),
            ("Hybrid PyTorch &amp; TensorFlow Integration", "QuantumMiddleLayer integrating parameter-shift quantum gradients into classical deep learning backpropagation pipelines."),
            ("Quantum Kernels &amp; QSVM Classifiers", "Computes genuine Hilbert fidelity kernels |&lang;&phi;(x<sub>1</sub>)|&phi;(x<sub>2</sub>)&rang;|<sup>2</sup> and projected density-matrix kernels for SVM classification/regression with guaranteed PSD Gram matrices."),
            ("Variational Chemistry &amp; Optimization", "VQE molecular ground-state solver with hardware-efficient and UCCSD ansätze (H<sub>2</sub>, LiH); QAOA MaxCut combinatorial optimization with 7 classical optimizers (Adam, SPSA, QNG)."),
            ("Transfer Learning &amp; Advanced Paradigms", "PretrainedQNN model zoo with layer freezing for transfer learning; Quantum Generative Adversarial Networks (QGAN) and Quantum Reinforcement Learning (QRL)."),
        ]
    )

    # SECTION 5: DEBUGGING, MITIGATION & HARDWARE (4 items)
    sec5 = make_section(
        "5. Debugging, Mitigation &amp; Hardware Interop",
        [
            ("Interactive Step-Through Debugger", "Gate-by-gate stepping, conditional breakpoints, live statevector inspection, Born probability distribution, Bloch sphere coordinates, and circuit profiler."),
            ("Quantum Error Mitigation Suite", "Unitary folding Zero-Noise Extrapolation (ZNE), Probabilistic Error Cancellation (PEC quasi-probability), and Clifford Data Regression (CDR learning mitigation)."),
            ("Lossless Framework Bridges", "Bidirectional circuit conversions to/from IBM Qiskit, Xanadu PennyLane, and Google Cirq formats with automated transpilation and pass validation."),
            ("Cloud Hardware QPU Deployment", "Native connectivity and direct execution pipelines for real quantum hardware on IBM Quantum (runtime service) and Amazon Braket QPUs."),
        ]
    )

    # SECTION 6: QUICK START (Rich 4-part executable snippet)
    code_text = (
        "<b># 1. Install via PyPI</b><br/>"
        "pip install --upgrade quantum-debugger<br/><br/>"
        "<b># 2. 100-Qubit Tensor Network Simulation (MPS)</b><br/>"
        "from quantum_debugger import MPS, GateLibrary<br/>"
        "mps = MPS.zero_state(100, max_bond=4)<br/>"
        "mps.apply_single(GateLibrary.H, 0)<br/>"
        "for q in range(99): mps.apply_two(GateLibrary.CNOT, q)<br/>"
        "print('100-Qubit GHZ Entropy:', mps.entanglement_entropy(50))<br/><br/>"
        "<b># 3. Quantum Linear Systems via QSVT (Ax = b)</b><br/>"
        "import numpy as np<br/>"
        "from quantum_debugger.algorithms import solve_linear_system_qsvt<br/>"
        "A = np.array([[0.7, 0.1], [0.1, 0.5]], dtype=complex)<br/>"
        "b = np.array([1.0, 2.0], dtype=complex)<br/>"
        "res = solve_linear_system_qsvt(A, b, degree=30)<br/>"
        "print('QSVT Solution:', res['solution'], 'Fidelity:', res['fidelity'])<br/><br/>"
        "<b># 4. One-Line AutoML Quantum Neural Network</b><br/>"
        "from quantum_debugger.qml import auto_qnn<br/>"
        "model = auto_qnn(X_train, y_train, task='classification', max_evals=10)<br/>"
        "print('Winning Ansatz:', model.best_ansatz, 'Val Acc:', model.best_score)"
    )

    sec6_content = [
        Paragraph("<b>6. QUICK START PYTHON SNIPPET</b> &nbsp;<font size=6.5 color='#333333'>[Self-Contained Executable Example]</font>", style_sec_header),
        Spacer(1, 1),
        HRFlowable(width="100%", thickness=0.6, color=colors.black, spaceBefore=0, spaceAfter=2.5),
        Paragraph(code_text, style_code),
    ]
    sec6 = Table([[sec6_content]], colWidths=[272])
    sec6.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor("#F8F9FA")),
        ('BOX', (0, 0), (-1, -1), 0.5, colors.HexColor("#999999")),
        ('LEFTPADDING', (0, 0), (-1, -1), 5),
        ('RIGHTPADDING', (0, 0), (-1, -1), 5),
        ('TOPPADDING', (0, 0), (-1, -1), pad_y),
        ('BOTTOMPADDING', (0, 0), (-1, -1), pad_y),
    ]))

    col_left = [sec1, Spacer(1, spacer_sec), sec2, Spacer(1, spacer_sec), sec3]
    col_right = [sec4, Spacer(1, spacer_sec), sec5, Spacer(1, spacer_sec), sec6]

    main_grid = Table([[col_left, col_right]], colWidths=[274, 274])
    main_grid.setStyle(TableStyle([
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('LEFTPADDING', (0, 0), (-1, -1), 0),
        ('RIGHTPADDING', (0, 0), (-1, -1), 0),
        ('TOPPADDING', (0, 0), (-1, -1), 0),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 0),
    ]))
    story.append(main_grid)
    story.append(Spacer(1, 4))

    # -------------------------------------------------------------
    # 4. FOOTER BLOCK WITH ACTIVE HYPERLINKS (No License: MIT, Clean 2-column)
    # -------------------------------------------------------------
    story.append(HRFlowable(width="100%", thickness=0.8, color=colors.black, spaceBefore=0, spaceAfter=3))
    
    footer_left_content = [
        Paragraph(
            f"<b>Author:</b> Raunak Kumar Gupta &nbsp;&bull;&nbsp; "
            f"<b>LinkedIn:</b> <a href='{linkedin_url}'><font color='#000000'><u>linkedin.com/in/raunak-kumar-gupta-7b3503270</u></font></a>",
            style_footer_left
        ),
        Spacer(1, 1),
        Paragraph(
            f"<b>Supervisor:</b> <a href='{supervisor_url}'><font color='#000000'><u>Dr. Vaibhav Prakash Vasani</u></font></a> "
            f"&nbsp;&bull;&nbsp; Department of Computer Engineering, K.J. Somaiya School of Engineering",
            style_footer_left
        ),
    ]

    footer_right_content = [
        Paragraph(
            f"<b>PyPI:</b> <a href='{pypi_url}'><font color='#000000'><u>pypi.org/project/quantum-debugger</u></font></a> &nbsp;&bull;&nbsp; "
            f"<b>Docs:</b> <a href='{docs_url}'><font color='#000000'><u>quantum-debugger.readthedocs.io</u></font></a>",
            style_footer_right
        ),
        Spacer(1, 1),
        Paragraph(
            f"<b>GitHub:</b> <a href='{github_url}'><font color='#000000'><u>github.com/Raunakg2005/quantum-debugger</u></font></a> &nbsp;&bull;&nbsp; "
            f"<b>Ecosystem:</b> Qiskit &bull; PennyLane &bull; Cirq",
            style_footer_right
        ),
    ]

    footer_table = Table([[footer_left_content, footer_right_content]], colWidths=[295, 256])
    footer_table.setStyle(TableStyle([
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('LEFTPADDING', (0, 0), (-1, -1), 0),
        ('RIGHTPADDING', (0, 0), (-1, -1), 0),
        ('TOPPADDING', (0, 0), (-1, -1), 0),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 0),
    ]))
    story.append(footer_table)

    # Build PDF
    doc.build(story)

    # Verify Page Count and Links
    pdf_doc = fitz.open(pdf_path)
    page_count = len(pdf_doc)
    page = pdf_doc[0]
    links = page.get_links()
    print(f"Generated PDF '{pdf_path}' with {page_count} page(s) and {len(links)} interactive hyperlink(s).")

    # Render PNG preview
    pix = page.get_pixmap(dpi=150)
    pix.save(png_path)
    print(f"Rendered page 0 to '{png_path}'.")
    pdf_doc.close()

    return page_count, len(links)

if __name__ == "__main__":
    generate_quantum_debugger_onepager()
