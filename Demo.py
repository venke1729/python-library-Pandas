'''
Data in Csv file
Frequency,points
2.4,83.5
3.2,23.7
6.1,
1.2,45.6
2.9,56.7
3.8,19.3
4.5,
8.3,33.4
6.7,22.1
'''

import pandas as pd
# Read Data From csv file

df = pd.read_csv(r"C:\Users\V\Documents\Python Scripts\pandas\student.csv")

print(df)