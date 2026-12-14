import pandas as pd
li = [8,9,6,2,8,9,20,40,36,20,3,80,]
data = pd.Series(li)
# print(data)
print(data.head())
print(data.tail())
print(data.min())
print(data.max())
print(data.sum())