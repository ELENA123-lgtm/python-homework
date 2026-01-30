# Задание 1
print("=== Задание 1 ===")
date = input("Введите дату: ")
task = input("Введите задачу: ")
print(date, task)

# Задание 2
print("\n=== Задание 2 ===")
date1 = input("Введите дату: ")
task1 = input("Введите задачу: ")
date2 = input("Введите дату: ")
task2 = input("Введите задачу: ")
date3 = input("Введите дату: ")
task3 = input("Введите задачу: ")
print(date1, task1)
print(date2, task2)
print(date3, task3)

# Задание 3
print("\n=== Задание 3 ===")
tasks_dict = {}

date = input("Введите дату: ")
task = input("Введите задачу: ")
tasks_dict[date] = task

date = input("Введите дату: ")
task = input("Введите задачу: ")
tasks_dict[date] = task

date = input("Введите дату: ")
task = input("Введите задачу: ")
tasks_dict[date] = task

print("\nСловарь задач:")
print(tasks_dict)
