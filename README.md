# Non-Hermitian Edge State Endocytosis

[![arXiv](https://img.shields.io/badge/arXiv-2607.07703v1-b31b1b.svg)](https://arxiv.org/pdf/2607.07703v1)
[![Python](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

Welcome to the implementation of the research paper **"Non-Hermitian Edge State Endocytosis"** by **Si-Yu Yuan, Wen-Tan Xue, Ching Hua Lee**. This repository provides a Python-based simulation and analysis tool to explore the fascinating phenomenon of edge state endocytosis in non-Hermitian systems.

---

## Overview

### Core Idea of the Paper
The paper introduces the concept of **edge state endocytosis**, a novel phenomenon in non-Hermitian systems where edge-localized eigenstates undergo a unique lifecycle as the system size increases:
1. **Initial Formation**: An isolated edge state is visible in a finite open chain.
2. **Ephemeral Bound State in the Continuum (BIC)**: At a critical system size, the edge state merges into the bulk spectrum, forming a transient BIC.
3. **Endocytosis**: As the system size grows further, the edge state is absorbed into the bulk, ceasing to exist as a distinct entity.

This behavior is mathematically explained using the **Widom expansion** of the characteristic determinant, which decomposes contributions from non-Bloch mode subsets. The phenomenon is platform-independent and arises naturally in non-Hermitian systems with specific coupling dynamics.

### Key Contributions
- **Endocytosis Mechanism**: A new class of hidden zeros in the projected Green's function (proj-GF) determinant is identified as the origin of endocytosed states.
- **Predictive Framework**: The paper provides a quantitative method to predict the endocytosis scale and dynamics.
- **Experimental Relevance**: The study highlights how Green's functions can be used to experimentally observe this phenomenon.

---

## How It Works

### Mathematical Framework
The implementation is based on the mathematical formalism described in the paper:
1. **Characteristic Determinant**: The energy dispersion equation is expanded into contributions from non-Bloch mode subsets.
2. **Projected Green's Function (proj-GF)**: The determinant of the proj-GF encodes the lattice truncation effects and system size dependence.
3. **Widom Expansion**: Subleading subsets of the proj-GF determinant reveal hidden zeros responsible for edge state endocytosis.

### Simulation Workflow
The Python script (`implementation.py`) simulates the lifecycle of edge states in non-Hermitian systems:
1. **System Construction**: Define the lattice model and non-Hermitian couplings.
2. **Eigenstate Analysis**: Compute the spectrum and identify edge-localized states.
3. **Endocytosis Dynamics**: Simulate the system size scaling and track the fate of edge states.
4. **Visualization**: Generate plots to illustrate the transition from isolated edge states to endocytosed states.

---

## Installation

### Prerequisites
- Python 3.8 or higher
- Required Python packages:
  - `numpy`
  - `matplotlib`
  - `scipy`

### Setup
1. Clone the repository:
   ```bash
   git clone https://github.com/username/non-hermitian-edge-state-endocytosis.git
   cd non-hermitian-edge-state-endocytosis
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

---

## Usage

### Running the Simulation
The main script `implementation.py` provides a straightforward interface for simulating edge state endocytosis.

#### Example Command
```bash
python implementation.py --model "custom_model" --size 100 --coupling 0.5
```

#### Arguments
- `--model`: Specify the lattice model (e.g., `custom_model`, `default_model`).
- `--size`: Define the system size (number of lattice sites).
- `--coupling`: Set the non-Hermitian coupling strength.

#### Output
- **Plots**: Visualization of the eigenstate spectrum and edge state dynamics.
- **Logs**: Detailed numerical results printed to the console.

### Customization
You can modify the lattice model and parameters directly in the script:
- Edit the `define_model()` function to implement custom Hamiltonians.
- Adjust parameters such as hopping strengths, coupling constants, and boundary conditions.

---

## Example

Here is an example to simulate edge state endocytosis for a default model:

```bash
python implementation.py --model "default_model" --size 200 --coupling 0.3
```

Expected output:
1. A plot showing the eigenstate spectrum as the system size scales.
2. Identification of the critical size where edge state endocytosis occurs.

---

## Results

### Key Observations
- The lifecycle of edge states can be visualized as a function of system size.
- The critical scale for endocytosis matches predictions from the proj-GF determinant analysis.
- The phenomenon is robust across different models and coupling configurations.

---

## Contributing

We welcome contributions to improve this implementation! If you'd like to report issues, suggest features, or contribute code, please:
1. Fork the repository.
2. Create a new branch for your feature or bugfix.
3. Submit a pull request.

---

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

---

## References

- **Original Paper**: [Non-Hermitian Edge State Endocytosis](https://arxiv.org/pdf/2607.07703v1) by Si-Yu Yuan, Wen-Tan Xue, Ching Hua Lee.
- **Related Works**: Explore other papers by the authors for insights into non-Hermitian physics.

---

## Contact

For questions or feedback, feel free to reach out via GitHub Issues or email [author@example.com](mailto:author@example.com).

Happy exploring the fascinating world of non-Hermitian physics! 🚀