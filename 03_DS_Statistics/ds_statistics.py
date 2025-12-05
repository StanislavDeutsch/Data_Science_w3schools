import pandas as pd 
import numpy as np

full_health_data = pd.read_csv("../data/data_full.csv", header=0, sep=",")

#Perdcentiles are used in statistics to give you a number that 
#describes the value that a given percent of the values are lower than. 
#Find the 10% percentile for Max_Pulse 
Max_Pulse = full_health_data["Max_Pulse"]
percentile10 = np.percentile(Max_Pulse, 10) 
print('10% percentile for Max_Pulse: ')
print(percentile10, '\n')

#Standart deviation is a number that describes how spread out the observations are
#np.std() shows the standart deviation of a variable
print('Standart deviation: ')
std = np.std(full_health_data)
print(std, '\n')

#Coefficient of variation
print('Coefficient of variation: ')
cv = std / np.mean(full_health_data)
print(cv, '\n')

#np.var() shows the variance 
print('Variance: ')
print(np.var(full_health_data), '\n')

#corr() function creates a correlation matrix
Corr_Matrix = round(full_health_data.corr(),2)
print('Correlation Matrix: ')
print(Corr_Matrix, '\n')
