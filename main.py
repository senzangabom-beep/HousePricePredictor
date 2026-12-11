import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("TkAgg")
import matplotlib.pyplot as plt
import seaborn as sns

# Understanding the dataset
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

# Exploratory Data Analysis
# plt.figure(figsize=(10, 6))
#
# plt.hist(house_melb_data["Price"], bins=50)
#
# plt.title("Distribution of House Prices")
# plt.xlabel("House Price (AUD)")
# plt.ylabel("Frequency")
#
# plt.show()
#
# plt.figure(figsize=(10, 5))
#
# sns.boxplot(x=house_melb_data["Price"])
#
# plt.title("Boxplot of House Prices")
# plt.xlabel("House Price (AUD)")
#
# plt.show()

# Q1 = house_melb_data["Price"].quantile(0.25)
# Q3 = house_melb_data["Price"].quantile(0.75)
#
# IQR = Q3 - Q1
#
# upper_bound = Q3 + (1.5 * IQR)
# lower_bound = Q1 - (1.5 * IQR)
#
# outliers = house_melb_data[
#     (house_melb_data["Price"] < lower_bound) |
#     (house_melb_data["Price"] > upper_bound)
# ]
#
# print("Lower bound:", lower_bound)
# print("Upper bound:", upper_bound)
# print("Number of outliers:", len(outliers))

# plt.figure(figsize=(10, 6))
#
# sns.scatterplot(data=house_melb_data, x="Rooms", y="Price")
#
# plt.title("Relationship Between Number of Rooms and House Price")
# plt.xlabel("Number of Rooms")
# plt.ylabel("House Price (AUD)")
#
# plt.show()

plt.figure(figsize=(10, 6))

sns.stripplot(
    data=house_melb_data,
    x="Rooms",
    y="Price",
    jitter=0.25,
    alpha=0.3
)

plt.title("House Prices by Number of Rooms")
plt.xlabel("Number of Rooms")
plt.ylabel("House Price (AUD)")

plt.show()