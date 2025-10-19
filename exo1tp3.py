
import pandas as pd
import numpy as np


dflab2 = pd.read_csv("students.csv")
# print("✅ First 5 rows:")
# print(dflab2.head())
# dflab2.duplicated()
# duplicates = dflab2.duplicated()
# print(dflab2[duplicates])
# print(f"Number of duplicate rows: {duplicates.sum()}")
# dflab2_cleaned = dflab2.drop_duplicates()
# dflab2.drop_duplicates(inplace=True)

# missing_values = dflab2.isnull().sum()
# print(missing_values)
#
# dflab2['Score'] = dflab2['Score'].fillna(dflab2['Score'].mean())
# print(dflab2.isnull().sum())
# dflab2= dflab2.dropna()
# print(dflab2.isnull().sum())


# from sklearn.preprocessing import MinMaxScaler
# scaler = MinMaxScaler()
# dflab2['Age'] = scaler.fit_transform(dflab2[['Age']])
# print(dflab2.head())
# dflab2['Age'] = scaler.fit_transform(dflab2[['Age']])
# print(dflab2.head())

from sklearn.preprocessing import LabelEncoder
encoder = LabelEncoder()
dflab2['Gender'] = encoder.fit_transform(dflab2['Gender'])
print(dflab2.head())
df_one_hot = pd.get_dummies(dflab2, columns=['City'], drop_first=True)
print(df_one_hot)