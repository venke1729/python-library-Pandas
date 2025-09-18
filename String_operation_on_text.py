import pandas as pd
#Data
data=['jaCob','Amit','RAJU','Chinni','How are you chInni i tHink you are Good']
sires=pd.Series(data)
print('Series \n',sires)

#convet to text to lowerCase
print('\n change all test to lower case of text \n',sires.str.lower())

#convert the text to upperCase
print('\n change all test to upper case text \n',sires.str.upper())

# title method to convert camel case
print('\n camel case text \n',sires.str.title())

#len() to get length of each string
print('\n length of each text \n',sires.str.len())

#total count of elements or no of rows
print('\n count() function \n',sires.count())

#search for Element in the text
print('\n Does element exist in the text or not \n',sires.str.contains('Chinni'))