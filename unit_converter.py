def km_to_miles(km):
    return km * 0.621371


def miles_to_km(miles):
    return miles / 0.621371

def kg_to_grams(kg):
    return kg * 1000


def grams_to_kg(grams):
    return grams / 1000


def celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32


def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5 / 9

def show_menu():
    print("\n===== UNIT CONVERTER =====")
    print("1. Kilometres to Miles")
    print("2. Miles to Kilometres")
    print("3. Kilograms to Grams")
    print("4. Grams to Kilograms")
    print("5. Celsius to Fahrenheit")
    print("6. Fahrenheit to Celsius")
    print("7. Exit")


while True:

    show_menu()

    choice = input("Enter your choice (1-7): ").strip()

    if choice == "7":
        print("Thank you for using Unit Converter!")
        break

    try:

        if choice == "1":
            km = float(input("Enter kilometres: "))
            if km < 0:
                print("Please enter a non-negative value.")
            else:
                result = km_to_miles(km)
                print("Miles:", format(result, ".2f"))

        elif choice == "2":
            miles = float(input("Enter miles: "))
            if miles < 0:
                print("Please enter a non-negative value.")
            else:
                result = miles_to_km(miles)
                print("Kilometres:", format(result, ".2f"))

        elif choice == "3":
            kg = float(input("Enter kilograms: "))
            if kg < 0:
                print("Please enter a non-negative value.")
            else:
                result = kg_to_grams(kg)
                print("Grams:", format(result, ".2f"))

        elif choice == "4":
            grams = float(input("Enter grams: "))
            if grams < 0:
                print("Please enter a non-negative value.")
            else:
                result = grams_to_kg(grams)
                print("Kilograms:", format(result, ".2f"))

        elif choice == "5":
            celsius = float(input("Enter Celsius: "))
            result = celsius_to_fahrenheit(celsius)
            print("Fahrenheit:", format(result, ".2f"))

        elif choice == "6":
            fahrenheit = float(input("Enter Fahrenheit: "))
            result = fahrenheit_to_celsius(fahrenheit)
            print("Celsius:", format(result, ".2f"))

        else:
            print("Invalid choice! Please select 1 to 7.")

    except ValueError:
        print("Invalid input! Please enter a valid number.")
