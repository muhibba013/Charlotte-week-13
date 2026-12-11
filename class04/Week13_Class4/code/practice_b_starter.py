"""Practice B (guided): operations CSV batches -> four-panel PNG/PDF.

Use Practice A as a model. Complete each TODO; instructor offers hints.
Do not make unsupported real-world NPT claims from these synthetic data.
"""
import argparse
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns

REQUIRED={'date','well_id','pressure_psi','oil_rate_bpd','downtime_hours'}

def load_operations(input_dir: Path) -> pd.DataFrame:
    paths=sorted(input_dir.glob('*.csv'))
    if not paths:
        raise FileNotFoundError('No input CSV batches found')
    df=pd.concat([pd.read_csv(p) for p in paths],ignore_index=True)
    # TODO 1: test missing required columns and raise ValueError
    missing = REQUIRED - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {missing}")
    
    # TODO 2: convert date to datetime; numeric measurements to numeric
    df['date'] = pd.to_datetime(df['date'],errors='coerce')
    df['pressure_psi'] = pd.to_numeric(df['pressure_psi'],errors='coerce')
    df['oil_rate_bpd'] = pd.to_numeric(df['oil_rate_bpd'],errors='coerce')
    df['downtime_hours'] = pd.to_numeric(df['downtime_hours'],errors='coerce')
    print(df.dtypes)
    
    # TODO 3: sort by date and well_id
    return df

def make_dashboard(df: pd.DataFrame, output_dir: Path):
    output_dir.mkdir(parents=True,exist_ok=True)
    fig, axes=plt.subplots(2,2,figsize=(12,8),layout='constrained')
    # TODO 4: lineplot date against oil_rate_bpd for each well_id in axes[0,0]
    # TODO 5: lineplot date against pressure_psi for each well_id in axes[0,1]
    # TODO 6: barplot of total downtime_hours by well_id in axes[1,0]
    # TODO 7: heatmap of correlations among pressure_psi, oil_rate_bpd, downtime_hours in axes[1,1]
    # TODO 8: axis labels/units, titles, and clear SYNTHETIC dashboard title
    # TODO 9: save to operations_dashboard.png and .pdf; close figure
    raise NotImplementedError('Complete TODO 4–9, then remove this line')

def main():
    p=argparse.ArgumentParser();p.add_argument('--input-dir',type=Path,required=True);p.add_argument('--output-dir',type=Path,required=True)
    a=p.parse_args();df=load_operations(a.input_dir);make_dashboard(df,a.output_dir)
if __name__=='__main__':main()
