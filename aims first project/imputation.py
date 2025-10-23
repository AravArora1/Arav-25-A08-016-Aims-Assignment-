import pandas as pd
import numpy as np
#assume random dataframe 
a = pd.DataFrame({
    'name': ['b', 'c', 'd', ' ', 'f', np.nan, 'e', 'f', 'g'],
    'age': [18, 19, 19, np.nan, 21, np.nan, np.nan, 20, 18],
    'year_of_college': ['first', 'second', 'first', 'third', 'fourth', 'second', 'fourth', 'third', 'first'] 
})

print(a)
print(type(a))
#first we will drop values for both catagorical and na values
# first for normal na and blank  values
b = a.replace(' ',np.nan)
c=b.dropna(axis=1)
print(c)
#now we will do same but drop only those rows
b = a.replace(' ',np.nan)
c=b.dropna(axis=0)
print(c)
#now drop catagorical values
d=a
listofcolumns=d.columns

for currentcol in listofcolumns:
    if  d[currentcol].dtype=="object" or d[currentcol].dtype=="string":
        d=d.drop(currentcol,axis=1)
print(d)

#now doing imputations for missing values
e=a.copy()
list_of_string=[]
list_of_nos=[]
for column in listofcolumns:
  if  e[column].dtype=="object" or e[column].dtype=="string":
    list_of_string.append(column)
  else:
    list_of_nos.append(column)
#we will replace missing string values by most frequently ocurring ie mode
for column in list_of_string:
    for var in range(len(e)):
        if pd.isna(e[column][var]) or e[column][var] == ' ':
            e.loc[var, column] = e[column].mode()[0]
#we will replace missing numerical values by the mean        
for column in list_of_nos:
    for var in range(len(e)):
        if pd.isna(e[column][var]) or e[column][var] == ' ':
            e.loc[var, column] = e[column].mean()
print(e)
#final ans with imputations
#after this we can also produce an anwer where in another column it will tell whether imputed or not 
#this we will do by copy pasting same code but adding anther column for evry imputatation
f=a.copy()
for column in list_of_string:
    for var in range(len(f)):
      if pd.isna(f[column][var]) or f[column][var] == ' ':
        f.loc[var, column] = f[column].mode()[0]
        f['is imputed']=f'True,{column} is imputed'
      else:
        f['is imputed']='False'
            
for column in list_of_nos:
  for var in range(len(a)):
    if pd.isna(f[column][var]) or f[column][var] == ' ':
       f.loc[var, column] = f[column].mean()
       f.loc[var,'is imputed']=f'True,{column} is imputed'
    else:
      f.loc[var,'is imputed']='False'
print(f)