class Employee:
    company="TCS"

    def __init__(self,name):
        self.name=name
    
    def display(self):
        print(f"{self.name} is working in {self.company}")

    @classmethod
    def change_company(cls,new_company):
        cls.company=new_company

e1=Employee("Yuvaraj")
e2=Employee("Visali")
e1.display()
Employee.change_company("Infosys")
e1.display()
e2.display()