# How Phase Errors Affect Quantum Teleportation

Ronaldo Pedro Rubio, CS 4134

For this project I used Python to see how a phase error affects quantum
teleportation. I tested |0> and |+> without noise first. Then I added a phase
flip to Bob's qubit after his corrections and compared the results with the
predictions. The other gates and measurements are ideal.

To run the project, use Python 3.12 and open this folder in VS Code. These are
the commands to put in the terminal on Mac or Linux.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python main.py
```

If VS Code asks which Python to use, select the one in .venv. This runs on
your computer so you do not need an IBM account.

main.py calls the other files and runs the project. teleportation.py creates
the circuit. simulation.py runs the simulator and checks the results.
plots.py makes the graphs. Everything it saves goes in the results folder.

The program uses 4,096 runs for each state at each error probability. The
probabilities go from 0 to 1 in steps of 0.1, and the seed is 4134. These
settings are in main.py.

Both states passed every check without noise. With the phase error, |0>
stayed correct while |+> became less likely to pass as the error probability
went up. At p = 0.5, the result for |+> was about 0.5032. The prediction was 0.5.

I used ChatGPT to help pull out relevant information from the sources,
brainstorm ideas, and organize my thoughts while writing. It also helped me
work through code errors and uderstand what the lines of code do so I could write better comments.
