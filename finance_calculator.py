
"""Personal Finance Calculator - IIT Gandhinagar Day 7 Assignment"""

def validate_input(value, min_val=None, max_val=None):
    if min_val is not None and value < min_val:
        raise ValueError("Value below allowed range")
    if max_val is not None and value > max_val:
        raise ValueError("Value above allowed range")
    return value


def format_indian(number):
    s = f"{number:,.2f}"
    parts = s.split(".")
    integer = parts[0].replace(",", "")
    if len(integer) > 3:
        last3 = integer[-3:]
        rest = integer[:-3]
        pairs = []
        while len(rest) > 2:
            pairs.insert(0, rest[-2:])
            rest = rest[:-2]
        if rest:
            pairs.insert(0, rest)
        integer = ",".join(pairs) + "," + last3
    return "₹" + integer + "." + parts[1]


def finance_summary():
    name = input("Employee Name: ")
    salary = float(input("Annual Salary: "))
    tax = float(input("Tax Percentage: "))
    rent = float(input("Monthly Rent: "))
    savings = float(input("Savings Percentage: "))

    validate_input(salary, 1)
    validate_input(tax, 0, 50)
    validate_input(rent, 1)
    validate_input(savings, 0, 100)

    monthly_salary = salary / 12
    tax_amount = monthly_salary * tax / 100
    net_salary = monthly_salary - tax_amount
    savings_amount = net_salary * savings / 100
    disposable = net_salary - rent - savings_amount
    rent_ratio = (rent / net_salary) * 100

    print("\n" + "═"*44)
    print("EMPLOYEE FINANCIAL SUMMARY")
    print("═"*44)

    print(f"Employee : {name}")
    print(f"Annual Salary : {format_indian(salary)}")

    print("-"*44)
    print("Monthly Breakdown:")
    print(f"Gross Salary : {format_indian(monthly_salary)}")
    print(f"Tax ({tax}%) : {format_indian(tax_amount)}")
    print(f"Net Salary : {format_indian(net_salary)}")
    print(f"Rent : {format_indian(rent)} ({rent_ratio:.1f}% of net)")
    print(f"Savings ({savings}%) : {format_indian(savings_amount)}")
    print(f"Disposable : {format_indian(disposable)}")

    print("-"*44)
    print("Annual Projection:")
    print(f"Total Tax : {format_indian(tax_amount*12)}")
    print(f"Total Savings : {format_indian(savings_amount*12)}")
    print(f"Total Rent : {format_indian(rent*12)}")

    print("═"*44)


if __name__ == "__main__":
    finance_summary()
