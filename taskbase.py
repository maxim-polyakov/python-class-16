import Employee
import ExtendedEmployee
# Пример использования класса
if __name__ == "__main__":
    print("=== Создание сотрудников ===")

    # Создаем несколько сотрудников
    employee1 = Employee.Employee("Иван Петров", "Разработчик")
    employee2 = Employee.Employee("Анна Сидорова", "Менеджер проектов")
    employee3 = Employee.Employee("Олег Иванов", "Тестировщик")
    employee4 = Employee.Employee("Мария Козлова", "Дизайнер")

    # Выводим информацию о сотрудниках
    employee1.display_info()
    employee2.display_info()
    employee3.display_info()
    employee4.display_info()

    print("\n=== Дополнительные примеры ===")

    # Пример с хранением результатов
    info_list = []

    # Создаем новых сотрудников и сохраняем информацию
    employees = [
        Employee.Employee("Сергей Смирнов", "Аналитик данных"),
        Employee.Employee("Елена Попова", "Руководитель отдела"),
        Employee.Employee("Дмитрий Волков", "DevOps инженер")
    ]

    print("Список новых сотрудников:")
    for emp in employees:
        info = emp.display_info()  # метод возвращает строку
        info_list.append(info)  # сохраняем информацию

    print("\n=== Использование сохраненной информации ===")
    print("Сохраненные данные о сотрудниках:")
    for i, info in enumerate(info_list, 1):
        print(f"{i}. {info}")

    print("\n=== Проверка работы с разными типами данных ===")

    # Создаем сотрудника с составной должностью
    complex_position_emp = Employee.Employee("Алексей Новиков", "Старший разработчик Python")
    complex_position_emp.display_info()

    # Пример с пустыми значениями (если бы это было допустимо)
    # В реальном коде нужно добавить валидацию в конструкторе
    # emp_with_empty_name = Employee("", "Стажер")
    # emp_with_empty_name.display_info()

    print("\n=== Методы для работы с данными сотрудника ===")

    # Создаем сотрудника с дополнительной информацией
    ext_employee = ExtendedEmployee.ExtendedEmployee("Павел Белов", "Технический директор", "IT")
    print("Расширенная информация о сотруднике:")
    ext_employee.display_full_info()

    # Показываем, что базовый метод тоже работает
    print("\nБазовая информация (унаследованный метод):")
    ext_employee.display_info()