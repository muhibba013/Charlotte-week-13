
import argparse
from pathlib import Path

import numpy as np
import pandas as pd

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import seaborn as sns


REQUIRED = {
    "date",
    "well_id",
    "oil_rate_bpd",
    "pressure_psi",
    "downtime_hours"
}


def load_and_clean(input_file: Path) -> pd.DataFrame:
    """
    Load, validate and clean the daily well operations data.
    Missing pressure readings are preserved as NaN.
    """

    # TODO 1: Load CSV and check that the file exists.
    if not input_file.is_file():
        raise FileNotFoundError(f"Input file not found: {input_file}")

    df = pd.read_csv(input_file)

    # TODO 2: Check required columns.
    missing_columns = REQUIRED - set(df.columns)

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {sorted(missing_columns)}"
        )

    # Work on a copy.
    df = df.copy()

    # TODO 3: Convert dates and reject invalid dates.
    df["date"] = pd.to_datetime(
        df["date"],
        errors="coerce"
    )

    if df["date"].isna().any():
        raise ValueError("Invalid or missing dates found.")

    if df["well_id"].isna().any():
        raise ValueError("Missing well_id values found.")

    # TODO 4: Convert numeric measurement columns.
    numeric_columns = [
        "oil_rate_bpd",
        "pressure_psi",
        "downtime_hours"
    ]

    for column in numeric_columns:

        original = df[column]

        converted = pd.to_numeric(
            original,
            errors="coerce"
        )

        # Distinguish invalid text from genuinely missing readings.
        invalid = original.notna() & converted.isna()

        if invalid.any():
            raise ValueError(
                f"Non-numeric values found in {column}."
            )

        df[column] = converted

        # Reject infinite values.
        if not np.isfinite(
            df[column].dropna()
        ).all():
            raise ValueError(
                f"Infinite values found in {column}."
            )

    # TODO 5: Handle missing values and validate measurements.

    # Missing pressure readings are allowed and preserved.
    missing_pressure = df["pressure_psi"].isna().sum()

    print(
        f"Missing pressure readings preserved: {missing_pressure}"
    )

    # Oil production rates must not be negative.
    if (df["oil_rate_bpd"].dropna() < 0).any():
        raise ValueError("Negative oil production rates found.")

    if df["oil_rate_bpd"].isna().any():
        raise ValueError("Missing oil production rates found.")

    # Valid measured pressures must be positive.
    if (df["pressure_psi"].dropna() <= 0).any():
        raise ValueError(
            "Pressure readings must be greater than zero."
        )

    # Daily downtime must be between 0 and 24 hours.
    if (
        (df["downtime_hours"] < 0) |
        (df["downtime_hours"] > 24)
    ).any():
        raise ValueError(
            "Downtime must be between 0 and 24 hours per day."
        )

    if df["downtime_hours"].isna().any():
        raise ValueError("Missing downtime values found.")

    # TODO 6: Sort chronologically by date and well.
    df = df.sort_values(
        by=["date", "well_id"]
    ).reset_index(drop=True)

    return df


def make_dashboard(
    df: pd.DataFrame,
    output_dir: Path
) -> tuple[Path, Path]:
    """
    Generate a 2x2 well-health dashboard.
    Export PNG and PDF files.
    """

    # TODO 7: Create output folder and 2x2 subplot layout.
    output_dir.mkdir(
        parents=True,
        exist_ok=True
    )

    fig, axes = plt.subplots(
        2,
        2,
        figsize=(15, 11)
    )

    try:

        # TODO 8: Production rate time series.
        ax = axes[0, 0]

        for well_id, group in df.groupby("well_id"):

            ax.plot(
                group["date"],
                group["oil_rate_bpd"],
                marker="o",
                linewidth=1.8,
                label=str(well_id)
            )

        ax.set_title(
            "A. Daily Oil Production Rate by Well"
        )

        ax.set_xlabel("Date")
        ax.set_ylabel("Oil production rate (bpd)")
        ax.legend(title="Well ID")
        ax.grid(alpha=0.3)

        # TODO 9: Pressure trend using logarithmic y-axis.
        ax = axes[0, 1]

        for well_id, group in df.groupby("well_id"):

            valid_pressure = group.dropna(
                subset=["pressure_psi"]
            )

            ax.plot(
                valid_pressure["date"],
                valid_pressure["pressure_psi"],
                marker="o",
                linewidth=1.8,
                label=str(well_id)
            )

        ax.set_yscale("log")

        ax.set_title(
            "B. Daily Pressure Trend by Well (Log Scale)"
        )

        ax.set_xlabel("Date")
        ax.set_ylabel("Pressure (psi)")
        ax.legend(title="Well ID")
        ax.grid(alpha=0.3, which="both")

        # TODO 10: Total downtime per well.
        ax = axes[1, 0]

        downtime_summary = (
            df.groupby("well_id")["downtime_hours"]
            .sum()
        )

        downtime_summary.plot(
            kind="bar",
            ax=ax,
            rot=0
        )

        ax.set_title(
            "C. Total Simulated Downtime by Well"
        )

        ax.set_xlabel("Well ID")
        ax.set_ylabel("Total downtime (hours)")
        ax.grid(axis="y", alpha=0.3)

        # TODO 11: Numeric correlation heatmap.
        ax = axes[1, 1]

        correlation_columns = [
            "pressure_psi",
            "oil_rate_bpd",
            "downtime_hours"
        ]

        correlation_matrix = df[
            correlation_columns
        ].corr(numeric_only=True)

        sns.heatmap(
            correlation_matrix,
            annot=True,
            fmt=".2f",
            cmap="coolwarm",
            center=0,
            vmin=-1,
            vmax=1,
            square=True,
            linewidths=0.5,
            ax=ax
        )

        ax.set_title(
            "D. Correlation Between Operational Variables"
        )

        # TODO 12: Format dates and add prominent figure heading.
        for ax in [axes[0, 0], axes[0, 1]]:

            ax.xaxis.set_major_formatter(
                mdates.DateFormatter("%d %b")
            )

            ax.tick_params(
                axis="x",
                labelrotation=35
            )

        fig.suptitle(
            "SYNTHETIC TRAINING DATA\n"
            "AUTOMATED WELL-HEALTH DASHBOARD",
            fontsize=17,
            fontweight="bold"
        )

        fig.tight_layout(
            rect=[0, 0, 1, 0.93]
        )

        # TODO 13: Export PNG and PDF.
        png_path = (
            output_dir / "well_health_dashboard.png"
        )

        pdf_path = (
            output_dir / "well_health_dashboard.pdf"
        )

        fig.savefig(
            png_path,
            dpi=300,
            bbox_inches="tight"
        )

        fig.savefig(
            pdf_path,
            bbox_inches="tight"
        )

    finally:
        # Always close the figure.
        plt.close(fig)

    return png_path, pdf_path


def main() -> None:

    parser = argparse.ArgumentParser(
        description="Synthetic well operations dashboard"
    )

    parser.add_argument(
        "--input",
        type=Path,
        required=True
    )

    parser.add_argument(
        "--output-dir",
        type=Path,
        required=True
    )

    args = parser.parse_args()

    df = load_and_clean(args.input)

    print("\nDATA VALIDATION SUCCESSFUL")
    print("Rows:", len(df))
    print("Wells:", df["well_id"].nunique())
    print("Date range:", df["date"].min(), "to", df["date"].max())

    files = make_dashboard(
        df,
        args.output_dir
    )

    print("\nDASHBOARD EXPORT SUCCESSFUL")

    for file in files:
        print("Saved:", file)


if __name__ == "__main__":
    main()
