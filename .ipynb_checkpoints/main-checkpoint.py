import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime

df=pd.read_excel("ecommerce_orders.xlsx")
pd.set_option("display.max_rows",None)
pd.set_option("display.max_columns",None)
pd.set_option("display.width",None)
# print(df)

# print(df.shape)
# print(df.info())
print(df.describe(include="all"))