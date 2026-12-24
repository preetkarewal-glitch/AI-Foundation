# file not found error
with open("student.txt","r")as file:
    data=file.read()
# solution
try:
    with open("chat_history.json","r")as file:
        print(file.read())
except FileNotFoundError:
    print("File not found!")            