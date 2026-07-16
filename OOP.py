class Calculator:
    def square(self, x):
        return x * x
    def cube(self, x):
        return x * x * x
    def root(self, x):
        return x ** 0.5
    
print("Calculator Class Example:")
calc = Calculator()
number = int(input("Enter a number to perform calculations: " \
))
print(f"The square of {number} is: {calc.square(number)}")
print(f"The cube of {number} is: {calc.cube(number)}")
print(f"The square root of {number} is: {calc.root(number)}")