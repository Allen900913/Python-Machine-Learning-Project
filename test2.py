import pandas as pd
# 創建一個Series
s = pd.Series([1, 3, 5, 7, 9])


data = {'Name': ['Alice', 'Bob', 'Charlie', 'David'],
        'Age': [25, 30, 35, 40],
        'City': ['New York', 'Los Angeles', 'Chicago', 'Houston']}
df = pd.DataFrame(data)


print(s[2])
print('\n')
# 選擇 DataFrame 中的某一列
print(df['Name'])

df_csv = pd.read_csv('train.csv')

print(df_csv.describe())