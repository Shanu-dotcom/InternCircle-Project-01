"""
InternCircle Project 01
Interactive Calculator & Unit Converter

A beginner-friendly command-line program for arithmetic, unit conversion,
and currency conversion using an exchange rate entered by the user.
"""

# Conversion factors are kept in one place for easy updates.
CONVERSION_FACTORS = {
    "km_to_miles": 0.621371,
    "kg_to_pounds": 2.20462,
}


def read_number(prompt):
    """Read a number safely; keep asking until the input is valid."""
    while True:
        raw_value = input(prompt).strip()
        try:
            return float(raw_value)
        except ValueError:
            print("Invalid input. Please enter a number (for example, 12 or 3.5).")


def add(a, b):
    """Return the sum of two numbers."""
    return a + b


def subtract(a, b):
    """Return the difference between two numbers."""
    return a - b


def multiply(a, b):
    """Return the product of two numbers."""
    return a * b


def divide(a, b):
    """Divide two numbers safely."""
    if b == 0:
        return None
    return a / b


def km_to_miles(kilometers):
    """Convert kilometers to miles."""
    return kilometers * CONVERSION_FACTORS["km_to_miles"]


def miles_to_km(miles):
    """Convert miles to kilometers."""
    return miles / CONVERSION_FACTORS["km_to_miles"]


def celsius_to_fahrenheit(celsius):
    """Convert Celsius to Fahrenheit."""
    return (celsius * 9 / 5) + 32


def fahrenheit_to_celsius(fahrenheit):
    """Convert Fahrenheit to Celsius."""
    return (fahrenheit - 32) * 5 / 9


def kg_to_pounds(kilograms):
    """Convert kilograms to pounds."""
    return kilograms * CONVERSION_FACTORS["kg_to_pounds"]


def pounds_to_kg(pounds):
    """Convert pounds to kilograms."""
    return pounds / CONVERSION_FACTORS["kg_to_pounds"]


def currency_converter():
    """Convert an amount using an exchange rate supplied by the user."""
    print("\n--- Currency Converter ---")
    amount = read_number("Enter the amount: ")
    source_currency = input("Enter source currency (e.g., INR): ").strip().upper()
    target_currency = input("Enter target currency (e.g., USD): ").strip().upper()

    if not source_currency or not target_currency:
        print("Currency names cannot be empty.")
        return

    exchange_rate = read_number(
        f"Enter the exchange rate (1 {source_currency} = ? {target_currency}): "
    )
    if exchange_rate <= 0:
        print("Exchange rate must be greater than zero.")
        return

    converted_amount = amount * exchange_rate
    print(
        f"{amount:.2f} {source_currency} = "
        f"{converted_amount:.2f} {target_currency}"
    )
    print("Note: The exchange rate was entered by you; it is not a live rate.")


def unit_converter():
    """Display the unit-conversion menu and perform the selected conversion."""
    while True:
        print("\n--- Unit Converter ---")
        print("1. Kilometers to Miles")
        print("2. Miles to Kilometers")
        print("3. Celsius to Fahrenheit")
        print("4. Fahrenheit to Celsius")
        print("5. Kilograms to Pounds")
        print("6. Pounds to Kilograms")
        print("7. Back to Main Menu")

        choice = input("Choose a conversion (1-7): ").strip()

        if choice == "7":
            break
        elif choice == "1":
            value = read_number("Enter kilometers: ")
            print(f"{value:.2f} km = {km_to_miles(value):.2f} miles")
        elif choice == "2":
            value = read_number("Enter miles: ")
            print(f"{value:.2f} miles = {miles_to_km(value):.2f} km")
        elif choice == "3":
            value = read_number("Enter temperature in Celsius: ")
            print(f"{value:.2f} C = {celsius_to_fahrenheit(value):.2f} F")
        elif choice == "4":
            value = read_number("Enter temperature in Fahrenheit: ")
            print(f"{value:.2f} F = {fahrenheit_to_celsius(value):.2f} C")
        elif choice == "5":
            value = read_number("Enter kilograms: ")
            print(f"{value:.2f} kg = {kg_to_pounds(value):.2f} pounds")
        elif choice == "6":
            value = read_number("Enter pounds: ")
            print(f"{value:.2f} pounds = {pounds_to_kg(value):.2f} kg")
        else:
            print("Invalid choice. Please select an option from 1 to 7.")


def main():
    """Run the main menu until the user chooses to quit."""
    while True:
        print("\n========================================")
        print("     INTERACTIVE CALCULATOR")
        print("        & UNIT CONVERTER")
        print("========================================")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Unit Converter")
        print("6. Currency Converter")
        print("7. Quit")

        choice = input("Choose an option (1-7): ").strip()

        if choice == "7":
            print("Thank you for using the calculator. Goodbye!")
            break

        elif choice in ("1", "2", "3", "4"):
            first_number = read_number("Enter the first number: ")
            second_number = read_number("Enter the second number: ")

            if choice == "1":
                result = add(first_number, second_number)
                print(f"Result: {result:g}")
            elif choice == "2":
                result = subtract(first_number, second_number)
                print(f"Result: {result:g}")
            elif choice == "3":
                result = multiply(first_number, second_number)
                print(f"Result: {result:g}")
            else:
                result = divide(first_number, second_number)
                if result is None:
                    print("Cannot divide by zero. Please try again.")
                else:
                    print(f"Result: {result:g}")

        elif choice == "5":
            unit_converter()

        elif choice == "6":
            currency_converter()

        else:
            print("Invalid choice. Please pick a number from 1 to 7.")


if __name__ == "__main__":
    main()
