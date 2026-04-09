import pandas as pd
import numpy as np

df = pd.read_csv(r"C:\Users\Admin\OneDrive\Documents\python\Employee_Performance_10000.csv")

print(df.shape)
df.info()
print(df.describe())
print(df.isnull().sum())
print( df.duplicated().sum())

# Convert numeric-looking columns to numeric types 
numeric_cols = ["Performance Score", "Payroll Cost", "Absenteeism (days/year)", "Salary"]
for col in numeric_cols: 
    df[col] = pd.to_numeric(df[col], errors="coerce")

df = df.sort_values(by="Employee ID")
df["Department"] = df["Department"].fillna("Operations", inplace = True)
df["Job Title"] = df["Job Title"].fillna("Engineer", inplace = True)

df["Performance Score"] = df["Performance Score"].fillna (df["Performance Score"].median(), inplace = True)
df["Payroll Cost"] = df["Payroll Cost"].fillna(df["Payroll Cost"].mean(), inplace =True)
df["Absenteeism (days/year)"] =  df["Absenteeism (days/year)"].fillna(df["Absenteeism (days/year)"].mean(), inplace =True)
df["Salary"] =df["Salary"].fillna (df["Salary"].mean(), inplace = True)
df["Comments"] = df["Comments"].fillna("Good_Performance", inplace = True)

df.info()
print(df.isnull().sum())

print(df)
def salary_level(salary):
    if salary >= 100000:
        return "High"
    elif salary >= 60000:
        return "Medium"
    else:
        return "Low"

df["Salary_Level"] = df["Salary"].apply(salary_level)
df.isnull().sum()
print(df.head())


from sqlalchemy import create_engine

username = "root"
Password = "root"
host = "localhost"
port = "3306"
database = "Final_Project"

engine = create_engine(f"mysql+pymysql://root:root@localhost:3306/Final_Projects")
table_name = "Employee_Performance"
df.to_sql(table_name,engine,if_exists="replace",index = False)
print(" Data successfully loaded into MySQL table:", table_name)