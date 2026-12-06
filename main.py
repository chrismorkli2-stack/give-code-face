#Ask the user for the distance in kilometers
distance = float(input("Enter the distance in kilometers: "))

# Check if the distance is valid
if distance<= 0:
    print("Error: Distance must be more than 0")

# Ask for peak time and student status
else:
    peak = input("Is it peak time? (yes/no): ").strip().lower()
    student = input("Are you a student? (yes/no): ").strip().lower()

    # Validate the inputs for peak time and student status
    if peak not in ("yes", "no") or student not in ("yes", "no"):
        print("Error: Type yes or no")

    # Calculate the fare based on the distance, peak time, and student status    
    else:
        if distance <= 5:
            fare = 5.00
        elif distance <= 15:
            fare = 9.00
        else:
            fare = 12.00

        if peak == "yes":
            fare = fare * 1.20

        if student == "yes":
            fare = fare * 0.90

        # Display the final fare
        print(f"The fare is: GHS{fare:.2f}")