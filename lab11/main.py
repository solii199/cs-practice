from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np

charts_dir = Path("charts")
charts_dir.mkdir(exist_ok=True)

days = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
visitors = [42, 55, 61, 58, 76, 33, 18]

courses = ["Python", "Английский", "Дизайн", "Робототехника"]
students = [34, 21, 17, 28]

travel_minutes = np.array([
    8,
    10,
    12,
    12,
    14,
    15,
    15,
    16,
    17,
    18,
    18,
    19,
    20,
    20,
    21,
    22,
    23,
    24,
    25,
    26,
    28,
    30,
    32,
    35,
    37,
    40,
    42,
    45,
    48,
    52,
])

study_hours = [1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 6]
test_score = [42, 47, 51, 56, 58, 64, 67, 71, 74, 81]


def draw_library_chart(ax):
    ax.plot(days, visitors, marker="o")
    ax.set_title("Посещения библиотеки за неделю")
    ax.set_xlabel("День недели")
    ax.set_ylabel("Посетители, чел.")
    ax.grid(True)


def draw_courses_chart(ax):
    bars = ax.bar(courses, students)
    ax.bar_label(bars)
    ax.set_title("Запись на факультативы")
    ax.set_xlabel("Факультатив")
    ax.set_ylabel("Студенты, чел.")
    ax.set_ylim(0, 40)


fig, ax = plt.subplots()
draw_library_chart(ax)
fig.savefig(charts_dir / "01_library.png")
plt.close(fig)

fig, ax = plt.subplots()
draw_courses_chart(ax)
fig.savefig(charts_dir / "02_courses.png")
plt.close(fig)

fig, ax = plt.subplots()
ax.hist(travel_minutes, bins=6, edgecolor="black")
ax.set_title("Время на дорогу до университета")
ax.set_xlabel("Время, мин")
ax.set_ylabel("Число студентов")
ax.grid(axis="y")
fig.savefig(charts_dir / "03_travel_time.png")
plt.close(fig)

fig, ax = plt.subplots()
ax.scatter(study_hours, test_score, s=70, alpha=0.7)
ax.set_title("Подготовка и результат теста")
ax.set_xlabel("Подготовка, часы")
ax.set_ylabel("Баллы")
fig.savefig(charts_dir / "04_study_score.png")
plt.close(fig)

fig, (ax_left, ax_right) = plt.subplots(1, 2, figsize=(12, 4))
draw_library_chart(ax_left)
draw_courses_chart(ax_right)
fig.suptitle("Данные студенческого кампуса")
fig.savefig(charts_dir / "05_two_panels.png")
plt.close(fig)
