def counter(n):
    for i in range(1, n+1):
        yield i

print("Enter a range to count from 1 to n")
n = int(input("n = "))    
for number in counter(n):
    print(number)