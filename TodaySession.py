def register_employee(name,Age):
    if not name:
        raise ValueError("Name is Mandsatory")
    if Age <18:
        raise ValueError("Age Atleast 18")
    return {
    "name":name,
    "age":Age
        }
try:
    employee=register_employee("Tamil", 25)
    print(employee)
except ValueError as e:
    print("Registration Failed:", e)
print("Success Completed-----")