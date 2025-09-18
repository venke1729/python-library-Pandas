
import pandas as pd

df=pd.read_csv('demo.csv')
print('origina Data\n',df)

#find duplicates using isnull()
resDf=df.isnull()

print("Find Dupilecate",resDf,"\n")

#find duplicates using notnull()
res=df.notnull()
print("values with out null values \n" , res)