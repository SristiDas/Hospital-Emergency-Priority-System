age = int(input("Enter patient age: "))
temperature = float(input("Enter body temperature in Fahrenheit: "))
heart_rate = int(input("Enter heart rate: "))
oxygen = float(input("Enter oxygen saturation: "))

priority = "Normal"

if oxygen < 90:
    priority = "Critical"
    print("Patient condition: Critical")

else:

    if temperature < 98:
        print("Low temperature")
        priority = "Normal"

    elif temperature <= 100:
        print("Normal temperature")
        priority = "Normal"

    elif temperature <= 102:
        print("Fever")
        priority = "Normal"

        if heart_rate > 120:
            priority = "High"

    else:
        print("High fever")
        priority = "High"

    if age > 60:

        if priority == "Normal":
            priority = "High"

        elif priority == "High":
            priority = "Critical"

print("Final priority:", priority)


print()
