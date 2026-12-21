# # What is args?
# # args* is used when we want a function to accept a variable number of positional arguments.
# # Inside the function, all those arguments are collected into a tuple
# # The name args is just a convention; the important part is the *.

# # Example
# # We use *args when we want a function to accept any number of values.
# def add(*args):
#     return sum(args)

# print(add(10, 20, 30))

# # what is kwargs?
# # **kwargs allows a function to accept multiple keyword arguments. These arguments are stored as a dictionary.
# def student(**kwargs):
#     print(kwargs)

# student(name="Yogesh", age=35, city="Pune")
# # *args is for multiple positional arguments, while **kwargs is for multiple keyword arguments.




def employee_details(emp_id, /, name, department="IT", *skills, location, **extra):
    print("Employee ID:", emp_id)
    print("Name:", name)
    print("Department:", department)
    print("Skills:", skills)
    print("Location:", location)
    print("Extra Details:", extra)


employee_details(101,"Yogesh","Development","Python","Django","FastAPI",location="Pune",experience=7,company="Tata Technologies")


def display_all_values(name,*args):
    print("Name: ",name)
    print("Extra Values",args)
    for val in args:
        print(val)

display_all_values("Yogesh",1,2,3,4)
