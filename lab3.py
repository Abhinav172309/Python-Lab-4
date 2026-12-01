import sys
import pandas as pd


def main() -> None:
    tokens = sys.stdin.read().split()
    if not tokens:
        return

    n = int(tokens[0])
    records = []
    idx = 1

    for _ in range(n):
        if idx + 1 >= len(tokens):
            break
        category = tokens[idx]
        raw_value = tokens[idx + 1]
        records.append({"category": category, "value": raw_value})
        idx += 2

    df = pd.DataFrame(records, columns=["category", "value"])

    # Convert value column to numeric ("NA" becomes NaN)
    df["value"] = pd.to_numeric(df["value"], errors="coerce")

    missing_count = int(df["value"].isna().sum())

    # Replace each missing value with the mean of available values in its category
    df["value"] = df["value"].fillna(df.groupby("category")["value"].transform("mean"))

    print(f"Missing values filled: {missing_count}")

    # Display final average per category in alphabetical order (2 decimal places)
    summary = (
        df.groupby("category", as_index=True)["value"]
        .mean()
        .sort_index(ascending=True)
    )

    for category, avg_val in summary.items():
        print(f"{category}: {avg_val:.2f}")

    # Save cleaned records to cleaned_data.csv
    df.to_csv("cleaned_data.csv", index=False)


if __name__ == "__main__":
    main()