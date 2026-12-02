def generate_numbers():

    num = 3
    print('Before entering in loop')

    while num < 10:
        print('Before yield num = ', str(num))
        yield num
        num += 1
        print('After yield num = ', str(num))



gen = generate_numbers()

print('Using next() function')
next(gen)
next(gen)


print('*'*20 )
print('Using loop')
for item in gen:
    print(item)