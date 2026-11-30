def greetings():
    print("Hi")

# greetings()

def greetings2(name):
    print(f"Hi {name}")

# greetings2("Ihuoma")
# greetings2("Chinwizu")
# greetings2("Chiwendu")

def greetings3(name,greeting):
    print(f"{greeting}, {name}")

# greetings3(greeting="Kedu",name="Chinemelum")
# greetings3("Ihuoma","Hello")
# greetings3("Udoka","Hey")
# greetings3("Good morning","Udoka")

def addition(a,b):
    result = a + b
    result2 = a * b
    return result, result2

result1 = addition(2,4)


print(f"Result1: {result1}")