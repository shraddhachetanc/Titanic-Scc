import pandas as pd
import seaborn as sns
df = pd.read_csv('tested.csv')
print(df.isna().sum())
print(df.info())
print(df.duplicated().sum())