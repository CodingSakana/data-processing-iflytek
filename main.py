import pandas as pd

df = pd.read_excel('.xlsx', sheet_name='Sheet1')

filtered_df = df[df['Age'] > 25]

filtered_df.to_excel('output.xlsx', index=False, sheet_name='Result')