from random import randint


class Dice:
    def __init__(self, rolls):
        self.rolls = rolls
        self.count = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.count < self.rolls:
            self.count += 1
            return randint(1, 6)
        else:
            raise StopIteration


n = int(input("Enter the amount of dice you want to roll: "))
dice = Dice(n)

# using loop to output the result
"""
for item in dice:
    print(item, end=" ")
"""

# list comprehension to output the result
dice_rolls = [roll for roll in Dice(n)]  # have to use the constructor
print(dice_rolls)
