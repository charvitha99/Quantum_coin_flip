
# Quantum Multi-Bit Random Number Generator
# Project: Quantum Coin Flip / Random Bit Generator

from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
import matplotlib.pyplot as plt

# Step 1: Configure the experiment
num_bits = 4
shots = 1024
total_outcomes = 2 ** num_bits

# Step 2: Create a quantum circuit
circuit = QuantumCircuit(num_bits, num_bits)

# Step 3: Apply Hadamard gate to every qubit
for qubit in range(num_bits):
    circuit.h(qubit)

# Step 4: Measure all qubits
circuit.measure(range(num_bits), range(num_bits))

# Step 5: Create the quantum simulator
simulator = AerSimulator()

# Step 6: Compile the circuit
compiled_circuit = transpile(circuit, simulator)

# Step 7: Execute the circuit
job = simulator.run(compiled_circuit, shots=shots)

# Step 8: Retrieve measurement results
result = job.result()
counts = result.get_counts()

# Step 9: Convert binary strings into decimal numbers
decimal_counts = {}

for binary_string, count in counts.items():
    decimal_number = int(binary_string, 2)
    decimal_counts[decimal_number] = count

# Step 10: Verify total measurement count
total_count = sum(counts.values())

# Step 11: Display experiment information
print("\nQUANTUM MULTI-BIT RANDOM NUMBER GENERATOR")
print("-----------------------------------------")

print("Number of Qubits:", num_bits)
print("Total Shots:", shots)
print("Possible Outcomes:", total_outcomes)
print("Total Measurement Count:", total_count)

# Step 12: Display binary and decimal results
print("\nBINARY AND DECIMAL RESULTS")
print("--------------------------")

for binary_string, count in sorted(counts.items()):
    decimal_number = int(binary_string, 2)

    print(
        f"Binary: {binary_string} | "
        f"Decimal: {decimal_number} | "
        f"Count: {count}"
    )

# Step 13: Display all possible decimal outcomes
print("\nDECIMAL DISTRIBUTION")
print("--------------------")

for number in range(total_outcomes):
    count = decimal_counts.get(number, 0)
    percentage = (count / shots) * 100

    print(
        f"Decimal {number:2d}: "
        f"Count = {count:3d}, "
        f"Percentage = {percentage:.2f}%"
    )

# Step 14: Calculate expected frequency
expected_count = shots / total_outcomes

print("\nEXPECTED FREQUENCY PER OUTCOME:", expected_count)

# Step 15: Create visualization
numbers = list(range(total_outcomes))

frequencies = [
    decimal_counts.get(number, 0)
    for number in numbers
]

plt.figure(figsize=(10, 5))
plt.bar(numbers, frequencies)

plt.axhline(
    y=expected_count,
    linestyle="--",
    label=f"Expected count ({expected_count:.0f})"
)

plt.title("Quantum Random Number Distribution")
plt.xlabel("Generated Decimal Numbers")
plt.ylabel("Measurement Frequency")

plt.xticks(numbers)
plt.legend()
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()

# Step 16: Save chart
plt.savefig(
    "results/decimal_distribution.png",
    dpi=300,
    bbox_inches="tight"
)

print("\nChart saved: results/decimal_distribution.png")

# Step 17: Display chart
plt.show()

# Step 18: Final validation
if total_count == shots and sum(decimal_counts.values()) == shots:
    print("\nVALIDATION SUCCESSFUL")
    print("All measurements are accounted for.")
else:
    print("\nVALIDATION FAILED")
    print("Measurement count does not match total shots.")
