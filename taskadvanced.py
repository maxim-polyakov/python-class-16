import Team
# Пример использования с новым методом update_position
if __name__ == "__main__":
    print("=== ДЕМОНСТРАЦИЯ РАБОТЫ МЕТОДА update_position ===\n")

    # Создаем команду
    dev_team = Team.Team("Разработка")

    # Добавляем сотрудников
    dev_team.add_member_by_details("Иван Петров", "Младший разработчик")
    dev_team.add_member_by_details("Анна Сидорова", "Менеджер проектов")
    dev_team.add_member_by_details("Олег Иванов", "Тестировщик")
    dev_team.add_member_by_details("Мария Козлова", "Дизайнер")

    print("1. Исходный состав команды:")
    dev_team.show_team()

    print("\n2. Тестирование метода update_position:")

    # Тест 1: Успешное обновление должности
    print("Тест 1 - Повышение Иванa Петровa:")
    result1 = dev_team.update_position("Иван Петров", "Старший разработчик")
    print(f"Результат: {result1}")

    # Тест 2: Обновление должности другого сотрудника
    print("\nТест 2 - Смена должности Олега Иванова:")
    result2 = dev_team.update_position("Олег Иванов", "Автоматизатор тестирования")
    print(f"Результат: {result2}")

    # Тест 3: Попытка обновить должность несуществующего сотрудника
    print("\nТест 3 - Попытка обновить несуществующего сотрудника:")
    result3 = dev_team.update_position("Неизвестный Сотрудник", "Директор")
    print(f"Результат: {result3}")

    # Тест 4: Обновление с пустыми данными
    print("\nТест 4 - Обновление с пустыми данными:")
    result4 = dev_team.update_position("", "Новая должность")
    print(f"Результат: {result4}")

    result5 = dev_team.update_position("Анна Сидорова", "")
    print(f"Результат: {result5}")

    print("\n3. Обновленный состав команды:")
    dev_team.show_team()

    print("\n4. Тестирование расширенного метода update_position_with_validation:")

    # Добавляем сотрудника с таким же именем для теста
    dev_team.add_member_by_details("Иван Петров", "Стажер")  # Другой Иван Петров

    print("Тест с несколькими сотрудниками с одинаковыми именами:")
    result6 = dev_team.update_position_with_validation("Иван Петров", "Техлид")
    print(f"Результат: {result6}")

    print("\nТест с нечувствительностью к регистру:")
    result7 = dev_team.update_position_with_validation("Анна сидорова", "Руководитель проектов")
    print(f"Результат: {result7}")

    print("\nТест с установкой той же должности:")
    result8 = dev_team.update_position_with_validation("Мария Козлова", "Дизайнер")
    print(f"Результат: {result8}")

    print("\n5. Финальный состав команды:")
    dev_team.show_team()

    print("\n6. История изменений должностей:")
    # Инициализируем историю и тестируем
    dev_team.initialize_position_history()

    # Делаем несколько изменений
    dev_team.update_position("Анна Сидорова", "Руководитель отдела разработки")
    dev_team.update_position("Мария Козлова", "Ведущий дизайнер")

    # Получаем историю
    history = dev_team.get_position_history()
    if isinstance(history, list):
        print("История изменений должностей:")
        for i, change in enumerate(history, 1):
            print(
                f"{i}. {change['employee']}: {change['old_position']} → {change['new_position']} ({change['change_date']})")
    else:
        print(history)

    print("\n7. Поиск сотрудника по имени:")
    employee = dev_team.find_member("Анна Сидорова")
    if employee:
        print(f"Найден: {employee.display_info()}")
    else:
        print("Сотрудник не найден")

    print("\n8. Статистика команды после всех изменений:")
    stats = dev_team.get_team_statistics()
    print(f"Всего сотрудников: {stats['total_members']}")
    print("Распределение по должностям:")
    for position, count in stats['positions_distribution'].items():
        print(f"  {position}: {count} чел.")