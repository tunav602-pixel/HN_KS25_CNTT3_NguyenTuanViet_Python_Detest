from tabulate import tabulate

class Employee:
    def __init__(self, id, name, salary_day, work_days, allowance):
        self.id = id
        self.name = name
        self.salary_day = salary_day
        self.work_days = work_days
        self.allowance = allowance
        self.total_income = 0
        self.income_type = ""
        self.calculate_income()

    def calculate_income(self):
        self.total_income = self.salary_day * self.work_days + self.allowance
        return self.total_income

    def classify_income(self):
        stastic = self.total_income
        if stastic < 0:
            print("Dữ liệu không hợp lệ!")
            return
        
        if stastic > 30000000:
            return "Cao"
        elif 15000000 < stastic < 30000000:
            return "Khá"
        elif 9000000 < stastic < 15000000:
            return "Trung bình"
        else:
            return 'Thấp'

class EmployeeManager:
    def __init__(self):
       self.employees = [Employee(1, "Nguyen Tuan Viet", 2700000, 27, 2000000)]

    def input_data(self, messenger):
        try:
            value = float(input(messenger))
            return value
        except ValueError:
            return False
        
    def add_employee(self):
        print("---- THÊM NHÂN VIÊN ----")
        id = input("Mời bạn nhập id mới: ").strip().upper()
        name = input("Mời bạn nhập tên nhân viên: ").strip().title()
        salary = int(input("Mời bạn nhập lương nhân viên: "))
        work_days = int(input("Mời bạn nhập số ngày công: "))
        allowance = int(input("Mời bạn nhập số tiền phụ cấp: "))
        new_staff = Employee(id, name, salary, work_days, allowance)
        self.employees.append(new_staff)
        

    def show_all(self):
        employees_data = list()
        for employee in self.employees:
            employees_data.append([employee.id,
                                    employee.name,
                                    employee.salary_day, 
                                    employee.work_days, 
                                    f"{employee.allowance:,.0f}", 
                                    f"{employee.calculate_income():,.0f}", 
                                    employee.classify_income()])
        table = tabulate(employees_data, headers=["Mã NV", "Họ tên", "Lương ngày", "Số ngày công", "Phụ cấp", "Tổng thu nhập", "Loại thu nhập"], tablefmt="grid")
        print(table)
        
    def update_employee(self):
        input_id = input("Mời bạn nhập id: ").strip().upper()
        emp = self.find_by_id(input_id)
        if not emp:
            print("Nhân viên không tồn tại")
            return
        salary = self.input_data("Nhập lương ngày: ")
        work_days = self.input_data("Nhập số ngày công: ")
        allowance = self.input_data("Nhập phụ cấp: ")
        emp.salary_day = salary
        emp.work_days = work_days
        emp.allowance = allowance
        print("Cập nhật thành công")

    def delete_employee(self):
        id_input = input("Nhập id: ").strip().upper()
        emp = self.find_by_id(id_input)
        if not emp:
            print("Không tìm thấy nhân viên! ")
            return
        self.employees.remove(emp)
        print("Xóa thành công")
    def search_employee(self):
        id = input("Nhập id:")
        if not id:
            print("Mã NV không rỗng")
            return
        employ = self.find_by_id(id)
        list_employee = []
        list_employee.append([employ.id, employ.name, employ.salary_day,  f"{employ.allowance:,.0f}", f"{employ.calculate_income():,.0f}", employ.classify_income()])
        table = tabulate(list_employee, headers=["Mã NV", "Họ tên", "Lương ngày", "Số ngày công", "Phụ cấp", "Tổng thu nhập", "Loại thu nhập"], tablefmt="grid")
        print(table)

    def statistics():
        pass
    
    def find_by_id(self, id):
        for emp in self.employees:
            if str(emp.id).strip().upper() == str(id).strip().upper():
                return emp
        return None

def main():
    manager = EmployeeManager()
    while True:
        try:
            choice = int(input('''
================ MENU ================
1. Hiển thị danh sách nhân viên
2. Thêm nhân viên mới
3. Cập nhật nhân viên
4. Xóa nhân viên
5. Tìm kiếm nhân viên
6. Thoát
=====================================
'''))
            if choice not in [1, 2, 3, 4, 5, 6]:
                print("Menu không tồn tại!")

            match choice: 
                case 1:
                    manager.show_all()
                case 2:
                    manager.add_employee()
                case 3:
                    manager.update_employee()
                case 4:
                    manager.delete_employee()
                case 5:
                    manager.search_employee()
                case 6:
                    break

        
        except ValueError:
            print("Vui lòng nhập đúng kiểu dữ liệu! ")
main()
    