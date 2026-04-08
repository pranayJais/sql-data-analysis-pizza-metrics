import pandas as pd

data1 = pd.read_csv('datasets/order_details.csv', encoding='latin1')
data2 = pd.read_csv('datasets/orders.csv', encoding='latin1')
data3 = pd.read_csv('datasets/pizza_types.csv', encoding='latin1')
data4 = pd.read_csv('datasets/pizzas.csv', encoding='latin1')

print (data4.head())