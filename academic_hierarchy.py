class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        
    def introduce(self):
        print(f"Hi, I'm {self.name} and I am {self.age} years old.")

class Staff(Person):
    def __init__(self, name, age, employee_id):
        super().__init__(name, age)
        self.employee_id = employee_id
        
    def introduce(self):
        super().introduce()
        print(f"My employee ID is {self.employee_id}.")

class Professor(Staff):
    def __init__(self, name, age, employee_id, department):
        super().__init__(name, age, employee_id)
        self.department = department
        
    def introduce(self):
        super().introduce()
        print(f"I am a professor in the {self.department} department.")

if __name__ == "__main__":
    prof = Professor("Dr. Alan Turing", 41, "E9876", "Computer Science")
    
    print("--- Calling introduce() ---")
    prof.introduce()
    
    print("\n--- Professor Method Resolution Order (MRO) ---")
    print(Professor.__mro__)
