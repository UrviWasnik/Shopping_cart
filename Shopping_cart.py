# Objective
# Develop a menu-driven Shopping Cart and Billing System using Python. The program should allow customers to view available products, add products to their cart, view cart details, remove products, and generate the final bill.
# Product Data
# Create a dictionary to store the following product information:
# products = {
#     101: {"name": "Laptop", "price": 45000},
#     102: {"name": "Mouse", "price": 500},
#     103: {"name": "Keyboard", "price": 1200},
#     104: {"name": "Monitor", "price": 8000},
#     105: {"name": "Headphones", "price": 1500}
# }
# Program Requirements
# When the program starts, display the following menu repeatedly:
# ========== SHOPPING CART SYSTEM ==========

# 1. Show Product List
# 2. Add Product to Cart
# 3. View Cart
# 4. Remove Product from Cart
# 5. Generate Bill
# 6. Exit
# Enter your choice:
# Task 1: Show Product List
# •	Display all available products with their product ID, name, and price.
# •	Use a for loop to display the product details.
products = {
    101: {"name": "Laptop", "price": 45000},
    102: {"name": "Mouse", "price": 500},
    103: {"name": "Keyboard", "price": 1200},
    104: {"name": "Monitor", "price": 8000},
    105: {"name": "Headphones", "price": 1500}}
cart={}
def Show_Product_List():
    print("-"*10,"Available Products","-"*10)
    for k,v in products.items():
        print(f"Product id={k} Name={v['name']} Price={v['price']}")
    print("-"*20)

# Task 2: Add Product to Cart
# •	Ask the customer to enter a product ID.
# •	If the product exists, ask for the quantity.
# •	Add the selected product and quantity to the cart.
# •	If the product is already present in the cart, increase its existing quantity.
# •	Display an appropriate message if the product ID is invalid.

def Add_Product():
    print("-"*10,"Add Product to cart","-"*10)
    p_id=int(input("Enter the Product id of Product:"))
    if p_id in products.keys():
        qty=int(input("Enter the quantity of Products:"))
        if qty>0:
            if p_id in cart:
                cart[p_id]["Quantity"]+=qty
            else:
                cart[p_id]={"Quantity":qty}
            print("Product Added to Cart!!!")
        else:
            print("Quantity of Product must be greater than 0.")
    else:
        print("Enter Valid Product id")
    print("-"*20)

# Task 3: View Cart
# •	Display all products added to the cart.
# •	Show product ID, product name, price, quantity, and subtotal.
# •	Calculate the subtotal using the formula:
# Subtotal = Price × Quantity
# •	If the cart is empty, display an appropriate message.

def View_Cart():
    if len(cart)==0:
        print("Your Cart is empty.")
    else:
        print("-"*10,"Cart","-"*10)
        for k,v in cart.items():
            print(f"Product_id={k}")
            print(f"Name={products[k]['name']}")
            price=products[k]['price']
            print(f"Price={price}")
            qty=v['Quantity']
            print(f"Quantity={v['Quantity']}")
            subtotal=price*qty
            print(f"Subtotal={subtotal}")
            print("-"*10)

# Task 4: Remove Product from Cart
# •	Ask the customer to enter the product ID they want to remove.
# •	If the product exists in the cart, remove it.
# •	If the product is not present in the cart, display an appropriate message.
def Remove_Product_from_cart():
    print("-"*10,"Remove Product From Cart","-"*10)
    p_id=int(input("Enter the Product id you want to remove:"))
    if p_id in cart:
        cart.pop(p_id)
        print(f"Product id {p_id} removed successfully from your cart.")
    else:
        print(f"Product id {p_id} not found in your cart.")
    print("-"*20)

# Task 5: Generate Bill
# •	Display all products in the cart with their prices, quantities, and subtotals.
# •	Calculate and display the total amount.
# •	Apply a 10% discount if the total amount is greater than ₹10,000.
# •	If the total amount is ₹10,000 or less, do not apply any discount.
# •	Calculate and display the final payable amount using the formula:
# Final Amount = Total Amount − Discount
# •	If the cart is empty, display a message asking the customer to add products first.
def Generate_Bill():
    print("-"*10,"Bill","-"*10)
    if len(cart)==0:
        print("Cart is empty. Add product in Cart")
    else:
        print("Products:")
        total=0
        for k,v in cart.items():
            print(f"Name: {products[k]['name']}")
            price=products[k]['price']
            print(f"Price: {price}")
            qty=cart[k]['Quantity']
            print(f"Quantity: {qty}")
            subtotal=price*qty
            print(f"Subtotal: {subtotal}")
            total+=subtotal
        print(f"Total Amount: {total}")
        print("-"*10)
        if total>10000:
            discount=total*10/100
            f_total=total-(discount)
            print(f"Discount: {discount}")
            print(f"Final Amount: {f_total}")
        else:
            print(f"Final Amount: {total}")
    print("-"*20)

#When the program starts, display the following menu repeatedly:
# ========== SHOPPING CART SYSTEM ==========

# 1. Show Product List
# 2. Add Product to Cart
# 3. View Cart
# 4. Remove Product from Cart
# 5. Generate Bill
# 6. Exit
# Enter your choice:
def main():
    while True:
        print("="*10,"SHOPPING CART SYSTEM","="*10)
        print("""1. Show Product List
2. Add Product to Cart
3. View Cart
4. Remove Product from Cart
5. Generate Bill
6. Exit""")
        ch=int(input("Enter your choice: "))
        if ch==1:
            Show_Product_List()
        elif ch==2:
            Add_Product()
        elif ch==3:
            View_Cart()
        elif ch==4:
            Remove_Product_from_cart()
        elif ch==5:
            Generate_Bill()
        # Task 6: Exit
        # •	Display a thank-you message.
        # •	Terminate the program using the break statement.
        elif ch==6:
            print("Thank you for visiting!!")
            break
        else:
            print("Enter the valid Choice!!")
main()