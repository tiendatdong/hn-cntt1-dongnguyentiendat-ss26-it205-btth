from abc import ABC, abstractmethod

class Employee(ABC):
    def __init__(self, employee_id, name):
        self.employee_id = employee_id
        self.name = name
    
    def display_info(self):
        print(f"Mã NV: {self.employee_id} | Họ tên: {self.name}")

    @abstractmethod
    def calculate_salary(self):
        pass

class FullTimeEmployee(Employee):
    def __init__(self, employee_id, name, base_salary, bonus):
        super().__init__(employee_id, name)
        self.base_salary = base_salary
        self.bonus = bonus
    def calculate_salary(self):
        print(f"lương của nhân viên {self.name} là: {self.base_salary + self.bonus}")
class PartTimeEmployee(Employee):
    def __init__(self, employee_id, name, working_hours, hourly_rate):
        super().__init__(employee_id, name)
        self.working_hours = working_hours
        self.hourly_rate = hourly_rate
    def calculate_salary(self):
        salary = self.working_hours * self.hourly_rate
        print(f"nhân viên {self.name} có lương là: {salary}")
class InternEmployee(Employee):
    def __init__(self, employee_id, name, allowance):
        super().__init__(employee_id, name)
        self.allowance = allowance
    def calculate_salary(self):
        print(f"nhân viên {self.name} có lương là: {self.allowance}")

employees = [
    FullTimeEmployee("E001", "Nguyen Van A", 15000000, 3000000),
    PartTimeEmployee("E002", "Tran Thi B", 200000000, 50000),
    InternEmployee("E003", "Le Van C", 30000000)
]
def display_employee(employees):
    print("---- DANH SÁCH NHÂN VIÊN ----")
    for emp in employees:
        emp.display_info()

def display_salary(employees):
    print("---- BẢNG LƯƠNG NHÂN VIÊN ----")
    for item in employees:
        salary = item.calculate_salary()
        print(f"{item.employee_id} | {item.name:<15} | Lương: {salary} VND")
while True:
        print("\n=== EMPLOYEE SALARY MANAGER ===")
        print("1. Xem danh sách nhân viên")
        print("2. Tính lương toàn bộ nhân viên")
        print("3. Thoát chương trình")
        print("================================")
        choice = input("Chọn chức năng (1-3): ")
        if choice == "1":
            display_employee(employees)
        elif choice == "2":
            display_salary(employees)
        elif choice == "3":
            print("go out")
            break
        else:
            print("Lựa chọn không hợp lệ")