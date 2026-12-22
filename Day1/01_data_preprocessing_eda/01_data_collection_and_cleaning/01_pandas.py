'''
Pandas
fundamentals & Data structures

Building blocks of pandas
1. pd.series : 1D homogeneous array(singl ecolumn)
2. pd.DataFrame : 2D labeled Tabular structure
3. Indexing & Selection : loc(label-based) , iloc (position based)
4. Data Inspection, Missing value check and summary statistics
'''

import numpy as np
import pandas as pd

print("Pandas version :",pd.__version__)
print("_" * 60)
'''
Series : 1D , homo geneous, data types 
'''

runs_data =  pd.Series([18000,15000, 12000, 10000],index=["Sachin","Virat","Rahul","Sunil"],name="Players_Runs")
runs_data1 =  pd.Series([18000,15000, 12000, 10000])

print(runs_data)
print("_" * 60)
print(runs_data1)
print("_" * 60)
print(runs_data * 0.9)
print("_" * 60)
print("_" * 60)