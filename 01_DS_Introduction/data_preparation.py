import pandas as pd

health_data = pd.read_csv("../data/data_dirty.csv", header=0, sep=',')

print("\"Dirty\" data: ", "\n")
print(health_data, "\n")

#If you have a large CSV file, you can use the head() function to only show the top 5 rows
print("head() shows only top 5 rows: ", "\n")
print(health_data.head(), "\n")

#Remove blank rows
health_data.dropna(axis=0, inplace=True)
print("Removing blank rows with dropna(): ", "\n")
print(health_data, "\n")

#We can use the info() function to list the dat types within our data set: 
print("Using info() to list data types: ", "\n")
print(health_data.info(), "\n")

#We can use the astype() function to convert data types
health_data["Average_Pulse"] = health_data['Average_Pulse'].astype(float)
health_data["Max_Pulse"] = health_data['Max_Pulse'].astype(float)
print("After converting Average_Pulse and Max_Pulse to float: ", "\n")
print(health_data.info(), "\n")

#We can use the describe() function to get summary statistics
print("Using describe() to get summary statistics: ", "\n")
print(health_data.describe(), "\n")

print("Count - Counts the number of observations", "\n")
print("Mean - The average value", "\n")
print("Std - Standard deviation (explained in the statistics chapter)", "\n")
print("Min - The lowest value", "\n")
print("25%, 50% and 75% are percentiles (explained in the statistics chapter)", "\n")
print("Max - The highest value", "\n")