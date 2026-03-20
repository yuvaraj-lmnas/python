class Employee:
    company="Tata Consultancy Service"

    def __init__(self,e_name):
        self.e_name=e_name

    def get_company(self):
        print(f"{self.e_name} working in {self.company}")
    
e1=Employee("Yuvaraj")
e2=Employee("Visali")
e1.get_company()
e2.get_company()