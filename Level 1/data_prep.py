# data_prep.py
import pandas as pd
import matplotlib.pyplot as plt

def load_data():
    # Loading dataset
    df = pd.read_csv(r"D:\DA practice\Conifyz Internship\Dataset .csv")

    # Clean column names
    df.columns = df.columns.str.strip().str.replace("_", "").str.replace(" ", "")

    return df

# Debug/Check section 
if __name__ == "__main__":
    df = load_data()  
    
    print("\n===== FIRST 10 ROWS =====\n")
    print(df.head(10))

    print("\n===== COLUMN NAMES =====\n")
    print(df.columns)

    print("\n===== DATA INFO =====\n")
    print(df.info())

    print("\n===== MISSING VALUES =====\n")
    print(df.isnull().sum())
