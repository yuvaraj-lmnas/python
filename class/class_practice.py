class Product:
    def __init__(self,p_name,p_price,p_quantity):
        self.p_name=p_name
        self.p_price=p_price
        self.p_quantity=p_quantity

    def get_total(self):
        return self.p_price * self.p_quantity
    
    def display(self):
        print(f"You took {self.p_quantity} So, Total cost of {self.p_name} is {self.get_total()}")

p1=Product("Laptop",50000,3)
p1.display()
p2=Product("Phone",30000,2)
p2.display()


