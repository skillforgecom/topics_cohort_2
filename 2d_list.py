animals = [
    ["eagle","kite","hawk"],
    ["tiger","leopard","cheetah"],
    ["Salmon","tuna","shark"]
]

# result = animals[0][1]
# print(result)

for row in animals:
    for animal in row:
        print(animal, end=" ")
    print()