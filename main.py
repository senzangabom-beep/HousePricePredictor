import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


house_melb_data = pd.read_csv("melb_data.csv")
# print(house_melb_data.head())
# print(house_melb_data.shape)
# print(house_melb_data.info())
# print(house_melb_data.describe())
# print(house_melb_data.isnull().sum())

y = house_melb_data["Price"]

X = house_melb_data.drop("Price", axis=1)


# print(house_melb_data.nunique())
# print(house_melb_data.duplicated().sum())
# print(y.describe())
# print(house_melb_data["Type"].value_counts())

plt.figure(figsize=(10, 6))

plt.hist(df["Price"], bins=50)

plt.title("Distribution of House Prices")
plt.xlabel("House Price (AUD)")
plt.ylabel("Frequency")

plt.show()