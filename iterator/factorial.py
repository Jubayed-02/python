# using iterator to calculate the factorial of a number

class Factorial:
    def __init__(self, user_input):
        self.user_input = user_input
        self.fact = 1
    def __iter__(self):
        self.num = 1
        return self
    def __next__(self):
        if self.num <= self.user_input:
            self.fact *= self.num 
            self.num += 1
        else:
            raise StopIteration
        return self.fact

n = int(input("Enter a number to calculate factorial: "))
fact = Factorial(n)
print(max(fact))

