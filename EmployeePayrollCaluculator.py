#Employee payroll Calculator

Employee_Id = input ("Employee ID:")
Employee_Name = input ("Enter employee name:")

#basic salary

basic_salary = float(input("Enter basic salary:"))

#allowences

hra = basic_salary * .20
da = basic_salary * .10

#deductions

pf = basic_salary * .12

#gross salary

gross_salary = basic_salary + hra + da

#net salary

net_salary = gross_salary - pf

#salary grade 

if basic_salary >= 50000:
    category = "Senior Employee"
elif basic_salary >= 35000:
    category = "Mid_level Employee"
else :
    category = "Junior Employee"
    

print ("Employee_Id:" ,Employee_Id)
print ("Employee_Name:" ,Employee_Name)
print ("basic_salary:" ,basic_salary)
print ("hra:",hra)
print ("da:" ,da)
print ("pf:",pf)
print ("gross_salary:" ,gross_salary)
print ("net_salary:" ,net_salary)
print ("category:" ,category)


