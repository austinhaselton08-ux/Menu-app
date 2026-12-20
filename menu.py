import json
menu = {
  "Chocolate cake": 12,
  "Lemon tart": 10,
  "Coffee": 5,
  "Milkshake": 8
}
order = {
}

def main():
  while True:
    print()
    print("1. Add order")
    print("2. Remove order")
    print("3. View order")
    print("4. Exit")
    print()
    mainChoice = int(input("Please Choose an action: 1 , 2 , 3 or 4: "))
    print()
    if mainChoice == 1:
      add()
    elif mainChoice == 2:
      remove()
    elif mainChoice == 3:
      view()
    elif mainChoice == 4:
      print("Cya!")
      break
    else:
      print("Please Choose 1 , 2 , 3, or 4!")



def add():
  names = list(menu)
  print("Menu:")
  print()
  for index, (name , price) in enumerate(menu.items(), start=1):
    print(f"{index}, {name}: {price:.2f}")
  while True:
    choice = (input("\nChoose an item number (or 'done' to finish.): "))
    if (choice.lower()) == 'done':
      print("Ordering done.")
      break
    try:
      name = names[int(choice) - 1]
      quantity = int(input("How many? "))
    except (ValueError , IndexError):
      print("Please enter a valid number.")
      return
      
    order[name] = order.get(name , 0) + quantity
    print(f"Added {quantity} x {name} to order.")
    view()

def remove():
  if not order:
    print("Your order is empty.")
    return

  while True:
    if not order:
      print("Your order is now empty.")
      break

    orderNames = list(order)
    for index, (name, quantity) in enumerate(order.items(), start=1):
      print(f"{index}. {name}: {quantity}")

    removeChoice = input("Choose an item to remove (or 'done' to exit): ")
    if removeChoice.lower() == "done":
      print("\nRemoving done.")
      break

    try:
      number = int(removeChoice)
      removeQuantity = int(input("Remove how many? "))
    except ValueError:
      print("Please enter whole numbers.")
      continue

    if not 1 <= number <= len(orderNames) or removeQuantity < 1:
      print("Please enter a valid item and quantity.")
      continue

    removeName = orderNames[number - 1]
    if removeQuantity > order[removeName]:
      print("You can't remove more than you ordered.")
      continue

    order[removeName] -= removeQuantity
    if order[removeName] == 0:
      del order[removeName]
    print(f"Removed {removeQuantity} x {removeName}.")

def view():
  if not order:
    print("Your order is empty.")
    return

  total = 0
  for name, quantity in order.items():
    cost = menu[name] * quantity
    total += cost
    print(f"{quantity} x {name}: ${cost:.2f}")
  print(f"\nTotal: ${total:.2f}")

def save_order():
  with open("receipt.txt", "w") as file:
    for name, quantity in order.items():
      file.write(f"{name},{quantity}\n")

def load_order():
  try:
    with open("receipt.txt", "r") as file:
      for line in file:
        line = line.strip()
        if line == "":
          continue
        name, quantity = line.split(",")
        order[name] = int(quantity)
  except FileNotFoundError:
    pass


load_order()
main()
save_order()























    



    


