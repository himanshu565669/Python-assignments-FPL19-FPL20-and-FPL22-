import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def visualize_sales(records):
    df = pd.DataFrame(records, columns=["Label", "Sales"])

    # Matplotlib line chart
    plt.figure(figsize=(8, 5))
    plt.plot(df["Label"], df["Sales"], marker="o")
    plt.title("Sales by Label - Line Chart")
    plt.xlabel("Label")
    plt.ylabel("Sales")
    plt.tight_layout()
    plt.savefig("sales_line.png")
    plt.close()

    # Seaborn bar chart
    plt.figure(figsize=(8, 5))
    sns.barplot(data=df, x="Label", y="Sales", color="steelblue")
    plt.title("Sales by Label - Bar Chart")
    plt.xlabel("Label")
    plt.ylabel("Sales")
    plt.tight_layout()
    plt.savefig("sales_bar.png")
    plt.close()

    total_sales = df["Sales"].sum()
    highest_index = df["Sales"].idxmax()
    highest_label = df.loc[highest_index, "Label"]

    print("Total Sales: {:.2f}".format(total_sales))
    print("Highest Sales Label:", highest_label)


n = int(input())
records = []

for _ in range(n):
    label, sales = input().split()
    records.append((label, float(sales)))

visualize_sales(records)
