import math

print("======= Astronomy Calculator =======")
running = True

while running:
    try:
        mass = float(input("Enter your mass on Earth (in kg): "))
        if mass <= 0 or math.isinf(mass) or math.isnan(mass):
            print("Mass must be a positive number. Please try again.")
            continue
        break
    except ValueError:
        print("Invalid input. Please enter a positive numeric value for mass.")
        
planets = {
    "mercury": 0.38,
    "venus": 0.91,
    "mars": 0.38,
    "jupiter": 2.36,
    "saturn": 0.91,
    "uranus": 0.89,
    "neptune": 1.12
}
while running:
    choice = input("In which planet would you like to know your weight?\n"
        "Mercury\n"
        "Venus\n"
        "Mars\n"
        "Jupiter\n"
        "Saturn\n"
        "Uranus\n"
        "Neptune\n"
        "Enter the name of the planet: ").strip().lower()
    
    while choice not in planets:
        print("Invalid planet name. Please try again.")
        choice = input("In which planet would you like to know your weight? ").strip().lower()

    print(f"Your weight on {choice.title()} would be: {mass * planets[choice]:.2f} kg")

    repeat = input("Would you like to calculate your weight on another planet? (yes/no): ").strip().lower()
    if repeat == "yes":
        continue
    elif repeat == "no":
        running = False
        print("Thank you for using the Astronomy Calculator!")
    while repeat not in ["yes", "no"]:
        print("Invalid input. Please enter 'yes' or 'no'.")
        repeat = input("Would you like to calculate your weight on another planet? (yes/no): ").strip().lower()
        if repeat == "yes":
            break
        elif repeat == "no":
            running = False
            print("Thank you for using the Astronomy Calculator!")