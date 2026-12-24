student={
    "name":"preet",
    "age":21
}
print(student.get("marks","ket not found"))
try:
    print(student["age"])
except KeyError:
    print("key not found")    