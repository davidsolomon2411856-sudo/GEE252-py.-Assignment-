print("=== Problem 1 ===")

# Creating variables
market_name = "Balogun Market"
num_traders = 5000
location_coords = (6.4541, 3.3947)
is_open_sundays = False
total_daily_revenue = 25000000  # in Naira

# Printing variables with their data types
print("Market:", market_name, ", Type:", type(market_name))
print("Traders:", num_traders, ", Type:", type(num_traders))
print("Coordinates:", location_coords, ", Type:", type(location_coords))
print("Open Sundays:", is_open_sundays, ", Type:", type(is_open_sundays))

# Calculating average daily revenue per trader
average_revenue_per_trader = total_daily_revenue / num_traders
print("Average Daily Revenue per Trader:", average_revenue_per_trader, "Naira")

print("=== Problem 2 ===")

# Given list
host_countries = ["Ghana", "Egypt", "Nigeria", "Senegal", "Cameroon"]

# 4. Add "Ivory Coast" to the end of the list
host_countries.append("Ivory Coast")

# 5. Insert "Morocco" at position 1
host_countries.insert(1, "Morocco")

# 6. Remove "Senegal" from the list
host_countries.remove("Senegal")

# 7. Print the total number of countries in the list
print("Total countries:", len(host_countries))

# 8. Print countries in alphabetical order (without modifying original list)
print("Alphabetical order:", sorted(host_countries))

# 9. Print every second country using slicing
print("Every second country:", host_countries[::2])

print("=== Problem 3 ===")

# Creating the dictionary
river_data = {
    "Nile": {"length_km": 6650, "countries": 11},
    "Congo": {"length_km": 4700, "countries": 9},
    "Niger": {"length_km": 4180, "countries": 5}
}

# 10. Add a new river: Zambezi
river_data["Zambezi"] = {"length_km": 2574, "countries": 6}

# 11. Update Niger river's countries to 6
river_data["Niger"]["countries"] = 6

# 12. Print all river names
print("River names:", list(river_data.keys()))

# 13. Print number of countries Congo flows through
print("Congo flows through:", river_data["Congo"]["countries"], "countries")

# 14. Calculate total combined length of all rivers
total_length = 0
for river in river_data.values():
    total_length += river["length_km"]

print("Total combined river length:", total_length, "km")

print("=== Problem 4 ===")

# -----------------------------
# Part A: For Loops
# -----------------------------

# 15. Multiplication table of 7 (7x1 to 7x10)
print("Multiplication Table of 7:")
for i in range(1, 11):
    print(f"7 x {i} = {7 * i}")

# 16. Print each letter in "AFRICA"
print("\nLetters in AFRICA:")
for letter in "AFRICA":
    print(letter)

# 17. Sum of all even numbers from 1 to 50
even_sum = 0
for num in range(1, 51):
    if num % 2 == 0:
        even_sum += num

print("\nSum of even numbers from 1 to 50:", even_sum)


# -----------------------------
# Part B: While Loops
# -----------------------------

# 18. Countdown from 20 to 1
print("\nCountdown from 20 to 1:")
count = 20
while count >= 1:
    print(count)
    count -= 1

# 19. First number > 500 divisible by both 3 and 7
# A number divisible by both 3 and 7 is divisible by 21
num = 501
while True:
    if num % 21 == 0:
        print("\nFirst number > 500 divisible by both 3 and 7:", num)
        break
    num += 1

print("=== Problem 5 ===")

# Function to classify rainfall
def classify_rainfall(mm):
    if mm > 300:
        return "Flood Risk"
    elif 200 <= mm <= 300:
        return "Heavy Rain"
    elif 100 <= mm <= 199:
        return "Moderate Rain"
    elif 1 <= mm <= 99:
        return "Light Rain"
    elif mm == 0:
        return "Dry"

# Test cases
test_values = [350, 250, 150, 50, 0]

for value in test_values:
    print(f"{value}mm:", classify_rainfall(value))

print("=== Problem 6 ===")

# -----------------------------
# Part A: Basic Function
# -----------------------------

def calculate_exchange(amount, rate):
    return amount * rate

# Test
print("Exchange result:", calculate_exchange(100, 1580))


# -----------------------------
# Part B: Function with Default Parameters
# -----------------------------

def format_price(amount, currency="NGN"):
    # Format number with commas
    formatted_amount = f"{amount:,}"
    return f"{currency} {formatted_amount}"

# Tests
print(format_price(5000))          # NGN 5,000
print(format_price(200, "GHS"))    # GHS 200


# -----------------------------
# Part C: Function Returning Multiple Values
# -----------------------------

def analyze_scores(scores):
    lowest = min(scores)
    highest = max(scores)
    average = sum(scores) / len(scores)
    return lowest, highest, average

# Test
scores_list = [55, 72, 88, 61, 94, 47, 79]
low, high, avg = analyze_scores(scores_list)

print("Lowest score:", low)
print("Highest score:", high)
print("Class average:", avg)