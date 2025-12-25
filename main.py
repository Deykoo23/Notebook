import json
from datetime import datetime

def read_tasks():
    with open("tasks.json", "r", encoding="utf-8") as file:
        return json.load(file)

def write_tasks(data):
    with open("tasks.json", "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)

def search_id(data):
    while True:
        try:
            print("Для выхода - 0", "\n")
            num = int(input("Введите id задачи^ "))
            if num == 0:
                break
            found = False
            for task in data["tasks"]:
                if task["id"] == num:
                    found = True
                    print(task["id"], "-", task["name"])
                    print("Описание - ", task["description"])
                    print("Начало выполнения - ", task["start"])
                    print("Конец выполнения - ", task["end"])
                    print("Важность - ", task["priority"])
                    break
            if not found:
                print("Задачи с таким id не существует!!!")
        except ValueError:
            print("Введите цифру а не строку!!!")

def search_name(data):
    while True:
        try:
            print("Для выхода напишите - Выход или exit")
            nickname = input("Введите название задачи: ")
            if nickname == "exit":
                break
            elif nickname == "выйти":
                break
            found = False
            for task in data["tasks"]:
                if task["name"] == nickname:
                    found = True
                    print(task["id"], "-", task["name"])
                    print("Описание - ", task["description"])
                    print("Начало выполнения - ", task["start"])
                    print("Конец выполнения - ", task["end"])
                    print("Важность - ", task["priority"])
                    break
            if not found:
                print("Задачи с таким именем не существует!!!")
        except ValueError:
            print("Задачи с таким ")

def search_by_importance():
    data = read_tasks()
    print("1 - Менее важные")
    print("2 - Важные")
    print("3 - Очень важные")
    print("0 - Выйти")
    print("-------------------")
    while True:
        try:
            selection = int(input("Ваш выбор: "))
        except ValueError:
            print("введите цифру!")
            continue
        if selection == 0:
            break
        elif selection == 1:
            min_p, max_p = 1, 4
        elif selection == 2:
            min_p, max_p = 5, 8
        elif selection == 3:
            min_p, max_p = 9, 10
        found = False
        for task in data["tasks"]:
            if min_p <= task["priority"] <= max_p:
                print(f"{task['name']} — важность {task['priority']}")
                found = True
        if not found:
            print("Задач в этом диапазоне нет ")

def add_task():
    data = read_tasks()
    name = input("Введите название задачи: ")
    description = input("Введите описание задачи: ")
    while True:
        try:
            date_start = input("Введите дату начала задачи (ДД.ММ.ГГГГ): ")
            date_start = datetime.strptime(date_start, "%d.%m.%Y")
            break
        except ValueError:
            print("Введите праивльный формат даты например: '23.12.2025' ")
            continue
    while True:
        try:
            date_end = input("Введите дату окончания задачи (ДД.ММ.ГГГГ): ")
            date_end = datetime.strptime(date_end, "%d.%m.%Y")
            break
        except ValueError:
            print("Введите праивльный формат даты например: '23.12.2025' ")
            continue
    while True:
        try:
            priority = int(input("Введите важность задачи(от 1 до 10): "))
            if priority > 10 or priority < 1:
                print("Введите число от 1 до 10!")
                continue
            else: 
                new_id = len(data["tasks"]) + 1
                new_task = {
                    "id": new_id,
                    "name": name,
                    "description": description,
                    "start": date_start.strftime("%d.%m.%Y"),
                    "end": date_end.strftime("%d.%m.%Y"),
                    "priority": priority        
                }
                data["tasks"].append(new_task)
                write_tasks(data)
                print("Задача успешно сохранена")
                break
        except ValueError:
            print("Введите цифру а не строку!!!")

def removal():
    data = read_tasks()
    print('\n'"Ваши доступные задачи: " '\n')
    for task in data["tasks"]:
        print(task["id"], "-", task["name"], "\n")
    while True:
        try:
            delete = int(input("Введите номер задачи для удаления (Для выхода введите - 0): "))
            if delete == 0:
                break
            found = False
            for task in data["tasks"]:
                if task["id"] == delete:
                    found = True
                    data["tasks"].remove(task)
                    print("Задача успешно удалена!")
            for index, task in enumerate(data["tasks"], start = 1):
                task["id"] = index
            write_tasks(data)
            if not found:
                print("Задачи с таким номером не существует!")
        except ValueError:
            print("Введите цифру а не строку!")
    
def edit():
    data = read_tasks()
    if not data["tasks"]:
        print("Нет задач для редактирования.")
        return
    for task in data["tasks"]:
        print(task["id"], "-", task["name"], "\n")
    while True:
        try:
            selection = int(input("Введите номер задачи для редактирования (0 для выхода): "))
            if selection == 0:
                break
            found = False
            for task in data["tasks"]:
                if task["id"] == selection:
                    print(f"Текущая задача: {task['name']}")
                    print(f"Описание: {task['description']}")
                    print(f"Дата начала: {task['start']}")
                    print(f"Дата окончания: {task['end']}")
                    print(f"Важность: {task['priority']}")
                    found = True
                    break
            if not found:
                print("Задачи с таким номером не существует!")
                continue
        except ValueError:
            print("Введите цифру а не строку!")
        while True:
            print("Что редактировать?")
            print("1 - Название")
            print("2 - Описание")
            print("3 - Дата начала")
            print("4 - Дата окончания")
            print("5 - Важность")
            print("0 - Сохранить и выйти")
            try:
                editing = int(input("Ваш выбор: "))
                if editing == 0:
                    write_tasks(data)
                    print("Изменения сохранены")
                    return
                elif editing == 1:
                    new_name = input("Введите новое название: ")
                    task["name"] = new_name
                elif editing == 2:
                    new_desc = input("Введите новое описание: ")
                    task["description"] = new_desc
                elif editing == 3:
                    new_start = input(f"Введите новую дату начала (текущая: {task['start']}): ")
                    if new_start:
                        try:
                            datetime.strptime(new_start, "%d.%m.%Y")
                            task["start"] = new_start
                        except ValueError:
                            print("Неверный формат даты (ДД.ММ.ГГГГ)")
                elif editing == 4:
                    new_end = input(f"Введите новую дату начала (текущая: {task['end']}):")
                    if new_end:
                        try:
                            datetime.strptime(new_end, "%d.%m.%Y")
                            task["end"] = new_end
                        except ValueError:
                            print("Неверный формат даты (ДД.ММ.ГГГГ)")
                elif editing == 5:
                    while True:
                        try:
                            new_priority = int(input("Введите новую важность: "))
                            if 1 <= new_priority <= 10:
                                task["priority"] = new_priority
                                break
                            else:
                                print("Введите число от 1 до 10! ")
                        except ValueError:
                            print("Введите цифру!!!")

            except ValueError:
                print("Введите номер задачи!")

def search():
    data = read_tasks()
    print("Ваши задачи", "\n")
    for task in data["tasks"]:
        print(task["id"], "-", task["name"], "\n" )
    while True:
        try:
            print("--------------------", "\n" )
            print("1 - Поиск по id")
            print("2 - Поиск по название")
            print("3 - Показать работы по важности")
            print("0 - Выйти", "\n")
            search_task = int(input("Выберите вариант для работы с задачей: " ))
            if search_task == 1:
                search_id(data)
            elif search_task == 2:
                search_name(data)
            elif search_task == 3:
                search_by_importance()
            elif search_task == 0:
                break
            else:
                print("Введите существуещюий вариант!")
        except ValueError:
            print("Ошибка!!")

def to_do():
    while True:
        try:
            print("1 - Добавить задачу")
            print("2 - Поиск задач")
            print("3 - Удалить задачу")
            print("4 - Редактировать задачу")
            print("0 - Выход")

            selection = int(input("Ваш выбор: "))
            if selection == 1:
                add_task()
            elif selection == 2:
                search()
            elif selection ==3:
                removal()
            elif selection == 4:
                edit()
            elif selection == 0:
                print("вы вышли из блокнота")
                break
            else:
                print("Введите существующую операцию!!!")
        except ValueError:
            print("Введите цифру а не строку!!!")

to_do()
