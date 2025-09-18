#import pandas library
import pandas as pd

#data set creation
data={
    'id':['S01','S02','S03','S04','S05'],
    'students':['raju','rahul','ravi','raghu','ramu'],
    'roll':[101,102,103,104,105],
    'rank':[1,4,3,5,2],
    'marks':[90,60,70,50,80],
    'addres':['atp','mpl','gooty','nsGate','ttp']
}
print("normal data\n",data)
#converting into data Frame
df=pd.DataFrame(data)
print("\nDataFrame Data\n",df)