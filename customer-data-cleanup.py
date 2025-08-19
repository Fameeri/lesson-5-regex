import re

# Raw customer feedback from online form
feedback = "Great service! You can reach me at 555-0123 or    email me at john@email.com.    Overall    rating: 5 stars."

print("=== CUSTOMER FEEDBACK CLEANUP ===")
print(f"Original feedback: {feedback}")

# Task 1: Remove phone numbers for privacy
# TODO: Replace phone numbers (like 555-0123) with "[PHONE REMOVED]"
no_phone = re.sub(r"\d{3}-\d{4}", "[PHONE REMOVED]", feedback)
print(f"Phone removed: {no_phone}")

# Task 2: Clean up extra spaces (common in web forms)
# TODO: Replace multiple spaces with single spaces using \s+
clean_spaces = re.sub(r"\s+", " ", no_phone)
print(f"Spaces fixed: {clean_spaces}")

print("\n=== CHECKING YOUR WORK ===")
print("The final text should:")
print("- Have no phone numbers")
print("- Have normal spacing")

product_data = """
Item: T-Shirt, Price: $25.99, Size: Large
Item: Jeans, Price: $45.50, Size: Medium  
Item: Sneakers, Price: $89.00, Size: 10
Item: Hat, Price: $15.75, Size: Small
"""

print("=== PRODUCT INFORMATION EXTRACTION ===")

# Task 1: Extract just the product names using groups
print("Task 1: Product Names")
# TODO: Use groups to extract just the product name (between "Item: " and ",")
# Pattern hint: Item: (PRODUCT_NAME), Price:
for line in product_data.strip().split("\n"):
    match = re.search(r"Item: (.*?),", line)
    if match:
        product_name = match.group(1)
        print(f"Product: {product_name}")

print("\nTask 2: Extract Prices")
# TODO: Use groups to extract just the price (after "$" and before ",")
# Pattern hint: \$(\d+\.\d+)
for line in product_data.strip().split("\n"):
    match = re.search(r"\$(\d+\. \d+)", line)
    if match:
        price = match.group(1)
        print(f"Price: ${price}")

print("\nTask 3: Reformat Product Display")
# TODO: Use groups to extract name AND price, then reformat the output
# Show as: "PRODUCT_NAME costs $PRICE"
for line in product_data.strip().split("\n"):
    match = re.search(r"Item: (.*?), Price: \$(\d+\. \d+)", line)
    if match:
        name = match.group(1)
        price = match.group(2)
        print(f"{name} costs ${price}")
