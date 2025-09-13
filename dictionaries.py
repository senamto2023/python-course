product = {
    "name":"book",
    "quantity": 3,
    "price": 4.99,
}

person= {
    "fist_name": "ryan",
    "last_name": "ray"

}

print((type(product)))
print(type(person))
print(dir(person))
print(dir(product))
print(person.keys())
print(person.items())

product = [
    {"name": 'book', "price": 10.99},
    {"name": 'laptop', "price": 1000}
]
print(product)
