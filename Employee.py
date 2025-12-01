class Employee:
    def __init__(self, name, position):
        """
        Конструктор класса Employee.

        Аргументы:
        name (str): имя сотрудника
        position (str): должность сотрудника
        """
        self.name = name
        self.position = position

    def display_info(self):
        """
        Выводит информацию о сотруднике.

        Возвращает:
        str: строка с информацией о сотруднике
        """
        info = f"Сотрудник: {self.name}, Должность: {self.position}"
        print(info)
        return info  # Возвращаем строку для возможности дальнейшего использования