##################################################################
# Lesson 79: Welcome to Data Science
# Activity 1: Sort in Ascending Order
# ACP: Operations using Numpy
##################################################################

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

print("\n--- Lesson 79: Numpy Sort ---")
data = np.array([23, 5, 78, 12, 45, 99])
print("Original array:", data)
sorted_array = np.sort(data)  # sort in ascending order
print("Sorted in ascending order:", sorted_array)


##################################################################
# Lesson 80: Introduction to Pandas
# Activity 1: Dataframe using Pandas
# ACP: Manipulation using Pandas
##################################################################

print("\n--- Lesson 80: Pandas DataFrame ---")
students = {
    "Name": ["Rahul", "Anita", "Sunil", "Meera"],
    "Age": [18, 19, 17, 18],
    "Grade": ["A", "B", "A", "C"]
}

df = pd.DataFrame(students)
print("Initial DataFrame:\n", df)

df["Passed"] = df["Grade"].apply(lambda x: True if x != "C" else False)
print("\nUpdated DataFrame with Passed status:\n", df)


##################################################################
# Lesson 81: Introduction to Matplotlib
# Activity: Average and marks using line & bar graph
# ACP: Visualization using Matplotlib
##################################################################

print("\n--- Lesson 81: Matplotlib Visualization ---")
students_list = ["Rahul", "Anita", "Sunil", "Meera"]
marks = [78, 85, 90, 66]
average = sum(marks) / len(marks)

plt.figure(figsize=(6,4))
plt.plot(students_list, marks, marker='o', label="Marks")
plt.axhline(average, color='green', linestyle='--', label=f"Average ({average:.2f})")
plt.title("Student Marks (Line Graph)")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.legend()
plt.show()

plt.figure(figsize=(6,4))
plt.bar(students_list, marks, color=['blue', 'orange', 'green', 'red'])
plt.title("Student Marks (Bar Graph)")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.show()


##################################################################
# Lesson 82: Seaborn Library in Python
# Activity: Housing Rent Prediction
# ACP: Seaborn library in Python
##################################################################

print("\n--- Lesson 82: Seaborn Housing Rent Prediction ---")
rent_data = {
    "Area_sqft": [550, 700, 800, 1200, 1500, 1800],
    "Rent": [15000, 18000, 20000, 30000, 35000, 40000]
}
df_rent = pd.DataFrame(rent_data)

sns.set(style="whitegrid")
plt.figure(figsize=(6,4))
sns.regplot(x="Area_sqft", y="Rent", data=df_rent, marker="o")
plt.title("Housing Rent vs Area")
plt.xlabel("Area (sqft)")
plt.ylabel("Rent (₹)")
plt.show()


##################################################################
# Lesson 83: Advance Visualizations in Python
# Activity: Weather Data Visualization
# ACP: Advance Plots
##################################################################

print("\n--- Lesson 83: Weather Data Visualization ---")
weather = {
    "Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
    "Temperature": [18, 21, 25, 30, 33, 35],
    "Humidity": [30, 35, 40, 55, 60, 65]
}
df_weather = pd.DataFrame(weather)

plt.figure(figsize=(8,4))
sns.lineplot(x="Month", y="Temperature", data=df_weather, marker="o", label="Temperature")
sns.barplot(x="Month", y="Humidity", data=df_weather, alpha=0.4, label="Humidity")
plt.title("Temperature & Humidity Over Months")
plt.legend()
plt.show()


##################################################################
# Lesson 84: Capstone Project
# Activity & ACP: Capstone Project
##################################################################

print("\n--- Lesson 84: Capstone Project ---")
np.random.seed(42)
age = np.random.randint(18, 60, size=50)
salary = np.random.randint(20000, 120000, size=50)

df_project = pd.DataFrame({"Age": age, "Salary": salary})
print("Capstone Dataset (first 5 rows):\n", df_project.head())

plt.figure(figsize=(6,4))
sns.histplot(df_project["Salary"], bins=10, kde=True)
plt.title("Salary Distribution")
plt.xlabel("Salary (₹)")
plt.show()

plt.figure(figsize=(6,4))
sns.scatterplot(x="Age", y="Salary", data=df_project)
plt.title("Age vs Salary Scatter")
plt.xlabel("Age")
plt.ylabel("Salary (₹)")
plt.show()

print("\nSummary Statistics:\n", df_project.describe())
