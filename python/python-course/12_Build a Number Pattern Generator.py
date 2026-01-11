### Build a Number Generator

### Note
    ### Regardless of the order of the requirment, when working with for loop. 
    ### I need to write the code for validation first, otherwise the code will not work.
def number_pattern(n):
    # 1. validate type
    if not isinstance(n, int):
        return "Argument must be an integer value."

    # 2. validate range
    if n < 1:
        return "Argument must be an integer greater than 0."

    # 3. run the for loop
    result = ""
    for i in range(1, n + 1):
        result += str(i) + " " 

    # 4. return
    return result.strip( ) # It removed the spaces before and after the text.
number_pattern(4)