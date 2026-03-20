class Emp:

    def __init__(self,e_id,e_name,e_salary):
        self.e_id=e_id
        self.e_name=e_name
        self.e_salary=e_salary
        
    def display(self):
        print(f"The employee id is {self.e_id}, name is {self.e_name} and his/her salary is {self.e_salary}")

emp_1=Emp(1,"Yuvi",12000)
emp_1.display()