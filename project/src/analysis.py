from load_data import load_data
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt


def Count_rows(rows):
    return len(rows)


def Name_sum(rows, name='Profit'):

    total = 0
    
    for row in rows:
        total += row[name]
    return total


def Group_sum(rows, name_column, value_column='Profit'):

    result = {}

    for row in rows:
        key = row[name_column]
        value = row[value_column]

        if key in result:
            result[key] = result[key] + value
        else:
            result[key] = value
    return result


def Best_key(group_summa):
    
    best = max(group_summa, key=group_summa.get)
    
    return best


def filtr_by_key(rows, name_column, key):

    filtr = []

    for row in rows:
        if row[name_column] == key:
            filtr.append(row)

    return filtr


def Profit_on_one(rows, column1='Profit', column2='Quantity'):
    s = 0
    k = 0
    for row in rows:
        if row[column2] != 0:
            s = s + ( row[column1] / row[column2])
            k += 1
    on_one = s / k
    return round(on_one,2)



path = Path(__file__).parent.parent /'results' / 'answers.txt'
    
rows, head = load_data()

by_month = Group_sum(rows, 'Month', 'Profit')
best_month = Best_key(by_month)
month_rows = filtr_by_key(rows, 'Month', best_month)

by_category = Group_sum(month_rows, 'Category', 'Profit')
best_category = Best_key(by_category)



with open(path, 'w', encoding='utf-8') as f:

    print('Строк прочитано: ',Count_rows(rows),file=f)
    print(file=f)
    print('Сумма: ','%6.2f' %Name_sum(rows),file=f)
    print(file=f)
    print(file=f)
    print('Лучший месяц: ', best_month,file=f)
    print('Прибыль за этот месяц: ', round(by_month[best_month],2),file=f)
    print('Лучшая категория: ', best_category,file=f)
    print('Прибыль по этой категории в лучшем месяце: ', round(by_category[best_category],2),file=f)
    print(file=f)
    
    for month, profit in by_month.items():
        print('Месяц ',month, ' : ', round(profit,2),file=f)
    print(file=f)
    print('Сравнение 2х месяцев по прибыли',file=f)

    sorted_months = sorted(by_month, key=by_month.get, reverse=True)
    second_month = sorted_months[1]

    print('Лучший месяц: ',best_month,'. Прибыль в этом месяце: ', round(by_month[best_month],2),file=f)
    print('Второй лучший месяц: ',second_month,'. Прибыль в этом месяце: ', round(by_month[second_month],2),file=f)
    print('Разница :', round(by_month[best_month] - by_month[second_month], 2),file=f)
    print(file=f)
    print('Средняя прибыль на единицу товара: ',Profit_on_one(rows),file=f)




arr_values = np.array([row['Profit'] for row in rows])

mask = arr_values > arr_values.mean()

count_value = arr_values[mask].size

print('размер массива: ', arr_values.shape)
print('Среднее арифметическое: ', round(arr_values.mean(),2))
print('Максимальное значение: ', arr_values.max())
print('Количество отобранных значений: ', count_value)


table_two_rows = np.array([(row['Profit'], row['Quantity']) for row in rows])

print('размер массива: ', table_two_rows.shape)
print('срез: ', table_two_rows[:3,:2])





num_month = sorted(by_month)
profit_by_month = [by_month[month] for month in num_month]


fig, ax = plt.subplots(figsize=(12, 5))

ax.plot(num_month, profit_by_month, marker='o')
ax.set_xticks(num_month) # Чтоб отображались ВСЁ по Х, а не только чётн.

ax.set_title('прибыль по месяцам')
ax.set_xlabel('Месяц')
ax.set_ylabel('Прибыль')

fig.savefig(Path(__file__).parent.parent /'charts' / 'monthly_profit.png')




by_category_year = Group_sum(rows, 'Category', 'Profit')
profit_by_category = [by_category_year[category] for category in by_category_year]
list_of_category = list(by_category_year.keys())

fig, ax = plt.subplots(figsize=(12, 5))
ax.bar(list_of_category, profit_by_category)

ax.set_title('Прибыль по категориям')
ax.set_xlabel('Категория')
ax.set_ylabel('Прибыль')

ax.grid(True)
ax.set_ylim(bottom=0)

fig.savefig(Path(__file__).parent.parent /'charts' / 'by_category.png')




fig, ax = plt.subplots(figsize=(9,7))

ax.hist(arr_values, bins=50)

ax.set_title('Распределение прибыли')
ax.set_xlabel('Прибыль')
ax.set_ylabel('Количество записей')

fig.savefig(Path(__file__).parent.parent / 'charts' / 'hist_profit.png')




arr_quantity = np.array([row['Quantity'] for row in rows])

fig, ax = plt.subplots(figsize=(9,7))

ax.scatter(arr_values, arr_quantity)

ax.set_title('Прибыль и количество товара')
ax.set_xlabel('Прибыль')
ax.set_ylabel('Количество')

fig.savefig(Path(__file__).parent.parent / 'charts' / 'scatter_profit_quantity.png')


