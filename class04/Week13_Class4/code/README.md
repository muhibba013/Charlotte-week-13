# Python Practice Scripts and Notebooks
## Week 13 – Class 4

This folder contains the Python scripts and notebook used for the Week 13 Class 4 data processing and visualisation exercises.

The practical work covers retail data processing and oil operations analysis using Python.

## 1. Practice A – Retail Data Processing

**File:** `practice_a_complete.py`

This is the completed reference implementation for Practice A.

### Purpose

- Load multiple retail CSV batches.
- Combine datasets into a single DataFrame.
- Process and analyse retail data.
- Generate a visual dashboard.
- Export dashboard results in PNG and PDF formats.

### Run the script

From the main `Week13_Class4` project directory:

```bash
python code/practice_a_complete.py --input-dir data/retail_batches --output-dir outputs/practice_a
```

### Generated outputs

```text
outputs/practice_a/
├── retail_dashboard.png
└── retail_dashboard.pdf
```

## 2. Practice B – Oil Operations Analysis and Visualisation

**Completed notebook:** `week13_class04_practice_b.ipynb`

**Starter script:** `practice_b_starter.py`

Practice B focuses on analysing synthetic oil operations data using Pandas, Matplotlib, and Seaborn.

### Purpose

- Load and combine oil operations CSV batches.
- Validate required columns and prepare the dataset.
- Convert dates and handle appropriate data types.
- Analyse production rates and pressure trends.
- Compare downtime across wells.
- Examine correlations between operational variables.
- Create a four-panel operational dashboard.

### Dataset variables

| Variable | Description |
|---|---|
| `date` | Observation date |
| `well_id` | Well identifier |
| `pressure_psi` | Pressure in pounds per square inch |
| `oil_rate_bpd` | Oil production rate in barrels per day |
| `downtime_hours` | Recorded downtime in hours |

### Open the completed notebook

From the main project directory:

```bash
jupyter notebook code/week13_class04_practice_b.ipynb
```

Run the notebook cells in order.

### Generated dashboard outputs

```text
code/
├── operations_dashboard.png
└── operations_dashboard.pdf
```

## 3. Independent Challenge

**File:** `independent_challenge.py`

This script contains the independent challenge for the class.

The exercise uses retail batch data and requires completion of the designated function before execution.

Run:

```bash
python code/independent_challenge.py --input-dir data/retail_batches --output-dir outputs/practice_c
```

## 4. Tools and Libraries

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Jupyter Notebook

Install the project dependencies from the main project directory:

```bash
python -m pip install -r requirements.txt
```

## 5. Important Notes

- `practice_a_complete.py` is the completed Practice A script.
- `practice_b_starter.py` is the original Practice B starter script.
- `week13_class04_practice_b.ipynb` is the completed Practice B notebook.
- `practice_a_complete_backup.py` is a backup copy and is not the primary execution file.
- All datasets are synthetic educational examples, not actual customer or oil production records.

**Author:** Muhibbat M.A.