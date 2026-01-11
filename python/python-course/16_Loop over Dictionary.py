### Questions
# Which dictionary method, when used in a loop, allows you to access the key-value pairs stored in the dictionary
    # .items()
# When using enumerate() function with dictionary.items() what does the first loop variable represent?
    # the index or count of the key-value pair
# Which method would you use if you need to iterate over a dictionary and access only the keys?
    # .keys()
### Key Lessons

## 1. Can you loop over the dictionary and is it important to loop over a dictoinary?
# Yes, we can. It is important becuase for exam if we have a product dictionary and we want to update the product price which is its value
# So we need to loop over the produce dictionary to update the price.

## 2. What are common method we use with dictionary form the previous lessons which might useful to work with loop.
# .values(), .key(), .items()

## 3.  Let say we had product dictionary. Please find the price of the product

products = {
    'Laptop': 990,
    'Smartphone': 600,
    'Tablet': 250,
    'Headphones': 70,
}

# Find the price of the product
for product in products.values():
    print(product)
# Find all avaiable item in the product
for product_name in products.keys():
    print(product_name)

# Find the aviable product and its price
for product_name_price in products.items():
    print(product_name_price) # The output will return the pair value.

# Can we store product_name and price in a separte loop variable?
for name, price in products.items():
    print(name, price)

### Please update the product price by giving 20 discounts
products = {
    'Laptop': 990,
    'Smartphone': 600,
    'Tablet': 250,
    'Headphones': 70,
}

for product, price in products.items():
    products[product] = round(price * 0.8)

print(products)

### Can you loop over pair-value of the product and keep track to record.
# Yes we can we will use enumerate()

for index, product in enumerate(products):
    print(index, product)

for index, price in enumerate(products.values()):
    print(index, price)
