import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

charts = Path("charts")# path - библиотека для путей
charts.mkdir(exist_ok=True) #создает папку с названием чартс,если папка сущ-ет то новой создаваться не будет

days = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
visitors = [42, 55, 61, 58, 76, 33, 18]

fig , ax = plt.subplots()
ax.plot(days, visitors, marker = 'o')# ax - окно, plot - график

ax.set_title('Посещения библиотеки за неделю')# заголовок
ax.set_xlabel('День недели')
ax.set_ylabel('Посетители, чел.')
ax.grid()
plt.savefig(charts/ '01_library.png' , dpi = 150)
plt.show()

courses = ["Python", "Английский", "Дизайн", "Робототехника"]
students = [34, 21, 17, 28]

fig , ax = plt.subplots()
bars= ax.bar(courses, students)
ax.bar_label(bars)
ax.set_ylim(0,40)
ax.set_title('Запись на факультативы')
ax.set_xlabel('Факультатив')
ax.set_ylabel('Студенты, чел.')
ax.grid()
plt.savefig(charts/ '02_courses.png' , dpi = 150)
plt.show()


travel_minutes = np.array([
    8, 10, 12, 12, 14, 15, 15, 16, 17, 18,
    18, 19, 20, 20, 21, 22, 23, 24, 25, 26,
    28, 30, 32, 35, 37, 40, 42, 45, 48, 52,
])

fig , ax = plt.subplots()
ax.hist(travel_minutes, bins = 6)
ax.set_title('ЗВремя на дорогу до университета')
ax.set_xlabel('Время, мин')
ax.set_ylabel('Число студентов')
ax.grid(axis = 'y')
plt.savefig(charts/ '03_travel_time.png' , dpi = 150)
plt.show()

study_hours = [1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 6]
test_score = [42, 47, 51, 56, 58, 64, 67, 71, 74, 81]

fig , ax = plt.subplots()
ax.scatter(study_hours, test_score, s=70, alpha=0.7 )
ax.set_title('Подготовка и результат теста')
ax.set_xlabel('Подготовка, часы')
ax.set_ylabel('Баллы')
ax.grid()
plt.savefig(charts/ '04_study_score.png' , dpi = 150)
plt.show()

fig,axes = plt.subplots(1,2,figsize=(12, 4))
axes[0].plot(days, visitors, marker = 'o')
axes[0].set_title('Посещения библиотеки за неделю')
axes[0].set_xlabel('День недели')
axes[0].set_ylabel('Посетители, чел.')
axes[0].grid()

bars = axes[1].bar(courses, students)
 axes[1].set_ylim(0,40)
 axes[1].set_title('Запись на факультативы')
 axes[1].set_xlabel('Факультатив')
 axes[1].set_ylabel('Студенты, чел.')
 axes[1].grid()


fig.suptitle('Данные студенческого кампуса')

days = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
visitors = [42, 55, 61, 58, 76, 33, 18]

axes[0].plot(days, visitors, marker='o')
axes[0].set_title('Посещения библиотеки за неделю')
axes[0].set_xlabel('День недели')
axes[0].set_ylabel('Посетители, чел.')
axes[0].grid()

courses = ["Python", "Английский", "Дизайн", "Робототехника"]
students = [34, 21, 17, 28]

bars = axes[1].bar(courses, students)
axes[1].set_title('Запись на факультативы')
axes[1].set_xlabel('Факультатив')
axes[1].set_ylabel('Студенты, чел.')
axes[1].bar_label(bars)
axes[1].set_ylim(0,40)


plt.savefig('charts/05_two_panels.png', dpi=150)
plt.show()