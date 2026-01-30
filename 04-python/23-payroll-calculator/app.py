# ==============================
# Payroll Application (Australia)
# ==============================

# Employment configuration
EMPLOYMENT_TYPES = {
    "full_time": {
        "paid_leave": True,
        "multiplier": 1.0,
        "super_rate": 0.12
    },
    "part_time": {
        "paid_leave": True,
        "multiplier": 1.0,
        "super_rate": 0.12
    },
    "casual": {
        "paid_leave": False,
        "multiplier": 1.25,  # casual loading
        "super_rate": 0.12
    }
}


def calculate_gross_pay(base_rate, hours_worked, employment_type):
    multiplier = EMPLOYMENT_TYPES[employment_type]["multiplier"]
    return base_rate * hours_worked * multiplier


def calculate_super(gross_pay, employment_type):
    super_rate = EMPLOYMENT_TYPES[employment_type]["super_rate"]
    return gross_pay * super_rate


def calculate_deductions():
    print("\n--- Deductions ---")
    tax = float(input("Tax amount ($): "))
    hecs = float(input("HECS/HELP ($, enter 0 if none): "))
    union_fee = float(input("Union fee ($, enter 0 if none): "))
    other = float(input("Other deductions ($, enter 0 if none): "))

    return tax + hecs + union_fee + other


def print_payslip(name, employment_type, hours, base_rate,
                  gross_pay, super_amount, deductions, net_pay):
    print("\n" + "=" * 40)
    print("PAYSLIP")
    print("=" * 40)
    print(f"Employee Name     : {name}")
    print(f"Employment Type   : {employment_type.title()}")
    print(f"Hours Worked      : {hours}")
    print(f"Base Hourly Rate  : ${base_rate:.2f}")
    print("-" * 40)
    print(f"Gross Pay         : ${gross_pay:.2f}")
    print(f"Superannuation    : ${super_amount:.2f}")
    print(f"Deductions        : ${deductions:.2f}")
    print("-" * 40)
    print(f"Net Pay           : ${net_pay:.2f}")
    print("=" * 40)


def main():
    print("Welcome to the Payroll Application\n")

    name = input("Employee name: ")

    print("\nEmployment Types:")
    print("1. full_time")
    print("2. part_time")
    print("3. casual")

    employment_type = input("Select employment type: ").lower()

    if employment_type not in EMPLOYMENT_TYPES:
        print("❌ Invalid employment type")
        return

    base_rate = float(input("\nBase hourly rate ($): "))
    hours_worked = float(input("Hours worked: "))

    gross_pay = calculate_gross_pay(
        base_rate, hours_worked, employment_type
    )

    super_amount = calculate_super(gross_pay, employment_type)

    deductions = calculate_deductions()

    net_pay = gross_pay - deductions

    print_payslip(
        name,
        employment_type,
        hours_worked,
        base_rate,
        gross_pay,
        super_amount,
        deductions,
        net_pay
    )


# Run the application
if __name__ == "__main__":
    main()

