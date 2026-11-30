age = int(input("Enter your age: "))

while age < 0:
    print("Invalid age")
    age = int(input("Enter your age again: "))

print(f"You are {age} years old")