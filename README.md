# Autonomous Satellite Task Scheduling
 
[Research paper](paper.pdf) · Danillo Krüppel

This Python simulation compares fixed and adaptive schedules for Earth observation under power and storage constraints. Across 200 test days, reserving four of six storage slots for urgent images recovered 97% of the adaptive planner’s gain over a fixed schedule.

Reproduction files for the simulation paper. All data are synthetic. No network connection is required after package installation.

## Running the experiment
Use Python 3.12 in a clean working directory with the extracted files. Install dependencies with python -m pip install -r requirements.txt. Run these commands in order. The first four recreate or summarise the data. The final two generate the figures and typeset the paper.

    python study.py
    python stats.py
    python check.py
    python holdout.py
    python figures.py
    python paper.py

The numerical study needs only NumPy and pandas. Run without Python's -O option so the validation assertions execute. Rebuilding replaces generated CSVs and PDFs. Text and tables in paper.py reflect the included experiment and require updating if inputs change.

## Files
- study.py generates results.csv. A row is one seed, resource setting, probability and policy. Battery is total capacity in Wh, capacity is the file limit, p is per-contact loss probability. Energy inside the solver excludes the 18 Wh floor. The policy called Reserve protects two positions by default.
- stats.py reports paired bootstrap intervals and summary statistics for the design sample.
- check.py cross-checks the oracle with a recursive solver on ten days. It writes rules.csv for thresholds 0 through 5 and five policy traces for seed 0. Each trace uses zero-based six-minute slots. Task is 1 or 5 for routine or urgent, 0 for idle and -1 for a contact. Action is a capture flag or number transmitted. States refer to the end of the slot.
- holdout.py evaluates the selected four-position threshold and the original policies on the new 200 days. It writes holdout.csv.
- figures.py reads those files and generates the eight vector charts. Figure 4 includes three panels. Chart file keys 2, 5, 6, 7, 7b, 8, 9 and 1 correspond to figures 1 through 8 in order.
- paper.py assembles the manuscript. See [the paper](paper.pdf) for results.

The simulator does not model real orbital geometry or actual spacecraft hardware. The background publications are cited in the paper. All numerical settings are experiment assumptions.
