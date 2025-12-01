import Employee
import Team
# Пример использования классов
if __name__ == "__main__":
    print("=== Создание сотрудников ===")

    # Создаем нескольких сотрудников
    emp1 = Employee.Employee("Иван Петров", "Разработчик")
    emp2 = Employee.Employee("Анна Сидорова", "Менеджер проектов")
    emp3 = Employee.Employee("Олег Иванов", "Разработчик")
    emp4 = Employee.Employee("Мария Козлова", "Дизайнер")
    emp5 = Employee.Employee("Сергей Смирнов", "Тестировщик")

    # Выводим информацию о созданных сотрудниках
    print("Созданы сотрудники:")
    print(emp1.display_info())
    print(emp2.display_info())
    print(emp3.display_info())

    print("\n=== Работа с командой ===")

    # Создаем команду с названием
    dev_team = Team.Team("Разработка")
    print(f"Создана команда: {dev_team.team_name}")

    # Добавляем сотрудников в команду
    print(dev_team.add_member(emp1))
    print(dev_team.add_member(emp2))
    print(dev_team.add_member(emp3))

    # Пытаемся добавить того же сотрудника еще раз
    print(dev_team.add_member(emp1))

    # Добавляем сотрудника альтернативным способом
    print(dev_team.add_member_by_details("Елена Попова", "Аналитик"))

    print("\n=== Показ команды ===")
    # Показываем состав команды
    dev_team.show_team()

    print("\n=== Создание второй команды ===")
    # Создаем вторую команду без названия
    qa_team = Team.Team()
    qa_team.add_member(emp5)
    qa_team.add_member_by_details("Дмитрий Волков", "Тестировщик")
    qa_team.add_member_by_details("Наталья Орлова", "Менеджер по качеству")

    qa_team.show_team()

    print("\n=== Дополнительные операции с командой ===")

    # Получаем статистику
    stats = dev_team.get_team_statistics()
    print(f"Статистика команды '{dev_team.team_name}':")
    print(f"Всего сотрудников: {stats['total_members']}")
    print("Распределение по должностям:")
    for position, count in stats['positions_distribution'].items():
        print(f"  {position}: {count} чел.")

    # Поиск сотрудников по должности
    print("\nПоиск разработчиков в команде:")
    developers = dev_team.find_member_by_position("разработчик")
    if developers:
        for dev in developers:
            print(f"  - {dev.name}")
    else:
        print("  Разработчики не найдены")

    # Удаление сотрудника
    print(f"\n{dev_team.remove_member('Иван Петров')}")
    print(f"Попытка удалить несуществующего сотрудника: {dev_team.remove_member('Неизвестный')}")

    print("\nОбновленный состав команды:")
    dev_team.show_team()

    print("\n=== Проверка обработки ошибок ===")

    # Пытаемся добавить не-сотрудника в команду
    print(dev_team.add_member("Это не сотрудник"))  # Строка вместо объекта Employee
    print(dev_team.add_member(123))  # Число вместо объекта Employee

    print("\n=== Работа с пустой командой ===")
    empty_team = Team.Team("Пустая команда")
    empty_team.show_team()

    print("\n=== Интеграция с предыдущим заданием ===")
    # Демонстрация совместимости с методом display_info из предыдущего задания
    print("Информация о сотрудниках через display_info:")
    for member in dev_team.team_members:
        member.display_info()  # Вызов метода из класса Employee