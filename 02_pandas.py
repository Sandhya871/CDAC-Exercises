'''
Dataframe
Tabular data like excel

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

product_id     product       category       price       stock
201            Laptop        Electronics    55000       10
202            Mouse         Accessories    800         25
203            Keyboard      Accessories    1500        15
204            Monitor       Electronics    12000       8
205            Printer       Electronics    9000        5

'''
import numpy as np
import pandas as pd
data = {
       "product_id": [201, 202, 203, 204, 205],
       "product": ["Laptop","Mouse","Keyboard","Monitor","Printer"],
       "category": ["Electronics","Accessories","Accessories","Electronics","Electronics"],
       "price": [55000,800,1500,12000,9000],
       "stock": [10,25,15,8,5]
}
df = pd.DataFrame(data)
print(df)
print("_"*60)
print("_"*60)
print("rows,columns :",df.shape)
print("dtypes :")
print(df.dtypes)