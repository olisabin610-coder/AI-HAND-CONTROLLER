name = input("What's your name? ")
bill = float(input("Bill amount: "))
tip_percent = float(input("Tip percent (just the number): "))

tip = bill * tip_percent / 100
total = bill + tip

print("Hi", name + "!")
print("Tip:", round(tip, 2))
print("Total:", round(total, 2))

