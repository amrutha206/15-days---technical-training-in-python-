s = input("Enter a string: ")
count = 0
for i in s:
    count +=1
print("length of string",count)

l = list(map(int,input("Enter numbers :").split()))
total = 0
for i in l:
    total += i
print("sum of numbers in list", total)

total = 0
for i in l:
    total *= i
print("multiplies of numbers in list", total)

list1 = list(map(int,input("enter a list").split()))
largest = list[0]
for i in list1:
    if i> largest:
        largest = i
print("largest number in list", largest)
smallest = list[0]
for i in list1:
    if i< smallest:
        smallest = i
print("smallest number in list", smallest)

list2 = list(map(int,input("enter a list").split()))
count = 0
for i in list2:
    if len(i)>=2 and i[0] == i[-1]:
        count += 1
print("count of strings with length 2 or more and first and last character same", count)



n = int(input("Enter number of tuples: "))
list3 = []
for i in range(n):
    a, b = map(int, input("Enter two numbers: ").split())
    list3.append((a, b))
print("Original list:", list3)
for i in range(len(list3)):
    for j in range(i + 1, len(list3)):
        if list3[i][-1] > list3[j][-1]:
            list3[i], list3[j] = list3[j], list3[i]
print("Sorted list:", list3)

s = input("Enter a string: ")
if len(s) < 2:
    print("String is too short")
else:
    print(s[:2] + s[-2:])

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
print("Before swapping: a =", a, "b =", b)
a, b = b, a
print("After swapping: a =", a, "b =", b)


n = int(input("Enter a number of terms: "))
a, b = 0, 1
for i in range(n):
    print(a, end=' ')
    a, b = b, a + b

N = int(input("Enter a number: "))
if N <= 1:
    print(N, "is not a prime number")
else:
    for i in range(2, N):
        if N % i == 0:
            print(N, "is not a prime number")
            break
    else:
        print(N, "is a prime number")