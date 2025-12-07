def getValidQuantity():
    while True:
        try:
            global quantity
            quantity = int(input("How many quantities you want to buy? :\n"))
            if quantity <= 0:
                print("Enter valid quantity")
            else:
                return quantity
        except ValueError:
            print("You have entered invalid quantity.Please try again")

def addItems():
    
    global items
    items = {
        "Vegetables" : ["Ladyfinger","Brinjal","Pumpkin","Potato"],
        "Fruits" : ["Apple","Orange","Banana","Mango"],
        "Sweets" : ["Rasmalayi","Gulabjamun","Rasgulla","Laddu"]
    }

    global items_prices
    items_prices = {
        "Vegetables" : {"Ladyfinger" : 30,"Brinjal" : 40,"Pumpkin" : 25,"Potato" : 30},
        "Fruits" : {"Apple" : 40,"Orange" : 30,"Banana" : 60,"Mango" : 70},
        "Sweets" : {"Rasmalayi" : 100,"Gulabjamun" : 120,"Rasgulla" : 140,"Laddu" : 150}
    }

    global cart
    cart = {}

    while True:
            print("Categories Available : Vegetables, Fruits, Sweets")
            category = input("enter the category to buy from (or 'done' to finish). :\n").strip().title()
            if category == "Done":
                break
            elif category in items:
                print(f"Availables {category} : {", ".join(items[category])}")
                item = input(f"Enter the {category[:-1]} you want to buy. :\n").strip().title()

                if not category:
                    print("You must enter a Category.")

                if item in items[category]:
                    quantity = getValidQuantity()
                    if item not in cart:
                        cart[item] = 0
                        cart[item] += quantity
                else:
                    print(f"{item.title()} is not avilable in {category}.")
            else:
                print("Invalid category.Please choose from Vegetables, Fruits, Sweets.")
    return cart, items_prices, items     

def applyDiscount():
    discount_rates = {
        "Vegetables" : 0.10,
        "Fruits" : 0.15,
        "Sweets" : 0.20
    }

    total_cost = 0

    for item, quantity in cart.items():

        for category, item_list in items.items():

            if item in item_list:
                discount_rate = discount_rates[category]
                price = items_prices[category][item]
                
                item_total  = price * quantity
                discounted_total = item_total * (1 - discount_rate)

                total_cost += discounted_total

        print(f"{item} * {quantity} = {discounted_total}")

    print(f"\nTotal Cost after Discounts : {total_cost}")

def main():

    cart, items, items_prices = addItems()

    if cart:
        applyDiscount()

    else:
        print("Your cart is Empty. No itmes to Calculate.")
   
if __name__ == "__main__":
    main()