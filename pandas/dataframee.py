import pandas as pd
dict = {
  "course":["bca","mca","bba"],
  "fees":[80000,120000,8500],
  "duration":[3,2,3]

}
data = pd.DataFrame(dict)
print(data)

