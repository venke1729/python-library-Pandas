import pandas as pd
data={
    'id':['S01','S02','S03','S04','S05'],
    'students':['raju','rahul','ravi','raghu','ramu'],
    'roll':[101,102,103,104,105],
    'rank':[1,4,3,5,2],
    'marks':[90,60,70,50,80],
    'addres':['atp','mpl','gooty','nsGate','ttp']
}

df=pd.DataFrame(data)
print(df)
print("")
print('over iterrows()')
#iteration over iterrows() method
for row in df.iterrows():
    print("rows\n",row)
#iteration over itertuples
print("\n\n iterate using tuple over rows")
for row in df.itertuples():
    print('\n',row)