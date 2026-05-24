# f = open("employess.csv")
class Employees:
    def __init__(self,employee_id,name,department,salary,age,years_at_company,performance_score,remote):
        self.employee_id = employee_id
        self.name = name
        self.department = department
        self.salary = salary
        self.age= age
        self.years_at_company = years_at_company
        self.performance_score = performance_score
        self.remote = remote
    
    def __repr__(self):
        return "Employee ('{}','{}','{}')".format(self.employee_id,self.name,self.department,self.salary)
    
class DataLoader: 
    def __init__(self,filepath):
        self.filepath = filepath
    def load(self):
        employees = []
        with open(self.filepath, "r") as f:
            pass
        return employees
    
class Dataset:
    def __init__(self,employees):
        self.employees = employees
    def __len__(self):
        pass
    def __repr__(self):
        pass
    def __getitem__(self, key):
        pass

    
