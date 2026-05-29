# f = open("employess.csv")
class Employees:
    #classes of employees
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
        #formatting the employees list
        return "Employee ('{}','{}','{}','{}')".format(self.employee_id,self.name,self.department,self.salary)
    
class DataLoader: 
    #loads all necessary data
    def __init__(self,filepath):
        self.filepath = filepath
    def load(self):
        employees = []
        with open(self.filepath, "r") as f:
            next(f)
            #collecting all the employees
            for line in f:               
                values = line.strip().split(",")
                emp = Employees(
                    values[0],values[1],values[2],values[3],values[4],values[5],values[6],values[7]
                )
                employees.append(emp)
        return employees
    
class Dataset:
    def __init__(self,employees):
        self.employees = employees
    def __len__(self):
        return len(self.employees)
    def __repr__(self):
        return f"Dataset({len(self.employees)} employees)"
    def __getitem__(self, key):
        return self.employees[key]
        


loader = DataLoader("employees.csv")
dataset = Dataset(loader.load())
print(len(dataset)) #prints length
print(dataset)
print(dataset[0])
