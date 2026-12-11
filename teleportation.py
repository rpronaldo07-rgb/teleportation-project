from qiskit import QuantumCircuit
from qiskit_aer.noise import pauli_error


def create_teleportation_circuit(input_state):
    # This function makes the three qubits used for teleportation.
    # Qubit 0 is Alice's input. Qubit 1 is Alice's half of the pair.
    # Qubit 2 is Bob's half. The three classical bits hold the measurements.
    circuit = QuantumCircuit(3, 3)

    if input_state not in ["zero", "plus"]:
        raise ValueError("The input state must be zero or plus.")

    # Every qubit starts as |0>. This H makes Alice's input |+> when needed.
    if input_state == "plus":
        circuit.h(0)

    circuit.barrier()

    # These two gates create the Bell pair that Alice and Bob share.
    circuit.h(1)
    circuit.cx(1, 2)

    circuit.barrier()

    # Alice uses her input and her half of the pair for these two gates.
    # She then measures both qubits so she can send Bob two classical bits.
    circuit.cx(0, 1)
    circuit.h(0)
    circuit.measure(0, 0)
    circuit.measure(1, 1)

    circuit.barrier()

    # This will check and tell Bob when he needs an X correction.
    # uses the measurement from Alice's half of the Bell pair.
    with circuit.if_test((circuit.clbits[1], 1)):
        circuit.x(2)

    # This check tells Bob when he needs a Z correction. uses the measurement from Alice's original input qubit.
    with circuit.if_test((circuit.clbits[0], 1)):
        circuit.z(2)

    circuit.barrier()

    return circuit


def add_phase_error(circuit, phase_probability):
    # This function adds one possible phase flip after Bob's corrections.
    # Then probability is the chance of applying Z on each circuit run.
    # Remaining chance uses I which leaves Bob's qubit alone.
    if phase_probability < 0 or phase_probability > 1:
        raise ValueError("The phase probability must be between 0 and 1.")

    identity_probability = 1 - phase_probability

    phase_error = pauli_error(
        [
            ("Z", phase_probability),
            ("I", identity_probability),
        ]
    )

    error_instruction = phase_error.to_instruction()
    circuit.append(error_instruction, [2])

    return circuit


def add_verification_measurement(circuit, input_state):
    # This function will check Bob in the basis of the original input.
    #correct |0> gives 0 when measured directly.
    # correct |+> gives 0 after H changes it back into |0>.
    if input_state == "plus":
        circuit.h(2)

    circuit.measure(2, 2)

    return circuit
