
# Sales Performance Analyzer

# Store employee names and sales
employee_names = []
sales_values = []

# Get number of employees
n = int(input("Enter number of employees: "))

# Collect employee details
for i in range(n):

    print("\nEmployee", i + 1)

    name = input("Enter employee name: ")
    sales = float(input("Enter sales amount: "))

    while sales < 0:
        print("Sales cannot be negative!")
        sales = float(input("Enter valid sales amount: "))

    employee_names.append(name)
    sales_values.append(sales)


# Function to calculate total sales
def calculate_total(sales):
    return sum(sales)


# Function to calculate average sales
def calculate_average(sales):
    return sum(sales) / len(sales)


# Function to classify performance
def performance_level(sales):

    if sales >= 100000:
        return "Excellent"
    elif sales >= 50000:
        return "Good"
    elif sales >= 20000:
        return "Average"
    else:
        return "Needs Improvement"


# Function to generate sales summary
def generate_summary(names, sales):

    total = calculate_total(sales)
    average = calculate_average(sales)

    highest = max(sales)
    lowest = min(sales)

    highest_index = sales.index(highest)
    lowest_index = sales.index(lowest)

    print("\n========== SALES REPORT ==========")

    print("\nEmployee Name\tSales\t\tPerformance")

    for i in range(len(names)):

        level = performance_level(sales[i])

        print(names[i], "\t", sales[i], "\t", level)

    print("\n========== SUMMARY ==========")

    print("Total Sales: Rs.", total)
    print("Average Sales: Rs.", round(average, 2))

    print("Highest Performer:", names[highest_index])
    print("Highest Sales: Rs.", highest)

    print("Lowest Performer:", names[lowest_index])
    print("Lowest Sales: Rs.", lowest)


# Generate final report
generate_summary(employee_names, sales_values)
