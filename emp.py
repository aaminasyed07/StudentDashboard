import pandas as pd
# Create employee dataset
data = {
    "EmpID": [101, 102, 103, 104, 105],
    "EmpName": ["Ravi", "Priya", "Kiran", "Sita", "Arun"],
    "Salary": [25000, 30000, 35000, 40000, 60000]
}
# Convert into DataFrame
df = pd.DataFrame(data)
# Display dataset
print(df)
# Save dataset into CSV file
df.to_csv("emp1.csv", index=False)
print("Dataset created successfully")
#Add new Recode with missing values
# Read existing employee dataset
df = pd.read_csv("emp1.csv")
# Add a new employee record with missing salary
new_record = {
    "EmpID": 106,
    "EmpName": "Anu",
    "Salary": None #None represent a missing value in python
}
# Add new record to DataFrame
df.loc[len(df)] = new_record
# Save updated dataset
df.to_csv( "emp1.csv", index=False)
# Display updated dataset
print(df)
print("New employee record added successfully")

#Fill the missing value using fillna()
# Read existing employee dataset
df = pd.read_csv("emp1.csv")
#Fill missing salary with 30000
df["Salary"] = df["Salary"].fillna(30000)
df.to_csv("emp1.csv", index=False)
print("\After filling missing values:")
print(df)
print("\nMissing values filled successfully")
