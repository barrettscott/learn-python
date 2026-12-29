def is_even(number):
    return number % 2 == 0

def bigger(a, b):
    if a > b:
        return a
    return b

def count_letter(word, letter):
    count = 0
    for character in word:
        if character == letter:
            count += 1
    return count

def reverse(word):
    result = ""
    for character in word:
        result = character + result
    return result

def first_repeat(numbers):
    seen = []
    for number in numbers:
        if number in seen:
            return number
        seen.append(number)
    return "No repeats"

print(is_even(10))
print(is_even(7))
print(bigger(12, 45))
print(count_letter("banana", "a"))
print(reverse("python"))
print(first_repeat([3, 8, 5, 8, 3]))
