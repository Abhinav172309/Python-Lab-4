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
        if idx + 2 >= len(tokens):
            break
        name = tokens[idx]
        marks = float(tokens[idx + 1])
        attendance = float(tokens[idx + 2])
        records.append({
            "name": name,
            "marks": marks,
            "attendance": attendance,
        })
        idx += 3

    df = pd.DataFrame(records, columns=["name", "marks", "attendance"])

    eligible = df[(df["marks"] >= 60) & (df["attendance"] >= 75)].copy()

    if eligible.empty:
        print("No Eligible Students")
        return

    # Sort by marks descending (-marks), then name alphabetically ascending
    eligible = eligible.sort_values(
        by=["marks", "name"],
        ascending=[False, True],
        kind="mergesort",
    )

    for _, row in eligible.iterrows():
        marks_str = (
            str(int(row["marks"]))
            if float(row["marks"]).is_integer()
            else f"{row['marks']}"
        )
        att_str = (
            str(int(row["attendance"]))
            if float(row["attendance"]).is_integer()
            else f"{row['attendance']}"
        )
        print(f"{row['name']} {marks_str} {att_str}")

    print(f"Total Eligible: {len(eligible)}")


if __name__ == "__main__":
    main()