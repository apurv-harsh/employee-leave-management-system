
class Employee:
    emp_id_counter = 1001
    def __init__(self,fname,lname,dept,sal):
        self.emp_id = Employee.emp_id_counter
        self.fname = fname
        self.lname = lname
        self.dept = dept
        self.sal = sal
        Employee.emp_id_counter += 1
    
    def __repr__(self):
        return f"EmpId: {self.emp_id} | Name: {self.fname} {self.lname} | Dept: {self.dept} | Salary: {self.sal}"
         