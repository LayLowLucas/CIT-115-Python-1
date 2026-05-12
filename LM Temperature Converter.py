
"LM - Temperature Converter"

def fCelsiusToFahrenheit(fTempC):
    """Convert Celsius to Fahrenheit."""
    return (fTempC * 9.0 / 5.0) + 32.0

def fFahrenheitToCelsius(fTempF):
    """Convert Fahrenheit to Celsius."""
    return (fTempF - 32.0) * 5.0 / 9.0

def main():
    try:
        print("=== LM Temperature Converter ===")
        print("1. Celsius to Fahrenheit")
        print("2. Fahrenheit to Celsius")

        sChoice = input("Enter choice (1 or 2): ").strip()

        if sChoice == "1":
            sInput = input("Enter temperature in Celsius: ").strip()
            fTempC = float(sInput)
            fTempF = fCelsiusToFahrenheit(fTempC)
            print(f"{fTempC:.2f}°C = {fTempF:.2f}°F")
        else:
            if sChoice == "2":
                sInput = input("Enter temperature in Fahrenheit: ").strip()
                fTempF = float(sInput)
                fTempC = fFahrenheitToCelsius(fTempF)
                print(f"{fTempF:.2f}°F = {fTempC:.2f}°C")
            else:
                print("Invalid choice. Please enter 1 or 2.")

    except ValueError:
        print("Invalid input. Please enter a valid number.")

if __name__ == "__main__":
    main()
