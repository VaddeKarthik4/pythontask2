#Basic Function Practice

#1
def person(name, age):
    print("My name is", name, "and my age is", age)

person("Karthik", 23)

#2
def last_digit(num):
    return num % 10

result = last_digit(123)
print("Last digit:", result)

#3
def sum_digits(num):
    total = 0

    while num > 0:
        digit = num % 10
        total = total + digit
        num = num // 10

    return total

result = sum_digits(1234)
print("Sum of digits:", result)

#4
def reverse_number(num):
    reverse = 0

    while num > 0:
        digit = num % 10
        reverse = reverse * 10 + digit
        num = num // 10

    return reverse

result = reverse_number(1234)
print("Reversed number:", result)

#5
def palindrome(num):
    original = num
    reverse = 0

    while num > 0:
        digit = num % 10
        reverse = reverse * 10 + digit
        num = num // 10

    if original == reverse:
        return True
    else:
        return False

result = palindrome(121)

if result:
    print("Palindrome number")
else:
    print("Not a palindrome number")

#6
def reverse_string(text):
    return text[::-1]

result = reverse_string("Python")
print("Reversed string:", result)

#7
def count_vowels(text):
    count = 0

    for ch in text:
        if ch.lower() in "aeiou":
            count = count + 1

    return count

result = count_vowels("Hello World")
print("Number of vowels:", result)

#8
def check_digits(text):
    return text.isdigit()

result = check_digits("12345")
print(result)

#9
def count_words(sentence):
    words = sentence.split()
    return len(words)

result = count_words("Python is easy to learn")
print("Number of words:", result)

#10
def smallest(numbers):
    return min(numbers)

result = smallest([10, 5, 20, 3, 15])
print("Smallest value:", result)

#11
def positive_sum(numbers):
    total = 0

    for num in numbers:
        if num > 0:
            total = total + num

    return total

result = positive_sum([10, -5, 20, -3, 15])
print("Sum of positive numbers:", result)

#12
def count_value(numbers, value):
    count = 0

    for num in numbers:
        if num == value:
            count = count + 1

    return count

result = count_value([10, 20, 10, 30, 10], 10)
print("Occurrences:", result)

#13
def even_numbers(numbers):
    result = []

    for num in numbers:
        if num % 2 == 0:
            result.append(num)

    return result

output = even_numbers([1, 2, 3, 4, 5, 6, 7, 8])

print("Even numbers:", output)

#14
def longest_name(names):
    return max(names, key=len)

result = longest_name(["Ram", "Karthik", "Arun", "Manohar"])

print("Longest name:", result)

#15
def celsius_to_fahrenheit(celsius):
    fahrenheit = (celsius * 9/5) + 32
    return fahrenheit

result = celsius_to_fahrenheit(37)

print("Temperature in Fahrenheit:", result)

#16
def circle_area(radius):
    area = 3.14 * radius * radius
    return area

result = circle_area(5)

print("Area of circle:", result)

#17
def final_price(price, discount):
    discount_amount = price * discount / 100
    final = price - discount_amount
    return final

result = final_price(1000, 20)

print("Final price:", result)

#18
def multiplication_table(num):
    for i in range(1, 11):
        print(num, "x", i, "=", num * i)

multiplication_table(5)

#19
def check_prime(num):

    if num <= 1:
        return False

    for i in range(2, num):
        if num % i == 0:
            return False

    return True


result = check_prime(7)

if result:
    print("Prime number")
else:
    print("Not a prime number")

#20

def calculate_fine(days_late):
    fine_per_day = 5
    fine = days_late * fine_per_day
    return fine
def display_details(book_name, days_late, fine):
    print("Library Fine Details")
    print("--------------------")
    print("Book Name:", book_name)
    print("Days Late:", days_late)
    print("Fine Amount: ₹", fine)
book = "Python Programming"
days = 6
total_fine = calculate_fine(days)
display_details(book, days, total_fine)