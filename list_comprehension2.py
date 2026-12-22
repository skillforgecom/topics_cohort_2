# Traditional way
# numbers = []
# print(f"List before for loop: {numbers}")
# for num in range(1,11):
#     numbers.append(num)

# print(f"List after the for loop: {numbers}")

# List comprehension way - concise way of doing this...

# numbers1 = [expression, loop, conditional]
# numbers1 = [num for num in range(1,12)]
# print(numbers1)

# odd_nums = [num for num in range(1,21) if num%2 == 1]
# print(f"Odd numbers btw 1 - 20: {odd_nums}")

# cube_nums = [num**3 for num in range(1,11)]
# print(f"cube of nums btw 1 - 10 : {cube_nums}")

# (cx9/5) + 32
# 25 -> 32

# (25 * 9/5) + 32

# num_temp = [num for num in range(25,33)]
# num_temp = ((num * 1.8) + 32)
# print(f"num_temp: {num_temp}")

# num_temp = [((num *9/5)+32) for num in range(25,33)]
# print(f"num_temp: {num_temp}")

# btw 1 -> 40, filter out those with 3 in them 

# nums_with_3 = [num for num in range(1,41) if "3" in str(num)]
# print(nums_with_3)

scores = [82,60,55,25,30,82,47,90,56,55]

grade = ["Pass" if score >=50 else "Fail" for score in scores]
# print(grade)

pass_grade = [score for score in scores if score >= 50]
# print(pass_grade)

unique_nos = set(scores)
print(len(unique_nos))