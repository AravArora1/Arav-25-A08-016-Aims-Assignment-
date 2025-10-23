import pandas as pd
import numpy as np

a = pd.DataFrame({
    'name': ['b', 'c', 'd', 'h', 'f', 'i', 'e', 'f', 'g'],
    'age': [18, 19, 19, 21, 21, 19, 21, 20, 18],
    'year_of_college': ['first', 'second', 'first', 'third', 'fourth', 'second', 'fourth', 'third', 'first'] 
})

print(a)
#we will perform ordinal encoding in this 
list_of_string=[]
list_of_nos=[]
for column in a.columns:
  if  a[column].dtype=="object" or a[column].dtype=="string":
    list_of_string.append(column)
  else:
    list_of_nos.append(column)
for column in list_of_string:
  i=list(range(a[column].nunique()))
  j=list(a[column].unique())
  d={}
  for unique_column in j:
        n=int(input(f'enter the serial number u want to assign to {unique_column}'))
        d[unique_column]=n
           
  for var in range(len(a)):
    a.loc[var,f'encoding-{column}']=d[a.loc[var,column]]

print(a)