# Ahmed

name = input("Name: ")
if not name:
    print("Please type your name")
    name = "Customer"
total_text = input("Shopping total: ")
total = float(total_text)

if total <= 0:
    print("Invalid amount")
else:
    if total >= 5000:
        rate = 0.10
    elif total >= 2000:
        rate = 0.05
    else:
        rate = 0.0
        
    member = input("Member? (yes/no): ")
    if member == "yes":
        rate = rate + 0.02
        
    final = total - (total * rate)
    percentage = round(rate * 100)
    
    print("Customer:", name)
    print("Discount:", percentage, "%")
    print("To pay:", round(final, 2))
    
    delivery = "Free delivery" if final >= 3000 else "Delivery costs 200"
    print(delivery)

if total == 5000:
    pass