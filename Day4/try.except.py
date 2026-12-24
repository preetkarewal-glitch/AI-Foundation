try:
    max_tokens=int(input("enter max number of tokens:"))
    print(f"Tokenes limit set to-{max_tokens}")
except ValueError:
    print("Invaild input! please enter a whole number.")    