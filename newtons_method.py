'''
resources used:
https://www.youtube.com/playlist?list=PLSE7WKf_qqo1T5VV1nqXTj2iNiSpFk72T
https://www.w3schools.com/python/ref_func_round.asp
ChatGPT, for helping diagnose a logic error in my check_if_same() function, basically i forgot to return False if they arent equal which made the loop not run at all so yeah im a bit stupid, it pointed this out to me and i implemented the fix myself

newton's method formula:

                f(num1)
num2 = num1  -  --------
                f'(num1)
'''

import sympy as sp
x = sp.Symbol("x") # define x as symbol to use

def get_equation(): # ask user to input equation
    print("\n")
    inputted_equation = input("Enter function in terms of x, using python syntax. Example: 4*x**3 means 4x^3: ")
    return inputted_equation

def get_starting_value(): # ask user to input starting value
    starting_value = float(input("Enter starting value: "))
    return starting_value

def get_decimal_places(): # ask user to input num of d.p.
    decimal_places = int(input("Enter number of decimal places of accuracy: "))
    return decimal_places

def f_of_x(expr, value): # plug value into equation
    return expr.subs(x, value)

def df_by_dx(expr, value): # plug value value into differentiated equation
    diff_equation = sp.diff(expr) # differentiates equation
    return diff_equation.subs(x, value)

def check_if_same(val_1, val_2, dp): # checks if values are equal to specified d.p.
    if round(val_1, dp) == round(val_2, dp):
        return True
    return False



def main():
    # get setup values
    equation = get_equation()
    equation = sp.sympify(equation) # convert string equation into what sympy handles 
    starting_value = get_starting_value()
    decimal_places = get_decimal_places()

    # list for all x values
    values = []
    values.append(starting_value) # first value

    # get 2nd value to start the loop
    next_val = starting_value - (f_of_x(equation, starting_value) / df_by_dx(equation, starting_value)) # get new x value
    values.append(next_val) # second value

    n = 0
    # stop when values[n] and values[n+1] are equal to deired num of d.p.
    while check_if_same(values[n], values[n+1], decimal_places) == False:
        n += 1 # increment values being compared
        next_val = values[n] - (f_of_x(equation, values[n]) / df_by_dx(equation, values[n])) # calculate new value
        values.append(next_val) # set new values[n+1]

    # values merged
    print(f"Root = {values[n]}")



main()
