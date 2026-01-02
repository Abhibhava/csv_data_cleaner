import pandas as pd
from pathlib import Path
import chardet

path = Path("C:/Users/manan/OneDrive/Desktop/CSV_Data_Cleaner/data/Diabetes Missing Data.csv")

with open(path, 'rb') as file:
    read_data = chardet.detect(file.read(100000))
    encoding = read_data['encoding']
    # print(f"Detected encoding: {encoding}")

df = pd.read_csv(path, encoding=encoding)


def data_info() : 
    print("Dataframe Information:")
    print(df.info())
    print("\nStatistical Summary of the Dataframe:")
    print(df.describe())


print("All column names in the dataframe:")
cloumn_names = df.columns.tolist()
print(type(cloumn_names))  #list


# NULL values analysis on the whole dataframe
# print("Checking for missing values in the dataframe:")
# print(df.isnull())

print("\nTotal missing values in each column:")
print(df.isnull().sum())



def clean_null_values () :
    """
    This function cleans the null values of the dataframe.
    """

    for col in cloumn_names : 
        if(df[col].isnull().sum() > 0) :
            df[col] = df[col].fillna(df[col].mean())
            # df[col].fillna(df[col].mean(), inplace=True) can also be used but will be deprecated in future versions of pandas.


clean_null_values()

print("\nTotal missing values in each column after cleaning:")
print(df.isnull().sum())