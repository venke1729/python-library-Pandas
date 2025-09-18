import pandas as pd
# Data Set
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
print()
# Delete columns
res=df.drop('marks',axis='columns')
print("delete columns Marks\n",res)

#Delete Rows
re=df.drop([1,2],axis='rows')
print("\n Dlete Row 1 and 2 \n",re)
