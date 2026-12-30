def dtct_prime_nmbrs(numbers):
    for i in range(2, numbers+1):
        prime = True
        for j in range(2, i):
            if i % j == 0:
                prime = False 
                break
        if prime:
            yield i


user_input = int(input("Enter the value of n = "))
for number in dtct_prime_nmbrs(user_input):
    print(number, end=" ")