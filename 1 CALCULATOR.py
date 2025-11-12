#HI GUYS THIS IS MY FIRST PROGRAM ON GITHUB
print('''\t\tCALCULATOR\t\t
1.ADDITION\n2.SUBTRACT\n3.MULTIPLICATION\n4.DIVISION''')
c = input("What operation you want to perform: ")
a = float(input("Enter the first number: "))
b = float(input("Enter the second number: "))


if c == '1':
    result = a + b
    print("The addition is", result)

elif c == '2':
    result = a - b
    print("The subtration is", result)

elif c == '3':
    result = a * b
    print("The multiplacation is", result)

elif c == '4':
    if b != 0:
        result = a / b
        print("The dividion is", result)
    else:
        print("Infinity")

else:
    print("OUT OF CRITERIA")
