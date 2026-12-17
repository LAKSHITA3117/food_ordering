menu={"Burger":120,"Pizza":250,"Sandwich":90,"Pasta":180,"Coffee":60}; cart={}
while True:
    print("\nMENU",menu,"\n1 Add 2 Cart 3 Checkout 4 Exit")
    c=input("Choice: ")
    if c=="1":
        item=input("Item: ").title()
        if item not in menu: print("Not on menu."); continue
        try:
            q=int(input("Quantity: "))
            if q<1: raise ValueError
            cart[item]=cart.get(item,0)+q
        except ValueError: print("Enter a positive whole number.")
    elif c=="2":
        for k,v in cart.items(): print(k,v,"=",menu[k]*v)
        print("Total:",sum(menu[k]*v for k,v in cart.items()))
    elif c=="3":
        print("Order total:",sum(menu[k]*v for k,v in cart.items())); cart.clear()
    elif c=="4": break
    else: print("Invalid choice.")
