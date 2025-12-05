import pandas

d = {'col': [1, 2, 3, 4], 'col2': [5, 6, 7, 8], 'col3': [9, 10, 11, 12]}

df = pandas.DataFrame(data=d)

print(df)

count_column =df.shape[1]
print('number of columns: ', count_column)

count_row = df.shape[0]
print('number of rows: ', count_row)
