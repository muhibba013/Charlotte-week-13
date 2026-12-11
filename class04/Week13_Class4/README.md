# Charlotte Project | Week 13, Class 4
## Automated visualisation scripts | 180 minutes

Begin with `START_HERE_STUDENT.pdf`; then `notebooks/01_Concepts_and_Practice_A.ipynb`, `code/practice_b_starter.py`, and `code/independent_challenge.py`.

### Quick setup
From the extracted Student folder:
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate | macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
jupyter notebook
```

### Run reference Practice A
```bash
python code/practice_a_complete.py --input-dir data/retail_batches --output-dir outputs/practice_a
```

### Run your Practice B after filling in the TODOs
```bash
python code/practice_b_starter.py --input-dir data/operations_batches --output-dir outputs/practice_b
```

### Run Practice C after completing your independent function
```bash
python code/independent_challenge.py --input-dir data/retail_batches --output-dir outputs/practice_c
```

All datasets are **synthetic, seeded educational examples** created for this lesson; do not represent them as actual production or real customer data. Results show patterns for learning, not causal conclusions.

Use feature branch `w13-c4-yourname`, commit and push, then open a PR in your personal Week 13 repository. See `submission/SUBMISSION_CHECKLIST.md`.
