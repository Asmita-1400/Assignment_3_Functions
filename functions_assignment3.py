# -------------------------------
# Task 1: Basic Function - Price After Discount
# -------------------------------

def apply_discount(price, discount_percent=5):
    if discount_percent > 60:
        discount_percent = 60
    discount = price * discount_percent / 100
    final_price = price - discount
    return final_price

print("Task 1 Output:")
print(apply_discount(1000, 10))
print(apply_discount(500))
print()


# -------------------------------
# Task 2: Recursive Function - Factorial
# -------------------------------

def factorial(n):
    if n < 0:
        print("Error: Negative number")
        return None
    elif n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n-1)

print("Task 2 Output:")
print(factorial(5))
print(factorial(0))
print(factorial(-3))
print()


# -------------------------------
# Task 3: Lambda Function - GST Calculator
# -------------------------------

gst = lambda price: price + (0.18 * price)

print("Task 3 Output:")
print(gst(100))
print()


# -------------------------------
# Task 4: Using map() - Apply GST to List
# -------------------------------

prices = [100, 250, 400, 1200, 50]

prices_with_gst = list(map(gst, prices))

print("Task 4 Output:")
print("Original prices:", prices)
print("Prices after GST:", prices_with_gst)
print()


# -------------------------------
# Task 5: Using filter() - Filter Expensive Products
# -------------------------------

prices = [100, 250, 400, 1200, 50, 2000, 850]

greater_than_500 = list(filter(lambda x: x > 500, prices))
less_equal_500 = list(filter(lambda x: x <= 500, prices))

print("Task 5 Output:")
print("Prices > 500:", greater_than_500)
print("Prices <= 500:", less_equal_500)
print()


# -------------------------------
# Task 6: Combined Utility Function
# -------------------------------

def process_prices(prices):

    discount_prices = list(map(lambda x: x - (0.10 * x), prices))

    filtered_prices = list(filter(lambda x: x > 300, discount_prices))

    return discount_prices, filtered_prices


print("Task 6 Output:")
d, f = process_prices([100, 500, 900, 50, 750])
print("Discounted prices:", d)
print("Filtered prices:", f)
print()


# -------------------------------
# Task 7: Mini Problem - Menu Using Functions
# -------------------------------

def add_price(prices_list, price):
    prices_list.append(price)


def get_average_price(prices_list):
    if len(prices_list) == 0:
        return 0
    return sum(prices_list) / len(prices_list)


def get_max_price(prices_list):
    if len(prices_list) == 0:
        return None
    return max(prices_list)


prices = []

while True:
    print("\nMenu")
    print("1 → Add price")
    print("2 → Show average price")
    print("3 → Show highest price")
    print("q → Quit")

    choice = input("Enter choice: ")

    if choice == "1":
        price = float(input("Enter price: "))
        add_price(prices, price)

    elif choice == "2":
        print("Average price:", get_average_price(prices))

    elif choice == "3":
        print("Highest price:", get_max_price(prices))

    elif choice == "q":
        print("Exiting program")
        break

    else:
        print("Invalid choice")