#calculator

def add(n1,n2):
  print("Sum: ",n1+n2)

def sub(n1,n2):
  print(f"Subtraction: {n1-n2}")

def mul(n1,n2):
  print("Multiplication: ",n1*n2)

def div(n1,n2):
  print("Division: ",n1/n2)


number1,number2=(input("enter the two numbers: ").split())
print('Select the number of operations: 1:Sum,2:Sub,3:Mul,4:Div')
op=int(input())

if op==1:
  add(int(number1),int(number2))
elif op==2:
  sub(int(number1),int(number2))
elif op==3:
  mul(int(number1),int(number2))
else:
 div(int(number1),int(number2))

