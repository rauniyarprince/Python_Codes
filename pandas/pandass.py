import pandas as pd
data = [8,7,5,6,9]
s = pd.Series(data)
print(s)

d = {
  "name":["prince","deepak","kartik"],
  "age":[22,52,63],
  "marks":[85,96,99]
  }
df = pd.DataFrame(d)
print(df)
