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
    
    
    
