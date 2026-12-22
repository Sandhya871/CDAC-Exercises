'''
Dataframe
Tabular data like excel
'''
import numpy as np
import pandas as pd
# Creating a multi-type DataFrame
data = {
    "employee_id": [101, 102, 103, 104, 105],
    "name": ["Aarav", "Bhavna", "Chirag", "Divya", "Eshan"],
    "department": ["Engineering", "HR", "Data Science", "Engineering", "Data Science"],
    "salary_lpa": [18.5, 9.2, 22.0, 15.0, np.nan],  # NaN demonstrates missing value
    "years_exp": [4, 2, 7, 3, 5]
}

df = pd.DataFrame(data)
print(df)
# print("_" * 60)
# print("rows,cloumns",df.shape)
# print("Data types",df.dtypes)
# print("_" * 60)

