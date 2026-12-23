
# Quantum Random Bit Generator with Visualization
# Project: Quantum Coin Flip / Random Bit Generator

from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
import matplotlib.pyplot as plt

# Step 1: Configure the experiment
shots = 1024

# Step 2: Create quantum circuit
circuit = QuantumCircuit(1, 1)

# Step 3: Apply Hadamard gate
circuit.h(0)

# Step 4: Measure the qubit
circuit.measure(0, 0)

# Step 5: Create quantum simulator
simulator = AerSimulator()

# Step 6: Compile the circuit
compiled_circuit = transpile(circuit, simulator)

# Step 7: Execute the circuit for 1024 shots
job = simulator.run(compiled_circuit, shots=shots)

# Step 8: Retrieve measurement results
result = job.result()
counts = result.get_counts()

# Step 9: Count generated zeros and ones
zero_count = counts.get('0', 0)
one_count = counts.get('1', 0)

# Step 10: Calculate percentages
zero_percentage = (zero_count / shots) * 100
one_percentage = (one_count / shots) * 100

# Step 11: Validate measurement count
total_count = zero_count + one_count

# Step 12: Display results
print("\nQUANTUM RANDOM BIT GENERATOR")
print("----------------------------")
print("Total Shots:", shots)
print("0 Count:", zero_count)
print("1 Count:", one_count)
print(f"0 Percentage: {zero_percentage:.2f}%")
print(f"1 Percentage: {one_percentage:.2f}%")
print("Total Measurement Count:", total_count)

if total_count == shots:
    print("\nVALIDATION SUCCESSFUL")
    print("All measurements are accounted for.")
else:
    print("\nVALIDATION FAILED")
    print("Measurement count does not match total shots.")

# Step 13: Create bar chart
bits = ['0', '1']
counts_list = [zero_count, one_count]

plt.figure(figsize=(8, 5))

plt.bar(bits, counts_list)

plt.title("Quantum Random Bit Distribution")
plt.xlabel("Generated Bits")
plt.ylabel("Measurement Count")

plt.axhline(
    y=shots / 2,
    linestyle="--",
    label="Expected count (50%)"
)

plt.legend()
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()

# Step 14: Save visualization
plt.savefig(
    "results/quantum_bit_distribution.png",
    dpi=300,
    bbox_inches="tight"
)

print("\nChart saved: results/quantum_bit_distribution.png")

# Step 15: Display chart
plt.show()
