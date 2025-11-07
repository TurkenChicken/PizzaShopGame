

#Pizza Shop Idea

print("""Hello!
         Welcome to your pizza shop, Mozerella Sauze!""")
name = input("What is your name? ")
print(name)
print(f"""Oh? It's {name}?""")
print(f"Hello, {name}!")

valid_colors = ["red","orange","yellow","green","blue","purple"]

while True:
    question = input("What is your favorite color for the pizza restaurant? (Red, Orange, Yellow, Green, Blue, Purple) ")
    print(question)
    color = question.lower()
    if color in valid_colors:
        print(f"Okay you want the color {color}!")
        break
    else: 
        print("Sorry that's not one of the listed colors. Please try again!")

while True:
    favorite_color = input("What's your favorite color? (Red, Orange, Yellow, Green, Blue, Purple) ")
    print(favorite_color)
    color = question.lower()
    if color in valid_colors:
        print(f"Okay you want the color {color}!")
        break
    else:
        print("Sorry that is not one of the listed colors. Please try again!")


import keyboard
import random
import time

customers = ["Alice", "John", "Bob", "Terrance", "Macy", "Charles", "Allie", "Debbie", "Tom"]

Print("""Welcome to your Pizza Shop!
      My name is Henry, and I will help you today.
      To talk to customers, press the bottom arrow 
      key on your keyboard.""")

while True:
    if keyboard.is_pressed("down"):
        customer = random.choice(customers)
        print(f"You are now speaking with {customers}.")
        time.sleep(0.3)
    elif keyboard.is_pressed("esc"):
        print("Goodbye!")
        break


