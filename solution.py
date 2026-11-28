# Q1
def string_operations(text):
    return text[::-1], text[::2]

print("Q1:", string_operations("Python"))


# Q2
def even_squares(numbers):
    return [n**2 for n in numbers if n % 2 == 0]

print("Q2:", even_squares([1, 2, 3, 4, 5, 6]))


# Q3
def character_frequency(text):
    frequency = {}
    for char in text:
        frequency[char] = frequency.get(char, 0) + 1
    return frequency

print("Q3:", character_frequency("hello"))


# Q4
def lists_to_dictionary(keys, values):
    return dict(zip(keys, values))

print("Q4:", lists_to_dictionary(["name", "age"], ["Ali", 20]))


# Q5
numbers = [10, 20, 30, 40]
my_iterator = iter(numbers)

while True:
    try:
        print("Q5:", next(my_iterator))
    except StopIteration:
        print("List has ended.")
        break


# Q6
def is_palindrome(text):
    return text == text[::-1]

print("Q6:", is_palindrome("madam"))


# Q7
def second_largest(numbers):
    largest = float('-inf')
    second = float('-inf')

    for num in numbers:
        if num > largest:
            second = largest
            largest = num
        elif num < largest and num > second:
            second = num

    if second == float('-inf'):
        return "Second largest does not exist"

    return second

print("Q7:", second_largest([10, 5, 20, 8, 15]))