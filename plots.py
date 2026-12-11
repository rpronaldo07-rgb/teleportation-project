import matplotlib

# This lets the program save figures without opening a separate plot window.
matplotlib.use("Agg")

import matplotlib.pyplot as plt


def make_noiseless_graph(results, results_folder):
    # This function shows the first test, where there is no phase error.
    labels = []
    measured_values = []

    for row in results:
        if row["phase_probability"] == 0:
            labels.append(row["input_state"])
            measured_values.append(row["measured_probability"])

    figure, axis = plt.subplots(figsize=(7, 4.5))

    axis.bar(
        labels,
        measured_values,
        color=["#2563eb", "#c2410c"],
        width=0.45,
        label="Simulation",
    )

    axis.axhline(
        1.0,
        color="black",
        linestyle="--",
        label="Theory = 1",
    )

    for index in range(len(measured_values)):
        value = measured_values[index]
        axis.text(index, value + 0.02, f"{value:.0%}", ha="center")

    axis.set_title("Teleportation without noise")
    axis.set_xlabel("Input state (zero means |0>, plus means |+>)")
    axis.set_ylabel("Probability of passing the input-state check")
    axis.set_ylim(0, 1.18)
    axis.set_yticks([0, 0.25, 0.5, 0.75, 1])
    axis.legend(loc="lower right")

    figure.tight_layout()
    figure.savefig(results_folder / "noiseless_results.png", dpi=200)
    plt.close(figure)


def make_phase_error_graph(results, results_folder):
    # This function compares the measured points with the theory curves.
    input_states = ["zero", "plus"]
    colors = ["#2563eb", "#c2410c"]

    figure, axis = plt.subplots(figsize=(8, 5))

    for index in range(len(input_states)):
        input_state = input_states[index]
        color = colors[index]

        probabilities = []
        measured_values = []
        expected_values = []
        standard_errors = []

        for row in results:
            if row["input_state"] == input_state:
                probabilities.append(row["phase_probability"])
                measured_values.append(row["measured_probability"])
                expected_values.append(row["expected_probability"])
                standard_errors.append(row["standard_error"])

        axis.plot(
            probabilities,
            expected_values,
            color=color,
            linestyle="--",
            label=f"{input_state}: theory",
        )

        # Each error bar is one theoretical binomial standard error.
        # Small differences from the curve happen because shots are finite.
        axis.errorbar(
            probabilities,
            measured_values,
            yerr=standard_errors,
            color=color,
            fmt="o",
            capsize=3,
            label=f"{input_state}: simulation",
        )

    axis.set_title("Phase flips after Bob's teleportation corrections")
    axis.set_xlabel("Phase-flip probability p")
    axis.set_ylabel("Probability of passing the input-state check")
    axis.set_xlim(-0.03, 1.03)
    axis.set_ylim(-0.05, 1.08)
    axis.grid(alpha=0.2)
    axis.legend()

    figure.text(
        0.5,
        0.01,
        "4,096 shots per point. Error bars show one theoretical standard error.",
        ha="center",
        fontsize=9,
    )

    figure.tight_layout(rect=[0, 0.04, 1, 1])
    figure.savefig(results_folder / "phase_error_results.png", dpi=200)
    plt.close(figure)
