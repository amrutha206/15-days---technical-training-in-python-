list = list(map(int, input("Enter a list of numbers: ").split()))
unique = []
for i in list:
    if i not in unique:
        unique.append(i)
print("List with unique elements:", unique)


a = list(map(int, input("Enter list of numbers: ").split()))

largest = None
second_largest = None

for i in a:
    if largest is None or i > largest:
        second_largest = largest
        largest = i
    elif second_largest is None or (i > second_largest and i != largest):
        Second_largest = i

print("Largest number:", largest)
if second_largest is not None:
    print("Second largest number:", second_largest)
