def convert_temperature(value, from_unit, to_unit):
    """Convert temperature between Celsius, Fahrenheit, and Kelvin."""
    # Convert from any unit to Celsius
    if from_unit == "C":
        celsius = value
    elif from_unit == "F":
        celsius = (value - 32) * 5 / 9
    elif from_unit == "K":
        celsius = value - 273.15
    else:
        # This should never happen due to get_unit validation
        raise ValueError("Invalid 'from' unit. Use C, F, or K.")

    # Convert Celsius to target unit
    if to_unit == "C":
        result = celsius
    elif to_unit == "F":
        result = (celsius * 9 / 5) + 32
    elif to_unit == "K":
        result = celsius + 273.15
    else:
        # This should never happen due to get_unit validation
        raise ValueError("Invalid 'to' unit. Use C, F, or K.")

    return result, celsius


def temperature_tips(celsius):
    """Give practical tips based on the Celsius temperature."""
    if celsius < 0:
        return "❄️ It's freezing! Stay indoors if possible."
    elif 0 <= celsius < 10:
        return "🧥 Cold weather! Wear a jacket or sweater."
    elif 10 <= celsius < 20:
        return "🌤️ Cool and comfortable weather."
    elif 20 <= celsius < 30:
        return "☀️ Pleasant and warm. Perfect for outdoor activities."
    elif 30 <= celsius < 40:
        return "🥵 Hot day! Stay hydrated and wear light clothes."
    else:
        return "🔥 Extremely hot! Stay indoors and drink plenty of water."


def get_unit(prompt):
    """Ask user for unit until a valid one (C/F/K) is entered."""
    while True:
        unit = input(prompt).strip().upper()
        if unit in ("C", "F", "K"):
            return unit
        else:
            print("❌ Invalid unit! Please enter C, F, or K.")


def main():
    print("🌡️ Temperature Converter (Celsius ↔ Fahrenheit ↔ Kelvin)")
    print("----------------------------------------------------------")

    while True:
        try:
            # Get temperature value
            value = float(input("\nEnter the temperature value: "))

            # Get valid units from user
            from_unit = get_unit("Convert from (C/F/K): ")
            to_unit = get_unit("Convert to (C/F/K): ")

            # Perform conversion
            result, celsius = convert_temperature(value, from_unit, to_unit)

            # Display result and tip
            print(f"\n✅ {value}°{from_unit} = {result:.2f}°{to_unit}")
            print(f"💡 Tip: {temperature_tips(celsius)}")

        except ValueError:
            print("❌ Invalid temperature! Please enter a numeric value.")
        except Exception as e:
            print(f"Unexpected error: {e}")

        # Ask to continue or exit
        while True:
            choice = input("\nDo you want to convert another temperature? (yes/no): ").strip().lower()
            if choice in ("yes", "y"):
                break  # Continue main loop
            elif choice in ("no", "n"):
                print("\n👋 Exiting Temperature Converter. Stay comfortable!")
                return
            else:
                print("❌ Invalid input! Please type 'yes' or 'no'.")


if __name__ == "__main__":
    main()
