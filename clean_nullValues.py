import pandas as pd

df=pd.read_csv("demo.csv")

print("orginal data \n \n",df)

res=df.dropna()

print("\n \n new data \n \n",res)

# find null values and replaces with specific values

res_defalt=df.fillna(111)
print("updated values of null values \n \n",res_defalt)