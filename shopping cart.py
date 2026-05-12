def  add_item(cart):
      
       product=input("enter the name of product : ")
       quantity=int(input("enter the quantity of the product : "))
       cost=int(input("enter the price of product : "))
       mac={
              "name": product ,
              "no.of":quantity ,
              "price":cost }
       cart.append(mac)
       
def remove_item(cart):
       name=input("enter the name of the product you want to remove: ")
       for i,item in enumerate(cart):
              if(item["name"].lower()==name.lower()):
                 cart.pop(i)
    

def  view_item(cart):
       print(f"\n {'Item':<12} {'price':>8}{'quantity':>5}{'subtotal':>10}")
       print("-"*35)
       for i in cart:
          subtotal= i["price"] * i["no.of"]
          subtotal = i["price"] * i["no.of"]
          print(f"\n{i["name"]:<12} {i["price"]:>8} {i["no.of"]:>5} {subtotal:>10}")

cart=[]
while(True):
        print("\n===== Shopping Cart =====")
        print("1. Add item")
        print("2. Remove item")
        print("3. View cart")
        print("4. Exit")
        choice = int(input("Enter choice: "))
        if(choice==1):
                add_item(cart)
        elif(choice==2):
                remove_item(cart)
        elif(choice==3):
                view_item(cart)
        
        elif(choice==4):
                break
        else:
            print("invalid input")
