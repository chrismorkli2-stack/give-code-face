# AI Use

## Part 1: Prompts I gave Claude to create the Lovable prompt

### Prompt 1 (original request)

````
```python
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
```

this is my code for a trotro fare calculator I need you to give me a prompt to put in lovable to create a front end without touching my code
````

### Prompt 2 (correction)

I attached a screenshot of the program running in VS Code (23 km, peak, student, output "The fare is: GHS12.96") and wrote:

> but it prints the fare

### Prompt 3 (complete code)

````
```python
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
```

complete code now redo the prompt
````

## Part 2: Prompt Claude created, which I put in Lovable

```text
Build a clean, mobile-first web app called "Trotro Fare Calculator" for passengers in Ghana. It is a front end only (no backend). Do not modify, rewrite, or "improve" any fare logic. Replicate the logic below exactly, and treat the Python code as the single source of truth.

INPUTS
1. Distance in kilometers: number input.
2. Is it peak time?: Yes / No toggle or segmented control.
3. Are you a student?: Yes / No toggle or segmented control.
4. A "Calculate Fare" button.

VALIDATION (use these exact messages)
- If distance is empty or <= 0, show: "Error: Distance must be more than 0"
- If peak time or student status has not been selected, show: "Error: Type yes or no"
Show errors in a clear red inline alert under the form. Do not show a result when there is an error.

FARE LOGIC (replicate exactly)
- Base fare:
  - distance <= 5 km → 5.00
  - distance <= 15 km → 9.00
  - otherwise → 12.00
- If peak time is "yes": fare = fare * 1.20
- If student is "yes": fare = fare * 0.90 (applied after the peak multiplier)

OUTPUT
- Show the final fare in a large, prominent result card with the text "The fare is: GHS12.96" (using the calculated value, formatted to 2 decimal places, with the "GHS" prefix and no space, exactly as in the Python output).
- Below it, show a small breakdown: base fare, peak surcharge (+20%) if applied, and student discount (-10%) if applied.

REFERENCE PYTHON (do not change, for logic reference only)
distance = float(input("Enter the distance in kilometers: "))

if distance <= 0:
    print("Error: Distance must be more than 0")
else:
    peak = input("Is it peak time? (yes/no): ").strip().lower()
    student = input("Are you a student? (yes/no): ").strip().lower()

    if peak not in ("yes", "no") or student not in ("yes", "no"):
        print("Error: Type yes or no")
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

        print(f"The fare is: GHS{fare:.2f}")

DESIGN
- Friendly, modern look with a warm yellow and green palette inspired by Ghanaian trotros.
- Centered card layout, rounded corners, generous spacing, large tap targets.
- A small bus or trotro icon in the header and a short tagline: "Know your fare before you board."
- Fully responsive, with light and dark mode support.
- A "Reset" button to clear the form.

Keep it to a single page with simple, readable components.
```