# list = list(map(int, input("Enter a list of numbers: ").split()))
# s =set()
# for i in list:
#     s.add(i)
# print("Set with unique elements:", s)   

# sentence = input("Enter a sentence:")
# words = sentence.split()
# words_set = set()
# for i in words:
#     words_set.add(i)
# print("Set of unique words:", words_set)    



# string = input("Enter a string: ")
# string_set = set(string)
# print("Set of unique characters in the string:", string_set)
# vowels = {'a', 'e', 'i', 'o', 'u'}
# vowel_count = 0
# for i in string_set:
#     if i.lower() in vowels:
#         vowel_count += 1
#     if i in vowels:
#         print(i)
# print("Number of unique vowels in the string:", vowel_count)

# num_set = set(map(int, input("Enter numbers separated by spaces: ").split()))
# n = len(num_set) + 1
# print("Set of numbers:", num_set)
# sum_expected = n*(n+1) //2
# sum_actual = sum(num_set)
# missing_number = sum_expected - sum_actual
# print("The missing number is:", missing_number)

# nums = list(map(int, input("Enter numbers separated by spaces: ").split()))
# s = set()
# for i in nums:
#     if i in s:
#         print("First duplicate number:", i)
#         break
#     else:
#         s.add(i)
# else:
#     print("No duplicates found")
# print("Numbers:", nums)
    
# string1 = input("Enter a string1: ")
# string2 = input("Enter a string2: ")
# if len(string1) != len(string2):
#     print("Strings are not anagrams")
# else:
#     sorted_string1 = sorted(string1)
#     sorted_string2 = sorted(string2)
#     if sorted_string1 == sorted_string2:
#         print("Strings are anagrams")
#     else:
#         print("Strings are not anagrams")


set1 = set(map(int, input("Enter numbers for set1 separated by spaces: ").split()))
set2 = set(map(int, input("Enter numbers for set2 separated by spaces: ").split()))

set1.add(70)
print("After adding:", set1)

set1.update([80, 90])
print("After updating:", set1)

print("Length of sets:", len(set1), len(set2))

set1.remove(20)
print("After removing 20:", set1)

try:
    set1.remove(100)
except KeyError:
    print("100 not found in set1")

set1.discard(100)
print("After discarding:", set1)

backup_set = set1.copy()
print("Backup set:", backup_set)

removed = set1.pop()
print("Popped element:", removed)
print("Set after pop:", set1)

print("Union:", set1.union(set2))
print("Intersection:", set1.intersection(set2))
print("Difference:", set1.difference(set2))
print("Symmetric difference:", set1.symmetric_difference(set2))

print("Is subset:", set2.issubset(set1))
print("Is superset:", set2.issuperset(set1))

