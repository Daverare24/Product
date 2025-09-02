def calculate_product(numbers):
    product = 1
    for number in numbers:
        product *= number
    return product

# Example usage
tuple_of_numbers = (8, 7, 5, 9, 2)
result = calculate_product(tuple_of_numbers)
print(f"The product of the numbers in the tuple {tuple_of_numbers} is: {result}")