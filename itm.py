a=input("Enter student Name:")
b=(input("Enter student Roll Number:"))
if len(b)!=2:
    print("inValid Roll Number")
    exit()

f=int(b)

c=int(input("Enter marks in subject 1 out of 100:"))
d=int(input("Enter marks in subject 2 out of 100:"))
e=int(input("Enter marks in subject 3 out of 100:"))

avg=(((c+d+e)/300)*100)
total_avg="{:.3f}".format(avg)



if  c<0 or d<0 or  e<0 or  c>100 or d>100 or e>100:
    print("Invalid Input")
elif avg>=35 and c>=35 and d>=35 and e>=35:
    print("Student Name:",a)
    print("Student Roll Number:",b)
    print("Average Percentage:",total_avg)
    print("Result: Pass")
else:
    print("Student Name:",a)
    print("Student Roll Number:",b)
    print("Average Percentage:",total_avg)
    print("Result: Fail")

