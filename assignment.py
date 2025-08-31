# assignment 
# ======================
# FUNCTIONS & SCOPE TASKS
# ======================

# 1
def task1_sum_of_two_numbers(a, b):
    """
    Task 1:
    Write a function that accepts two numbers (a and b) as parameters
    and returns their sum.
    Test the function by calling it with different numbers.
    """
#    return a + b
#print(task1_sum_of_two_numbers(1, 2))


# 2
def task2_square_number(n):
    """
    Task 2:
    Write a function that accepts a number and returns its square.
    Example: square_number(5) → 25
    """
#   return n * n
#print(task2_square_number(5))


# 3
def task3_greet_user(name):
    """
    Task 3:
    Write a function that accepts a person's name as a parameter
    and prints a greeting message like: "Hello, John!"
    """
#    return f"Hello, {name}"
#print(task3_greet_user("Benedict"))


# 4
def task4_area_of_rectangle(length, width):
    """
    Task 4:
    Write a function that accepts the length and width of a rectangle
    and returns its area.
    Formula: area = length * width
    """
#    return 0.5 * length * width
#print(task4_area_of_rectangle(5, 5))


# 5
def task5_perimeter_of_square(side):
    """
    Task 5:
    Write a function that accepts the side length of a square
    and returns its perimeter.
    Formula: perimeter = 4 * side
    """
#    return 4 * side
#print(task5_perimeter_of_square(4))


# 6
def task6_celsius_to_fahrenheit(celsius):
    """
    Task 6:
    Write a function that converts a temperature from Celsius to Fahrenheit.
    Formula: (celsius * 9/5) + 32
    """
#    return (celsius * 9/5) + 32
#print(task6_celsius_to_fahrenheit(10))


# 7
def task7_find_max(a, b, c):
    """
    Task 7:
    Write a function that accepts three numbers as parameters
    and returns the largest number.
    """
 #   return max(a, b, c)
#print(task7_find_max(1, 2, 3))


# 8
def task8_even_or_odd(n):
    """
    Task 8:
    Write a function that accepts a number and returns
    "Even" if the number is even, and "Odd" if the number is odd.
    """
    '''
    if n % 3 == 0:
        print("Even")
    elif n % 5 ==0:
        print("Odd")
    else:
        print("Not Even, Not Odd")
    return n
task8_even_or_odd(5)
'''

# 9
def task9_count_vowels(word):
    """
    Task 9:
    Write a function that accepts a word as a parameter
    and returns the number of vowels (a, e, i, o, u) in the word.
    Example: count_vowels("apple") → 2
   """
'''
    iterate = 0
    vowels = "aeiou"
    for i in word:
        if i in vowels:
            iterate +=1
    return iterate
print(task9_count_vowels("apple"))
'''
# 10
def task10_multiply_list(numbers):
    """
    Task 10:
    Write a function that accepts a list of numbers as a parameter
    and returns the product of all the numbers in the list.
    Example: multiply_list([1, 2, 3, 4]) → 24
    """
'''
    multiple = 1
    for num in numbers:
        multiple *= num
    return multiple
print(task10_multiply_list([2 ,2 ,2 ,2 ]))
'''

# 11
def task11_reverse_string(text):
    """
    Task 11:
    Write a function that accepts a string as a parameter
    and returns the string reversed.
    Example: reverse_string("hello") → "olleh"
    """
'''
    return text[::-1]
print(task11_reverse_string("Benedict"))
'''

# 12
def task12_is_prime(n):
    """
    Task 12:
    Write a function that accepts a number as a parameter
    and returns True if the number is prime, otherwise False.
    """
'''
    i = 2

    if n in (1,3):
        return True
    elif n == 2:
        return False

    while i <= n//2:
        if n%i != 0:
            return True
        else:
            return False
        i+=1
print(task12_is_prime(3))
'''

# 13
def task13_scope_demo():
    """    
    Task 13:
    Demonstrate local and global scope.
    Create a global variable, and then inside a function,
    create a local variable with the same name. Print both
    to show how local and global scope works.
    """
'''
my_variable = "I am a global variable."

def scope_demo():
    # Local variable with the same name as the global variable
    my_variable = "I am a local variable."
    print("Inside the function (local scope):")
    print(my_variable)

scope_demo()

print("Outside the function (global scope):")
print(my_variable)
'''


# 14
def task14_sum_list(numbers):
    """
    Task 14:
    Write a function that accepts a list of numbers
    and returns the sum of all the elements in the list.
    Do not use Python's built-in sum() function.
    """
'''
    total = 0
    for num in numbers:
        total += num
    return total
print(task14_sum_list([1, 2, 3, 4, 5]))
'''
# 15
def task15_average_of_list(numbers):
    """
    Task 15:
    Write a function that accepts a list of numbers
    and returns the average.
    Formula: average = sum of numbers / count of numbers
    """
'''
    if len(numbers) == 0:
        return 0
    
    total = 0
    for num in numbers:
        total += num
    
    return total / len(numbers)

print(task15_average_of_list([1, 2, 3, 4, 5]))
'''

# 16
def task16_factorial(n):
    """
    Task 16:
    Write a function that accepts a number and returns its factorial
    using a loop (not recursion).
    Example: factorial(5) → 120
    """
'''
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

print(task16_factorial(5))  
'''


# 17
def task17_palindrome_check(word):
    """
    Task 17:
    Write a function that checks if a word is a palindrome.
    A palindrome reads the same forwards and backwards.
    Example: palindrome_check("madam") → True
    """
'''
   return word == word[::-1]

print(task17_palindrome_check("madam"))
'''

# 18
def task18_convert_minutes_to_hours(minutes):
    """
     Task 18:
    Write a function that accepts minutes as input
    and converts it into hours and minutes.
    Example: 130 minutes → "2 hour(s) 10 minute(s)"
    """
'''
    hours = minutes // 60
    seconds = minutes % 60
    return f"{hours} hour(s) {seconds} minute(s)"
print(task18_convert_minutes_to_hours(130))
'''

# 19
def task19_find_min(numbers):
    """
    Task 19:
    Write a function that accepts a list of numbers
    and returns the smallest number.
    Do not use Python's built-in min() function.
    """
'''
    smallest = numbers[0]
    for num in numbers:
        if num < smallest:
            smallest = num
    return smallest
print(task19_find_min([1,2,3,4,5]))
'''

# 20
def task20_simple_interest(principal, rate, time):
    """
    Task 20:
    Write a function that calculates simple interest.
    Formula: (principal * rate * time) / 100
    """
'''
   return (principal * rate * time) / 100
print(task20_simple_interest(20, 30, 40))
'''

# 21
def task21_calculator(a, b, operation):
    """
    Task 21:
    Write a function that works like a simple calculator.
    It should accept two numbers and an operation (+, -, *, /)
    and return the result.
    Example: calculator(4, 2, "+") → 6
    """
'''
    if operation == "+":
        return a + b
    elif operation == "-":
        return a - b
    elif operation == "*":
        return a * b
    elif operation == "/":
        if b != 0:
            return a / b
print(task21_calculator(4, 2, "/"))
'''

# 22
def task22_string_length(text):
    """
    Task 22:
    Write a function that accepts a string
    and returns its length without using len().
    """
'''
    count = 0
    for _ in text:
        count += 1
    return count
print(task22_string_length("text"))
'''
# 23
def task23_grade_student(score):
    """
    Task 23:
    Write a function that accepts a score (0–100)
    and returns the grade based on this scale:
    A: 70–100
    B: 60–69
    C: 50–59
    D: 40–49
    E: 30–39
    F: 0–29
   """
'''
   if 70 <= score and score <= 100:
        return "A"
    elif 60 <= score and score <= 69:
        return "B"
    elif 50 <= score and score <= 59:
        return "C"
    elif 40 <= score and score <= 49:
        return "D"
    elif 30 <= score and score <= 39:
        return "E"
    elif 0 <= score and score <= 29:
        return "F"
    else:
        return "Invalid score"
print(task23_grade_student(80))
'''
# 24
def task24_swap_values(a, b):
    """
    Task 24:
    Write a function that accepts two values
    and returns them swapped.
    Example: swap_values(3, 7) → (7, 3)
    """
'''
   return b, a
print(task24_swap_values(3, 7))
'''


# 25
counter = 0
def task25_scope_counter():
    """
    Task 25:
    Create a counter function that uses a global variable.
    Each time the function is called, it should increase
    the counter by 1 and print the current count.
    This demonstrates modifying global variables inside functions.
    """
'''
    global counter
    counter += 1
    print(counter)
task25_scope_counter()
'''
# ================================
# ADDITIONAL 25 FUNCTION TASKS
# ================================

# 26
def task26_calculate_bmi(weight, height):
    """
    Task 26:
    Write a function that accepts weight (kg) and height (m),
    and returns the Body Mass Index (BMI).
    Formula: BMI = weight / (height^2)
    Round the result to 2 decimal places.
    """
'''
   bmi = (weight) / (height **2)
    return f"{bmi:.2f}"
print(task26_calculate_bmi(20, 40))
'''

# 27
def task27_discounted_price(price, discount_percent):
    """
    Task 27:
    Write a function that accepts an item's price and discount percentage,
    and returns the final price after discount.
    Example: discounted_price(1000, 20) → 800
    """
'''
   final_price = price - (price * discount_percent / 100)
    return int(final_price)
print(task27_discounted_price(1000, 20))
'''

# 28
def task28_movie_ticket_price(age):
    """
    Task 28:
    Write a function that determines ticket price based on age:
    - Age < 12: 500
    - 12 <= Age < 18: 700
    - 18 <= Age < 60: 1000
    - Age >= 60: 600
    Return the ticket price.
    """
'''
    if age <= 12:
        return 500
    elif 12 <= Age < 18:
        return 700
    elif 18 <= Age < 60:
        return 1000
    elif Age >= 60:
        return 600
print(task28_movie_ticket_price(4))
'''

# 29
def task29_shopping_total(prices):
    """
    Task 29:
    Write a function that accepts a list of item prices
    and returns the total cost of all items.
    """
'''
    total = 0
    for price in prices: 
        total += price
    return total
print(task29_shopping_total([1000, 2000, 3000]))
'''

# 30
def task30_convert_to_seconds(hours, minutes, seconds):
    """
    Task 30:
    Write a function that accepts hours, minutes, and seconds
    and converts the entire time to total seconds.
    Example: 1h 1m 1s → 3661 seconds
    """
'''
   return (hours * 3600) + (minutes * 60) + seconds
print(task30_convert_to_seconds(1,1,1))
'''

# 31
def task31_find_median(numbers):
    """
    Task 31:
    Write a function that accepts a list of numbers
    and returns the median value.
    (Hint: Sort the list first, then handle odd/even length cases.)
    """
'''
    numbers.sort()
    n = len(numbers)

    if n % 2 == 1:
        return numbers[n // 2]
    else:
        return (numbers[n//2 - 1] + numbers[n//2]) / 2
print(task31_find_median([1,2,3,4,5,6,7]))
'''
# 32
def task32_parking_fee(hours):
    """
    Task 32:
    Write a function that calculates parking fees:
    - First 2 hours: 200 Naira flat
    - Every additional hour: 100 Naira
    Example: parking_fee(5) → 200 + 3*100 = 500
    """
'''
    return 200 + (hours * 100)
print(task32_parking_fee(3))
'''

# 33
def task33_word_count(sentence):
    """
    Task 33:
    Write a function that accepts a sentence
    and returns the number of words in it.
    Example: "I love Python" → 3
    """
'''
    words = sentence.split()
    return len(words)
print(task33_word_count("i love python"))
'''

# 34
def task34_capitalize_names(names):
    """
    Task 34:
    Write a function that accepts a list of names in lowercase
    and returns a new list with each name capitalized.
    Example: ["john", "mary"] → ["John", "Mary"]
    """
'''
   capitalized_names = []
    for name in names:
        capitalized_names.append(name.capitalize())  # capitalize first letter
    return capitalized_names
print(task34_capitalize_names(["john", "mary"]))
'''

# 35
def task35_student_pass_fail(score):
    """
    Task 35:
    Write a function that accepts a student's score
    and returns "Pass" if score >= 50, otherwise "Fail".
    """
'''
    if score >= 50:
        return "pass"
    else:
        return "Fail"
print(task35_student_pass_fail(10))
'''

# 36
def task36_calculate_fine(days_late):
    """
    Task 36:
    Write a function that calculates library book fine:
    - First 5 days: 20 per day
    - 6–10 days: 50 per day
    - Beyond 10 days: 100 per day
    Example: calculate_fine(7) → 5*20 + 2*50 = 200
    """
'''
    if days_late <= 5:
        pay = days_late * 20
    elif days_late <= 10:
        pay = (5 * 20) + (days_late - 5) * 50
    else:
        pay = (5 * 20) + (5 * 50) + (days_late - 10) * 100

    return pay
print(task36_calculate_fine(7))
'''

# 37
def task37_convert_currency(amount, rate):
    """
    Task 37:
    Write a function that converts money from one currency to another
    using a given conversion rate.
    Example: convert_currency(100, 1500) → 150000
    """
'''
    return amount * rate
print(task37_convert_currency(100, 1500))
'''

# 38
def task38_gas_station_bill(liters, price_per_liter):
    """
    Task 38:
    Write a function that accepts the number of liters purchased
    and the price per liter, then returns the total cost.
    """
'''
    total = liters * price_per_liter
    return total
print(task38_gas_station_bill(3,1000))
'''

# 39
def task39_is_leap_year(year):
    """
    Task 39:
    Write a function that accepts a year and returns True if it is a leap year,
    otherwise False.
    Rule: Year divisible by 4 → leap year, but divisible by 100 → not leap,
    unless divisible by 400.
    """
'''
    if year % 400 == 0:
        return True
    elif year % 100 == 0:
        return False
    elif year % 4 == 0:
        return True
    else:
        return False

print(task39_is_leap_year(2000))
'''


# 40
def task40_password_strength(password):
    """
    Task 40:
    Write a function that checks password strength:
    - Length >= 8
    - Contains at least one digit
    - Contains at least one uppercase letter
    Return "Strong" if all conditions are met, otherwise "Weak".
   """
'''
   if len(password) < 8:
        return "Weak"

    has_digit = False
    for char in password:
        if char.isdigit():
            has_digit = True
            break
    if not has_digit:
        return "Weak"

    has_uppercase = False
    for char in password:
        if char.isupper():
            has_uppercase = True
            break
    if not has_uppercase:
        return "Weak"

    return "Strong"

print(task40_password_strength("Ben1234567"))
'''

# 41
def task41_shirt_order(quantity, price_per_shirt, discount_threshold=10, discount_rate=0.1):
    """
    Task 41:
    Write a function to calculate the total price of a shirt order.
    - If quantity >= discount_threshold, apply discount_rate.
    Example: shirt_order(12, 2000) → discounted price
    """
'''
    if quantity >= discount_threshold:
        total_price = total_price - (total_price * discount_rate)  
    return total_price
print(task41_shirt_order(2, 1000))
'''

# 42
def task42_find_mode(numbers):
    """
    Task 42:
    Write a function that finds the mode (most frequent number) in a list.
    If there are multiple modes, return any one of them.
    """
    pass


# 43
def task43_student_average(scores):
    """
    Task 43:
    Write a function that accepts a dictionary of subject:score
    and returns the student's average score.
    Example: {"math": 80, "english": 70} → 75.0
    """
    pass


# 44
def task44_calculate_age(current_year, birth_year):
    """
    Task 44:
    Write a function that accepts current year and birth year,
    and returns the age.
    Example: calculate_age(2025, 2000) → 25
    """
'''
    return current_year - birth_year
print(task44_calculate_age(2025, 2004))
'''

# 45
def task45_salary_after_tax(salary, tax_rate=0.15):
    """
    Task 45:
    Write a function that calculates net salary after deducting tax.
    Example: salary_after_tax(100000) → 85000
    """
'''
    return salary * tax_rate - salary
print(task45_salary_after_tax(100000))
'''

# 46
def task46_water_bill(units):
    """
    Task 46:
    Write a function to calculate water bill based on units:
    - First 30 units → 50 per unit
    - Next 20 units → 75 per unit
    - Beyond 50 units → 100 per unit
    """
'''
   if units <= 30:
        bill = units * 50
    elif units <= 50:
        bill = (30 * 50) + (units - 30) * 75
    else:
        bill = (30 * 50) + (20 * 75) + (units - 50) * 100
    return bill
print(task46_water_bill(30))
'''

# 47
def task47_find_longest_word(sentence):
    """
    Task 47:
    Write a function that accepts a sentence
    and returns the longest word in it.
    Example: "I love programming" → "programming"
    """
'''
   words = sentence.split()
    longest = ""
    for word in words:
        if len(word) > len(longest):
            longest = word
    return longest
print(task47_find_longest_word("I love programming"))
'''

# 48
def task48_banking_withdraw(balance, withdraw_amount):
    """
    Task 48:
    Write a function to simulate ATM withdrawal.
    - If withdraw_amount <= balance, return new balance
    - Otherwise return "Insufficient funds"
    """
'''
   if withdraw_amount <= balance:
        return balance - withdraw_amount
    else:
        return "Insufficient funds"
print(task48_banking_withdraw(3000, 2000))
'''
# 49
def task49_calculate_grade_point(score):
    """
    Task 49:
    Write a function that converts score (0–100) into grade points:
    - 70–100 → 5
    - 60–69 → 4
    - 50–59 → 3
    - 45–49 → 2
    - 40–44 → 1
    - <40 → 0
    """
'''
   if 70 <= score and score <= 100:
        return 5
    elif 60 <= score and score <= 69:
        return 4
    elif 50 <= score and score <= 59:
        return 3
    elif 45 <= score and score <= 49:
        return 2
    elif 40 <= score and score <= 44:
        return 1
    else:
        return 0
'''

# 50
def task50_weather_advice(temperature, raining):
    """
    Task 50:
    Write a function that gives advice based on weather:
    - If raining → "Take an umbrella"
    - Else if temperature > 30 → "Wear light clothes"
    - Else if temperature < 15 → "Wear a jacket"
    - Else → "Weather is fine"
    """
'''
   if raining:
        return "Take an umbrella"
    elif temperature > 30:
        return "Wear light clothes"
    elif temperature < 15:
        return "Wear a jacket"
    else:
        return "Weather is fine"
print(task50_weather_advice(20, True))
'''
