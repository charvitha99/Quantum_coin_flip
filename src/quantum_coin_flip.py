
# Quantum Coin Flip - Single Qubit

from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator

# Step 1: Create a quantum circuit
# 1 qubit and 1 classical bit
circuit = QuantumCircuit(1, 1)

# Step 2: Apply Hadamard gate
circuit.h(0)

# Step 3: Measure the qubit
circuit.measure(0, 0)

# Step 4: Display the quantum circuit
print("QUANTUM COIN FLIP CIRCUIT")
print("-------------------------")
print(circuit.draw(output="text"))

# Step 5: Create quantum simulator
simulator = AerSimulator()

# Step 6: Compile the circuit
compiled_circuit = transpile(circuit, simulator)

# Step 7: Execute the circuit once
job = simulator.run(compiled_circuit, shots=1)

# Step 8: Retrieve measurement result
result = job.result()
counts = result.get_counts()

# Step 9: Display the result
print("\nQUANTUM COIN FLIP RESULT")
print("------------------------")

for bit, count in counts.items():
    outcome = "Heads" if bit == "0" else "Tails"
    print(f"Bit: {bit} | Outcome: {outcome} | Count: {count}")

print("\nSimulation completed successfully.")
