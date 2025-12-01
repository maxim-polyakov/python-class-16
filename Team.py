class Team:
    def __init__(self, team_name=None):
        """
        Конструктор класса Team.

        Аргументы:
        team_name (str, optional): название команды
        """
        self.team_name = team_name
        self.team_members = []  # список объектов Employee

    def add_member(self, employee):
        """
        Добавляет сотрудника в команду.

        Аргументы:
        employee (Employee): объект класса Employee

        Возвращает:
        str: сообщение о результате операции
        """
        if not isinstance(employee, Employee):
            return f"Ошибка: можно добавлять только объекты класса Employee"

        # Проверяем, нет ли уже такого сотрудника в команде
        for member in self.team_members:
            if member.name == employee.name and member.position == employee.position:
                return f"Сотрудник {employee.name} уже есть в команде"

        self.team_members.append(employee)
        return f"Сотрудник {employee.name} добавлен в команду"

    def add_member_by_details(self, name, position):
        """
        Альтернативный метод: создает и добавляет сотрудника по данным.

        Аргументы:
        name (str): имя сотрудника
        position (str): должность сотрудника

        Возвращает:
        str: сообщение о результате операции
        """
        employee = Employee(name, position)
        return self.add_member(employee)

    def update_position(self, name, new_position):
        """
        Обновляет должность сотрудника по имени.

        Аргументы:
        name (str): имя сотрудника
        new_position (str): новая должность

        Возвращает:
        str: сообщение о результате операции
        """
        if not name or not new_position:
            return "Ошибка: имя и новая должность не должны быть пустыми"

        for employee in self.team_members:
            if employee.name.lower() == name.lower():
                result = employee.update_position(new_position)
                # Обновляем запись в истории изменений (если она есть)
                if hasattr(self, 'position_history'):
                    self.position_history.append({
                        'employee': employee.name,
                        'old_position': employee.position,
                        'new_position': new_position,
                        'change_date': 'сегодня'  # В реальном приложении здесь была бы дата
                    })
                return result

        return f"Сотрудник {name} не найден."

    def update_position_with_validation(self, name, new_position):
        """
        Расширенная версия метода с дополнительной валидацией.

        Аргументы:
        name (str): имя сотрудника
        new_position (str): новая должность

        Возвращает:
        str: сообщение о результате операции
        """
        # Валидация входных данных
        if not name or not isinstance(name, str):
            return "Ошибка: имя сотрудника должно быть непустой строкой"

        if not new_position or not isinstance(new_position, str):
            return "Ошибка: новая должность должна быть непустой строкой"

        # Поиск сотрудника
        found_employees = []
        for employee in self.team_members:
            if employee.name.lower() == name.lower():
                found_employees.append(employee)

        # Обработка результатов поиска
        if not found_employees:
            return f"Сотрудник {name} не найден."
        elif len(found_employees) > 1:
            # Если нашлось несколько сотрудников с одинаковыми именами
            employees_list = "\n".join([f"  - {emp.name} ({emp.position})" for emp in found_employees])
            return f"Найдено несколько сотрудников с именем '{name}':\n{employees_list}\nУточните, пожалуйста."
        else:
            # Обновляем должность единственного найденного сотрудника
            employee = found_employees[0]
            old_position = employee.position

            # Проверяем, не совпадает ли новая должность с текущей
            if old_position.lower() == new_position.lower():
                return f"Должность сотрудника {employee.name} уже установлена как '{new_position}'"

            employee.position = new_position
            return f"Должность сотрудника {employee.name} успешно обновлена: '{old_position}' → '{new_position}'"

    def show_team(self):
        """
        Выводит список всех сотрудников команды.

        Возвращает:
        str: форматированный список сотрудников команды
        """
        if not self.team_members:
            message = "Команда пуста"
            if self.team_name:
                message = f"Команда '{self.team_name}' пуста"
            print(message)
            return message

        # Формируем заголовок
        if self.team_name:
            header = f"\n=== Команда: {self.team_name} ===\n"
        else:
            header = "\n=== Состав команды ===\n"

        result = header

        # Выводим информацию о каждом сотруднике
        for i, employee in enumerate(self.team_members, 1):
            result += f"{i}. {employee.display_info()}\n"

        result += f"\nВсего сотрудников: {self.get_team_size()}"
        print(result)
        return result

    def get_team_size(self):
        """
        Возвращает количество сотрудников в команде.

        Возвращает:
        int: количество сотрудников
        """
        return len(self.team_members)

    def remove_member(self, name):
        """
        Удаляет сотрудника из команды по имени.

        Аргументы:
        name (str): имя сотрудника для удаления

        Возвращает:
        str: сообщение о результате операции
        """
        for i, employee in enumerate(self.team_members):
            if employee.name.lower() == name.lower():
                removed = self.team_members.pop(i)
                return f"Сотрудник {removed.name} удален из команды"

        return f"Сотрудник с именем '{name}' не найден в команде"

    def find_member_by_position(self, position):
        """
        Ищет сотрудников по должности.

        Аргументы:
        position (str): должность для поиска

        Возвращает:
        list: список сотрудников с указанной должностью
        """
        found = [emp for emp in self.team_members if emp.position.lower() == position.lower()]
        return found

    def get_team_statistics(self):
        """
        Возвращает статистику по команде.

        Возвращает:
        dict: статистика команды
        """
        positions = {}
        for employee in self.team_members:
            positions[employee.position] = positions.get(employee.position, 0) + 1

        return {
            "total_members": self.get_team_size(),
            "positions_distribution": positions
        }

    def initialize_position_history(self):
        """
        Инициализирует историю изменений должностей.
        """
        self.position_history = []

    def get_position_history(self):
        """
        Возвращает историю изменений должностей.

        Возвращает:
        list: история изменений или сообщение об ошибке
        """
        if not hasattr(self, 'position_history'):
            return "История изменений не инициализирована. Вызовите initialize_position_history()"

        if not self.position_history:
            return "История изменений должностей пуста"

        return self.position_history

    def find_member(self, name):
        """
        Находит сотрудника по имени.

        Аргументы:
        name (str): имя сотрудника

        Возвращает:
        Employee или None: найденный сотрудник или None
        """
        for employee in self.team_members:
            if employee.name.lower() == name.lower():
                return employee
        return None