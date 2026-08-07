# Sandbox image for this problem's checkers.
#
# Deliberately minimal: a solver can read this file in ten seconds and know
# exactly what will run. Two checkers live here — the Hadamard matrix checker
# and the base-sequences checker for the decomposition target — so the entry
# point is chosen at run time.
FROM python:3.12-slim
WORKDIR /task
COPY check.py check_base_sequences.py /task/
USER 65534:65534
ENTRYPOINT ["python3"]
