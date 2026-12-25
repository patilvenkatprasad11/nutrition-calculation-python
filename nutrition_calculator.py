# Nutrition Calculation Project
# Calculates daily calories and macronutrients

def calculate_nutrition():
    print("===== NUTRITION CALCULATOR =====")

    try:
        name = input("Enter your name: ")
        age = int(input("Enter your age: "))
        gender = input("Enter gender (male/female): ").lower()
        weight = float(input("Enter weight in kg: "))
        height = float(input("Enter height in cm: "))

        print("\nActivity Levels:")
        print("1. Sedentary")
        print("2. Lightly active")
        print("3. Moderately active")
        print("4. Very active")
        print("5. Extra active")

        activity = int(input("Choose activity level (1-5): "))

        activity_levels = {
            1: 1.2,
            2: 1.375,
            3: 1.55,
            4: 1.725,
            5: 1.9
        }

        # Validate input
        if age < 18 or weight <= 0 or height <= 0:
            print("Enter valid adult age, weight and height.")
            return

        if gender not in ["male", "female"]:
            print("Enter male or female.")
            return

        if activity not in activity_levels:
            print("Invalid activity level.")
            return

        # Calculate Basal Metabolic Rate (BMR)
        if gender == "male":
            bmr = (10 * weight) + (6.25 * height) - (5 * age) + 5
        else:
            bmr = (10 * weight) + (6.25 * height) - (5 * age) - 161

        # Calculate daily maintenance calories
        calories = bmr * activity_levels[activity]

        # Calculate macronutrients
        protein = (calories * 0.30) / 4
        carbohydrates = (calories * 0.40) / 4
        fats = (calories * 0.30) / 9

        # Display results
        print("\n===== NUTRITION REPORT =====")
        print("Name:", name)
        print(f"BMR: {bmr:.2f} kcal")
        print(f"Daily Calories: {calories:.2f} kcal")
        print(f"Protein: {protein:.2f} grams")
        print(f"Carbohydrates: {carbohydrates:.2f} grams")
        print(f"Fats: {fats:.2f} grams")

        print("\nThese values are general estimates.")
        print("Consult a qualified professional for personal dietary advice.")

    except ValueError:
        print("Invalid input. Please enter correct values.")


if __name__ == "__main__":
    calculate_nutrition()
