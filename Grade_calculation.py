courses=int(input("Enter the total course number: "))
add_number=[]
add_credit=0

for i in range(1, courses+1):
    print(f"Enter course {i}: ")
    course,credit=float(input())
    print(f"Enter credit {i} : ")
    credit=float(input())
    mul=course*credit
    add_credit=credit+add_credit
    add_number.append(mul)

avg=sum(add_number)/add_credit
print(round(avg,3))
