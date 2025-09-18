import pandas as pd

df = pd.read_csv(r"C:\Users\V\Documents\Python Scripts\pandas\student.csv",index_col = "student")

print(df)

res=df.iloc[2]
print()
print(res)