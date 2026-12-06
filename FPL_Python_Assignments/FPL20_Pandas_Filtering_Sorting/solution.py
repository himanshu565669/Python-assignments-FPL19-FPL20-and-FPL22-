import pandas as pd

def filter_students(records):
    df = pd.DataFrame(records, columns=["Name", "Marks", "Attendance"])

    eligible = df[
        (df["Marks"] >= 60) &
        (df["Attendance"] >= 75)
    ]

    eligible = eligible.sort_values(
        by=["Marks", "Name"],
        ascending=[False, True]
    )

    if eligible.empty:
        print("No Eligible Students")
    else:
        print("Eligible Students:")
        print("Name Marks Attendance")
        for _, row in eligible.iterrows():
            print("{} {} {}".format(
                row["Name"],
                row["Marks"],
                row["Attendance"]
            ))

    print("Total Eligible:", len(eligible))


n = int(input())
records = []

for _ in range(n):
    name, marks, attendance = input().split()
    records.append((name, int(marks), int(attendance)))

filter_students(records)
