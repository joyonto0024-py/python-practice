a = float(input("Prothom sonkha din: "))
b = float(input("Ditiyo sonkha din: "))
op = input("Ki korben (+, -, *, /): ")

if op == "+":
    print("Folafol:", a + b)
elif op == "-":
    print("Folafol:", a - b)
elif op == "*":
    print("Folafol:", a * b)
elif op == "/":
    if b != 0:
        print("Folafol:", a / b)
    else:
        print("0 diye bhag kora jay na!")
else:
    print("Sothik chinho (+, -, *, /) din.")
