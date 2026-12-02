# A function is a reusuable block of code.

# def greeting():
#     print("Hi there!")


# greeting()

#Function with argument
def greeting(name):
    print(f"Hi {name}")

# greeting("Chinwizu")
# greeting("Chiwendu")
# greeting("Ihuoma")

def describe_pet(name,animal):
    print(f"{name} is a/an {animal}")

# describe_pet("Tinubu","bat")
# describe_pet("Soludo","rat")
# describe_pet("rat","Soludo")
# describe_pet(animal="rat", name="Soludo")

#A function that returns a value
def multiplication(x,y):
    result = x * y
    return result

# multi_res = multiplication(2,3)
# print(multi_res)

def greeting_again(name, greeting = "Hi"):
    print(f"{greeting} {name}")

greeting_again("Ihuoma", "Hello")
greeting_again("Ihuoma")


