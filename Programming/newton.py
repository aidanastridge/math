# Square root guess

#squares value
def square(x):
    return x*x

# finds square root through iteration
def sqrt(x):
    if x < 0:
        raise ValueError("Cannot compute square root of a negative number")
    else:
        return sqr_iter(1,x)

def average(x,y):
    return (x+y)/2

def improve(guess,x):
    return average(guess, x/guess)

def good_enough(guess, x):
    return abs(square(guess)-x) < 0.001

def sqr_iter(guess, x):
    if good_enough(guess, x):
        return guess
    return sqr_iter(improve(guess, x),x)

#Cube root

def newton(x,y):
    return ((x / (y*y)) + (2 * y))/ 3

def cube_rt(x):
    if x < 0:
        raise ValueError("Cannot compute cube root of a negative number")
    else:
        return cube_iter(1,x)

def cube(x):
    return x*x*x

def cube_iter(guess, x):
    if good_enough_two(guess, x):
        return guess
    return cube_iter(improve_two(guess, x),x)

def good_enough_two(guess, x):
    return abs(cube(guess)-x) < 0.001

def improve_two(guess,x):
    return ((x / (guess*guess)) + (2 * guess))/ 3

print(cube_rt(27))

def cube_root(x):
    def cube(x):
        return x*x*x

    def good_enough(guess, x):
        return abs(cube(guess)-x) < 0.001

    def improve(guess,x):
        return ((x / (guess*guess)) + (2 * guess))/ 3

    def cube_iter(guess, x):
        if good_enough(guess, x):
            return guess
        return cube_iter(improve(guess, x),x)

    if x < 0:
        raise ValueError('Error') 
    return cube_iter(1,x)

print(cube_root(27))
