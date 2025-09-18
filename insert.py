import pandas as pd
# Data Set
data={
    'id':['S01','S02','S03','S04','S05'],
    'students':['raju','rahul','ravi','raghu','ramu'],
    'rank':[1,4,3,5,2],
    'marks':[90,60,70,50,80],
    'addres':['atp','mpl','gooty','nsGate','ttp']
}

df=pd.DataFrame(data)
print(df)
print()
# Add a new column roll to the Data Set

df.insert(4,'roll',[101,102,103,104,105])
print("Insert a new column into \n",df)

# Add a new Row to the Data Set

new_row={"id":"S06",'students':"Venkey",'rank':6,'marks':59,"addres":"mpl"}
df.loc[len(df)]=new_row
print("Add a new row \n",df)