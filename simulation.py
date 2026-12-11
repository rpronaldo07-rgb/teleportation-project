from qiskit import transpile
from qiskit_aer import AerSimulator


def run_simulation(circuit, shots, seed):
    # Simulator will run on this computer. Each shot is one circuit run.
    simulator = AerSimulator()

    # This line changes the circuit into instructions the simulator supports.
    compiled_circuit = transpile(
        circuit,
        simulator,
        seed_transpiler=seed,
    )

    # The seed lets it repeat the same experiment and get the same counts.
    job = simulator.run(
        compiled_circuit,
        shots=shots,
        seed_simulator=seed,
    )

    result = job.result()
    counts = result.get_counts()

    # Qiskit will write the classical bits as c2, c1, and c0.
    # Bob is c2, so the first character is his verification result.
    # The other two characters are Alice's measurement results.
    successes = 0

    for bit_string in counts:
        bob_result = bit_string[0]
        number_of_runs = counts[bit_string]

        if bob_result == "0":
            successes = successes + number_of_runs

    success_probability = successes / shots

    return counts, successes, success_probability
