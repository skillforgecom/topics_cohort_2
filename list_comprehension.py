#concise way of creating a list

#traditional way
doubles = []
# print(f"Doubles before loop: {doubles}")
# for a in range(1,11):
#     doubles.append(a * 2)

# print(f"Doubles after loop: {doubles}")

#structure of list comprehension
# varible/name of list = [value loop/iteration ifCondition]

doubles2 = [a*2 for a in range(1,11) ]
print(f"Doubles: {doubles}")

squares = [a**2 for a in range(1,11)]
print(f"Squares: {squares}")

fruits = ["Orange","Mango","Pawpaw","Pineapple"]
fruits_uppercase = [fruit.upper() for fruit in fruits]
print(f"Uppercase fruits: {fruits_uppercase}")

mixed_numbers = [1,2,-3,-4,5,-6]
pos_nums = [num for num in mixed_numbers if num > 0]
print(f"Positive numbers: {pos_nums}")

neg_nums = [num for num in mixed_numbers if num < 0]
print(f"Negative numbers: {neg_nums}")