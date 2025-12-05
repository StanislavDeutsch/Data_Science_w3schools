#Three lines to make our compiler avle to draw:
import sys
import matplotlib
matplotlib.use('TkAgg')

import pandas as pd 
import matplotlib.pyplot as plt 
import numpy as np 

health_data = pd.read_csv("../data/data_small.csv", header=0, sep=",")

#Ploting a function
health_data.plot(x='Average_Pulse', y='Calorie_Burnage', kind='line')
plt.ylim(ymin=0)
plt.xlim(xmin=0)

plt.show()

#The np.polyfit() function returns the slope and intercept 
x = health_data["Average_Pulse"]
y = health_data["Calorie_Burnage"]
slope_intercept = np.polyfit(x,y,1)

print(slope_intercept)

#Two lines ot make our compiler able to draw:
plt.savefig(sys.stdout.buffer)
sys.stdout.flush()
