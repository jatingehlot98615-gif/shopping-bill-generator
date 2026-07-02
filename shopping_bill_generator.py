# ==========================================================
# Project Name : Shopping Bill Generator
# Developer    : Jatin Gehlot
# Language     : Python
# Description  : A shopping bill generator using Python
#                Functions, Loops, Conditions and f-strings.
# ==========================================================

print("---------------------------------------------------------- THE SHOPKEEPER ----------------------------------------------------------")

# Function to display the product menu
def shop():
    print("1. Rice  : ₹50")
    print("2. Sugar : ₹45")
    print("3. Milk  : ₹30")
    print("4. Bread : ₹40")
    print("5. Egg   : ₹8")
    print("6. Exit")


# Ask the user whether they want to continue
choice = input("Are you ready for bill (y/n): ").lower()

# Variables to store total bill
total_bill = 0  

# Variables to store quantities of each product
rice_qty = 0
sugar_qty = 0
milk_qty = 0
bread_qty = 0
egg_qty = 0


# Start shopping if user enters 'y'
if choice == "y":

    while True:

        # Display product menu
        shop()

        # Take product choice from the user
        choose = input("Choose from above menu: ")

        # ---------------- Rice ----------------
        if choose == "1":
            qty = int(input("Enter the quantity of Rice: "))
            rice_qty += qty
            pay = 50 * qty
            total_bill += pay
            print(f"Rice Total = ₹{pay}")

        # ---------------- Sugar ----------------
        elif choose == "2":
            qty = int(input("Enter the quantity of Sugar: "))
            sugar_qty += qty
            pay = 45 * qty
            total_bill += pay
            print(f"Sugar Total = ₹{pay}")

        # ---------------- Milk ----------------
        elif choose == "3":
            qty = int(input("Enter the quantity of Milk: "))
            milk_qty += qty
            pay = 30 * qty
            total_bill += pay
            print(f"Milk Total = ₹{pay}")

        # ---------------- Bread ----------------
        elif choose == "4":
            qty = int(input("Enter the quantity of Bread: "))
            bread_qty += qty
            pay = 40 * qty
            total_bill += pay
            print(f"Bread Total = ₹{pay}")

        # ---------------- Egg ----------------
        elif choose == "5":
            qty = int(input("Enter the quantity of Egg: "))
            egg_qty += qty
            pay = 8 * qty
            total_bill += pay
            print(f"Egg Total = ₹{pay}")

        # ---------------- Generate Bill ----------------
        elif choose == "6":

            # Take customer name
            user_name = input("Enter Customer Name: ")

            # Print bill heading
            print("\n======================================================")
            print("===================== SHOP BILL ======================")
            print("======================================================")

            print(f"Customer Name : {user_name}")
            print("------------------------------------------------------")

            # Display purchased items
            print(f"Rice   : {rice_qty} x 50 = ₹{rice_qty * 50}")
            print(f"Sugar  : {sugar_qty} x 45 = ₹{sugar_qty * 45}")
            print(f"Milk   : {milk_qty} x 30 = ₹{milk_qty * 30}")
            print(f"Bread  : {bread_qty} x 40 = ₹{bread_qty * 40}")
            print(f"Egg    : {egg_qty} x 8  = ₹{egg_qty * 8}")

            print("------------------------------------------------------")

            # Display subtotal
            print(f"Subtotal : ₹{total_bill}")

            # Apply 10% discount if bill is ₹500 or more
            if total_bill >= 500:
                discount = total_bill * 0.10
            else:
                discount = 0

            # Calculate final bill
            final_bill = total_bill - discount

            # Display discount and final bill
            print(f"Discount : ₹{discount:.2f}")
            print(f"Final Bill : ₹{final_bill:.2f}")

            print("======================================================")
            print("      Thank You for Shopping! 😊")
            print("           Visit Again 🙏")
            print("======================================================")

            # Exit the program
            break

        # Invalid menu option
        else:
            print("❌ Invalid Choice! Please try again.")

# If user doesn't want to shop
else:
    print("Thank You! Visit Again 😊")