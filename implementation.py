import numpy as np
import torch
import torch.nn as nn
import torch.linalg as linalg

class NonHermitianEdgeStateEndocytosis:
    def __init__(self, system_size, non_hermitian_coupling):
        self.system_size = system_size
        self.non_hermitian_coupling = non_hermitian_coupling
        self.hamiltonian = self.construct_hamiltonian()

    def construct_hamiltonian(self):
        """
        Construct a non-Hermitian Hamiltonian for a 1D chain with open boundary conditions.
        """
        H = torch.zeros((self.system_size, self.system_size), dtype=torch.complex64)
        for i in range(self.system_size - 1):
            H[i, i + 1] = 1  # Hopping term
            H[i + 1, i] = 1  # Hopping term
        for i in range(self.system_size):
            H[i, i] = self.non_hermitian_coupling * (i / self.system_size)  # Non-Hermitian term
        return H

    def compute_eigenstates(self):
        """
        Compute eigenvalues and eigenvectors of the Hamiltonian.
        """
        eigenvalues, eigenvectors = linalg.eig(self.hamiltonian)
        return eigenvalues, eigenvectors

    def boundary_projected_greens_function(self, energy):
        """
        Compute the boundary-projected Green's function determinant for a given energy.
        """
        identity = torch.eye(self.system_size, dtype=torch.complex64)
        greens_function = linalg.inv(energy * identity - self.hamiltonian)
        boundary_gf = greens_function[0, 0]  # Projected to the first site
        return boundary_gf

    def detect_edge_states(self):
        """
        Detect edge states by analyzing the eigenvalues and boundary-projected Green's function.
        """
        eigenvalues, _ = self.compute_eigenstates()
        edge_states = []
        for energy in eigenvalues:
            boundary_gf = self.boundary_projected_greens_function(energy)
            if torch.abs(boundary_gf) > 1e-3:  # Threshold to identify edge states
                edge_states.append(energy)
        return edge_states

if __name__ == '__main__':
    # Parameters
    system_size = 20
    non_hermitian_coupling = 0.5

    # Initialize the model
    model = NonHermitianEdgeStateEndocytosis(system_size, non_hermitian_coupling)

    # Compute eigenvalues and eigenvectors
    eigenvalues, eigenvectors = model.compute_eigenstates()
    print("Eigenvalues:")
    print(eigenvalues)

    # Detect edge states
    edge_states = model.detect_edge_states()
    print("Detected edge states:")
    print(edge_states)