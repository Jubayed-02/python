n = 100
counter = (count for count in range(1, n+1))
print(list(counter))

print()

squares_of_even_numbers = (square**2 for square in range(1,n+1) if not(square%2))
print(list(squares_of_even_numbers))