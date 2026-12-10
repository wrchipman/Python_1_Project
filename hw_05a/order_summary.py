customer = input("Customer name: ")
items = int(input("Number of items: "))
total = int(input("Order total: "))

if customer == "":
    print("Warning: No customer name provided.")
else:
    if total > 100:
        print("*** FREE SHIPPING ***")
    print(f"Customer: {customer}")
    print(f"Items: {items}")
    print(f"Total: ${total}")
    if items > 10:
        print("Note: Large order, double-check the packing slip.")
