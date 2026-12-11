import csv
from pathlib import Path

from plots import make_noiseless_graph
from plots import make_phase_error_graph
from simulation import run_simulation
from teleportation import add_phase_error
from teleportation import add_verification_measurement
from teleportation import create_teleportation_circuit


def main():
    # These values control how many runs we do and which inputs we test.
    shots = 4096
    seed = 4134
    input_states = ["zero", "plus"]
    phase_probabilities = [
        0.0,
        0.1,
        0.2,
        0.3,
        0.4,
        0.5,
        0.6,
        0.7,
        0.8,
        0.9,
        1.0,
    ]

    # This folder will hold the results beside Python files.
    project_folder = Path(__file__).resolve().parent
    results_folder = project_folder / "results"
    results_folder.mkdir(exist_ok=True)

    results = []
    raw_counts = []

    for input_state in input_states:
        for phase_probability in phase_probabilities:
            # This makes a fresh circuit so errors do not build up across the tests.
            circuit = create_teleportation_circuit(input_state)

            # At probability zero we keep a completely noiseless circuit.
            if phase_probability > 0:
                add_phase_error(circuit, phase_probability)

            add_verification_measurement(circuit, input_state)

            counts, successes, measured_probability = run_simulation(
                circuit,
                shots,
                seed,
            )

            # Z leaves |0> unchanged, so its expected success stays at 1.
            # Z turns |+> into |->, so |+> succeeds when no flip happens.
            expected_probability = 1.0

            if input_state == "plus":
                expected_probability = 1 - phase_probability

            difference = measured_probability - expected_probability

            # This is the binomial standard error predicted by the theory.
            # It describes the size of the sampling fluctuations for our shots.
            variance = expected_probability * (1 - expected_probability)
            standard_error = (variance / shots) ** 0.5

            row = {
                "input_state": input_state,
                "phase_probability": phase_probability,
                "shots": shots,
                "seed": seed,
                "successes": successes,
                "failures": shots - successes,
                "measured_probability": measured_probability,
                "expected_probability": expected_probability,
                "difference": difference,
                "standard_error": standard_error,
            }

            results.append(row)

            # Then keep Alice's bits too so the original counts can be checked.
            for bit_string in sorted(counts):
                count_row = {
                    "input_state": input_state,
                    "phase_probability": phase_probability,
                    "bob_c2_alice_c1_alice_c0": bit_string,
                    "count": counts[bit_string],
                }

                raw_counts.append(count_row)

            print(
                f"Input = {input_state:4s}  "
                f"Phase flip chance = {phase_probability:.1f}  "
                f"Measured = {measured_probability:.4f}  "
                f"Theory = {expected_probability:.4f}"
            )

            # This saves a readable drawing of each noiseless circuit.
            if phase_probability == 0:
                drawing = circuit.draw(output="text", fold=90)
                drawing_path = results_folder / f"circuit_{input_state}.txt"
                drawing_path.write_text(str(drawing), encoding="utf-8")

    # This file has one row for every input and error probability.
    results_path = results_folder / "results.csv"

    with results_path.open("w", newline="", encoding="utf-8") as results_file:
        field_names = list(results[0].keys())
        writer = csv.DictWriter(results_file, fieldnames=field_names)
        writer.writeheader()
        writer.writerows(results)

    # This second file stores the measured bit strings before we total them.
    counts_path = results_folder / "raw_counts.csv"

    with counts_path.open("w", newline="", encoding="utf-8") as counts_file:
        field_names = list(raw_counts[0].keys())
        writer = csv.DictWriter(counts_file, fieldnames=field_names)
        writer.writeheader()
        writer.writerows(raw_counts)

    # These functions use the rows we already collected to draw both graphs.
    make_noiseless_graph(results, results_folder)
    make_phase_error_graph(results, results_folder)

    print()
    print(f"Results saved in {results_folder}")


#starts the experiment when we run this file from the terminal.
if __name__ == "__main__":
    main()
