import pandas as pd
import matplotlib.pyplot as plt

print("SmartSpend - Student Expense Analytics System")
print("---------------------------------------------")

# Load data
data = pd.read_csv("data.csv")

print("Preview:")
print(data.head())

# Total expense
total = data["Amount"].sum()
print("\nTotal Expense:", total)

# Category analysis
category_sum = data.groupby("Category")["Amount"].sum()
print("\nCategory Wise Expense:")
print(category_sum)

# Pie chart
plt.figure(figsize=(6,6))
category_sum.plot.pie(autopct='%1.1f%%')
plt.title("SmartSpend Expense Distribution")
plt.savefig("screenshots/pie_chart.png")
plt.ylabel("")
plt.show()

# Trend graph
data["Date"] = pd.to_datetime(data["Date"])
daily = data.groupby("Date")["Amount"].sum()

plt.figure(figsize=(8,4))
plt.plot(daily.index, daily.values, marker='o')
plt.title("SmartSpend Daily Spending Trend")
plt.savefig("screenshots/line_chart.png")
plt.xlabel("Date")
plt.ylabel("Amount")
plt.grid(True)
plt.show()

# Smart insight
highest = category_sum.idxmax()
print("\nSMART INSIGHT:")
print("You spent most on:", highest)