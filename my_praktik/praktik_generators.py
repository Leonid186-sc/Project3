#nums = [1, 2, 3]
#def square_generator(nums):
#    for num in nums:
#        yield num ** 2

#square = square_generator(nums)

#print(next(square))
#print(next(square))
#print(next(square))



import random

def random_mumber_generator(start, stop):
    while True:
        yield random.randint(start, stop)

gen = random_mumber_generator(1, 10)
print(next(gen))
print(next(gen))

