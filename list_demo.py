my_list = ["apple", "banana","cherry"]
print(my_list)

numbers = [10, 20, 30, 40]
print(numbers)

# mixed data types
mixed = ["Hello", 99,3.14, True]
print(mixed)

# empty list
empty_list = []
print(len(empty_list))

# accessing elements from list - indexing
fruits = ["apple", "banana", "cherry", "mango"]

# access first item
first_item = fruits[0]
print("First item: ", first_item)

third_item = fruits[2]
print("Third item: ", third_item)

last_item = fruits[3]
print("Last item: ", last_item)

# Access last item using negative index
last_item_alt = fruits[-1]
print("Last item using negative index:"< last_item_alt)

# updating list items
fruits = ["apple", "banana", "cherry", "mango"]

fruits[1] = "blueberry"
print(fruits)

fruits[-1] = "Kiwi"
print(fruits)

fruits[0] = "grapes"
print(fruits)

#adding items to a list

# Create empty list
fruits = []

# append method
fruits.append("apple")
fruits.append("banana")
fruits.append("cherry")
print(fruits)

# insert method
fruits.insert(1, "orange")
print(fruits)

# extend method
fruits.extend(["mango", "Kiwi"])
print(fruits)

# removing items from list
colors = ["red", "green", "blue", "yellow", "purple"]
print(colors)

# remove by value
colors.remove("green")
print(colors)

colors.pop(2)
print(colors)

colors.pop()
print(colors)

# clear the list
colors.clear()
print(colors)

countries = ["India", "Canada", "Japan", "Brazil"]
print(countries)

# for loop
for each_country in countries:
    print("i want to visit " + each_country)

for i in range(len(countries)):
    print("Country at index " + str(i) + ": " + countries[i])

# while loop
index = 0
while index < len(countries):
    print(countries[index])
    index += 1
