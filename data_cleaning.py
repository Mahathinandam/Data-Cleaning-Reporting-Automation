import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
data = pd.read_csv("employee_data.csv")

print("Original Dataset:")
print(data)

# Remove duplicate rows
data = data.drop_duplicates()

# Fill missing salary with average salary
data['Salary'] = data['Salary'].fillna(data['Salary'].mean())

# Fill missing names with 'Unknown'
data['Name'] = data['Name'].fillna('Unknown')

print("\nCleaned Dataset:")
print(data)

# Save cleaned dataset
data.to_csv("cleaned_data.csv", index=False)

# Generate department-wise salary report
report = data.groupby('Department')['Salary'].mean()

print("\nDepartment-wise Average Salary:")
print(report)

# Plot report
report.plot(kind='bar')

plt.title("Average Salary by Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")

# Save graph
plt.savefig("report.png")

# Show graph
plt.show()