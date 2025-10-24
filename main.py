from pyscript import display
# Restaurant Order System using Python Data Types

# String data type
restaurant_name = "Uno Brew"
owner_name = "Luisito Balajadia"

# Integer data type
year_since = 2025

# Float data type
tax_rate = 0.08  # 8% tax

# Boolean data type
has_delivery = True
is_dine_in = True
is_takeaway = False

# List data type
product_names = ["Cookies and Cream Biscuit	", "Vada Pav", "Idli Sambar	"]
beverages = ["Chai", "Iced Water"]

# Tuple data type
business_hours = ("11:00 AM", "10:00 PM")

# Dictionary data type
menu = {
    "Cookies and Cream Biscuit	": 20.00,
    "Vada Pav	": 50.00,
    "Idli Sambar	": 60.00,
    "Chai": 15.00,
    "Iced Water	": 10.00
}

# Set data type
common_allergens = {"gluten", "dairy", "nuts"}

# Displaying restaurant information
display(restaurant_name, target="name1")
display(f"Owner: {owner_name}", target="owner")
display(f"Since {year_since}", target="since")
display(f"Menu Pricelist", target="heading1")

# Display menu items
display(product_names[0], target="prod1")
display(f"₱{menu['Cookies and Cream Biscuit	']:.2f}", target="price1")
display(product_names[1], target="prod2")
display(f"₱{menu['Vada Pav	']:.2f}", target="price2")
display(product_names[2], target="prod3")
display(f"₱{menu['Idli Sambar	']:.2f}", target="price3")
display(beverages[0], target="prod4")
display(f"₱{menu['Chai	']:.2f}", target="price4")
display(beverages[1], target="prod5")
display(f"₱{menu['Iced Water	']:.2f}", target="price5")

# Display additional information
display(f"Open: {business_hours[0]} - {business_hours[1]}", target="openingHours")


# Display order type
display(f"Dine-in & Takeout Available", target="orderType")