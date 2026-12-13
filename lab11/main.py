import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

charts = Path("charts")
charts.mkdir(exist_ok=True)



days = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
visitors = [42, 55, 61, 58, 76, 33, 18]

fig, ax = plt.subplots(figsize=(7, 5))
ax.plot(days, visitors, marker='o')

ax.set_title('Посещения библиотеки за неделю')
ax.set_xlabel('День недели')
ax.set_ylabel('Посетители, чел')

ax.grid(True)

fig.savefig('charts/01_library.png')



courses = ["Python", "Английский", "Дизайн", "Робототехника"]
students = [34, 21, 17, 28]

fig, ax = plt.subplots(figsize=(7,5))

bars = ax.bar(courses, students)

ax.bar_label(bars)

ax.set_ylim(0,40)

ax.set_title('Запись на факультативы')
ax.set_xlabel('Факультатив')
ax.set_ylabel('Студенты, чел')

fig.savefig("charts/02_courses.png")



travel_minutes = np.array([
    8, 10, 12, 12, 14, 15, 15, 16, 17, 18,
    18, 19, 20, 20, 21, 22, 23, 24, 25, 26,
    28, 30, 32, 35, 37, 40, 42, 45, 48, 52,
])

fig, ax = plt.subplots(figsize=(7,5))

ax.hist(travel_minutes, bins=6)

ax.set_title('Время на дорогу до университета')
ax.set_xlabel('Время, мин')
ax.set_ylabel('Число студентов')

ax.grid(True, axis='y')

fig.savefig('charts/03_travel_time.png')

plt.show()
