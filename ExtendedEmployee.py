import Employee
# Демонстрация возможности добавления дополнительных методов
class ExtendedEmployee(Employee.Employee):
    def __init__(self, name, position, department):
        """
        Расширенный класс сотрудника с добавлением отдела.
        """
        super().__init__(name, position)
        self.department = department

    def display_full_info(self):
        """
        Выводит полную информацию о сотруднике.
        """
        info = f"Сотрудник: {self.name}, Должность: {self.position}, Отдел: {self.department}"
        print(info)
        return info