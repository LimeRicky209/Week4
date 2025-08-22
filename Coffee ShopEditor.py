while True:
    menu_items = ["coffee", "latte", "champagne"]
    print("Our menu:", menu_items)

    print("Welcome to the Python Coffee Shop!")
     
    customer_name = input("What is your name? ")
    print("Hello, " + customer_name + "! Let's order some coffee.")
     
    price_coffee = 3.50
    price_latte = 4.00
    price_champagne= 10.00
     
    print("Coffee: $" + str(price_coffee))
    print("Latte: $" + str(price_latte))
    print("Champagne: $" + str(price_champagne))
     
    choice = input("What would you like to order? (coffee/latte/champagne): ")
     
    if choice == "coffee":
         cost = price_coffee
    elif choice == "latte":
         cost = price_latte
    elif choice == "champagne":
        cost = price_champagne
        
    else:
         print("Sorry, we do not have that.")
         cost = 0
     
    quantity = int(input("How many cups would you like? "))
     
    total_cost = cost * quantity
     
    if quantity > 1:
        print("You get a discount of $1.00!")
        total_cost -= 1.00

    studentdiscount=input("Are you a student?")
    if studentdiscount == "yes":
        total_cost = 0.9*total_cost

     
    print("Your total is: $" + str(total_cost))


    moreorder= input("Would you like another item?")
    if moreorder == "no":
        print("Thank you, " + customer_name + "! Please come again.")
        break

 
 




