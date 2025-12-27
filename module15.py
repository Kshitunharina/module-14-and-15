##################################################################
# Lesson 85: Visualization with Data Science I
# Activity 1: Data Cleaning
# ACP: Handling Null Values
##################################################################

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

print("\n--- Lesson 85: Data Cleaning & Handling Nulls ---")
df1 = pd.DataFrame({
    "Name": ["Amit", "Riya", "Sameer", None, "Tina"],
    "Score": [85, np.nan, 78, 92, np.nan]
})

print("Original DataFrame:\n", df1)

# count nulls
print("\nNull values per column:\n", df1.isnull().sum())

# fill missing Score with average
df1["Score"].fillna(df1["Score"].mean(), inplace=True)
df1["Name"].fillna("Unknown", inplace=True)

print("\nAfter filling nulls:\n", df1)


##################################################################
# Lesson 86: Visualization with Data Science II
# Activity 1: Make a Time Velocity Line Graph
# Activity 2: Solve the equation
# ACP: Visualization using Line Plot
##################################################################

print("\n--- Lesson 86: Line Plot (Time vs Velocity) ---")
time = [0, 1, 2, 3, 4, 5]
velocity = [0, 10, 20, 30, 40, 50]

plt.figure()
plt.plot(time, velocity, marker='o')
plt.title("Time vs Velocity")
plt.xlabel("Time (s)")
plt.ylabel("Velocity (m/s)")
plt.grid(True)
plt.show()

# Solve simple equation y = 2x + 3 for x = 5
x = 5
y = 2*x + 3
print("\nSolution of y = 2x + 3 when x=5 --> y =", y)


##################################################################
# Lesson 87: Visualization with Data Science III
# Activity 1: Population Growth
# ACP: Visualization Using Bar Chart
##################################################################

print("\n--- Lesson 87: Population Growth Bar Chart ---")
cities = ["CityA", "CityB", "CityC", "CityD"]
population_2020 = [1.2, 0.9, 1.5, 1.0]  # in millions

plt.figure()
plt.bar(cities, population_2020, color=['blue', 'green', 'orange', 'red'])
plt.title("Population Growth (in Millions)")
plt.xlabel("City")
plt.ylabel("Population (2020)")
plt.show()


##################################################################
# Lesson 88: Visualization with Data Science IV
# Activity: Analysis of blood sugar level
# ACP: Visualization Using Histogram
##################################################################

print("\n--- Lesson 88: Blood Sugar Level Histogram ---")
blood_sugar = [90, 110, 105, 120, 130, 140, 150, 95, 100, 115, 125]

plt.figure()
plt.hist(blood_sugar, bins=7, color='skyblue', edgecolor='black')
plt.title("Blood Sugar Level Distribution")
plt.xlabel("Blood Sugar Level (mg/dL)")
plt.ylabel("Frequency")
plt.show()


##################################################################
# Lesson 89: Visualization with Data Science V
# Activity: House Rent Prediction
# ACP: Visualization to Check Relation between Variables
##################################################################

print("\n--- Lesson 89: House Rent vs Area Scatter Plot ---")
rent_data = {
    "Area_sqft": [500, 700, 850, 1100, 1300, 1600],
    "Rent": [15000, 18000, 22000, 26000, 32000, 38000]
}
df_rent2 = pd.DataFrame(rent_data)

plt.figure()
sns.scatterplot(x="Area_sqft", y="Rent", data=df_rent2)
plt.title("House Rent vs Area")
plt.xlabel("Area (sqft)")
plt.ylabel("Rent (₹)")
plt.show()


##################################################################
# Lesson 90: Capstone Project
# Activity: Iris Dataset Analysis
# ACP: Capstone Project
##################################################################

print("\n--- Lesson 90: Iris Dataset Analysis ---")
# load iris from seaborn
iris = sns.load_dataset("iris")

print("First 5 rows of Iris dataset:\n", iris.head())

# show counts of species
plt.figure()
sns.countplot(x='species', data=iris)  # count plot of species
plt.title("Count of Iris Species")
plt.xlabel("Species")
plt.ylabel("Count")
plt.show()  # visualization in python

# scatter pairplot
plt.figure()
sns.pairplot(iris, hue="species")
plt.suptitle("Pairplot of Iris Dataset", y=1.02)
plt.show()
