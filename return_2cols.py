import pandas as pd

data={
    'students':['raju','rahul','ravi','raghu','ramu'],
    'rank':[1,4,3,5,2],
    'marks':[90,60,70,50,80]
}

df=pd.DataFrame(data)
print(df)

# Return coloums

print("\n2 columns\n",df[['students','rank']])

# Return Rows
res=df.iloc[2]
print()
print("Rows\n",res)