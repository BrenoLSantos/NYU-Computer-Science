_CLASS NOTES ON FUNCTION DEFINITION_

Beyond the built-in functions, Python allows the user to build their own differentiated functions
1) the initial structure for function definition is 'def function_name(parameter1, parameter2):'
   - The process is always started by the 'def' keyword, followed by the function name (recommended to use snake case), and its parameters (each for those for an expected argument when the function is called in the program)
2) IPO docstring: between the use of head of the function and its operations body, it's highly recommend to add the Input-Processing-Output docummentation of the function
   - it's represented by a couple of paragraphs delimited by " or ', as comments
   - first line: what the function does (a brief summarize)
   - following lines: all the arguments (and their data types) the function expects, and what each represents. Same for the return values of the function
   - it means a more organized program, mainly when working with others on the same code
4) function body: all the operations with the provided arguments
   - In Python's built in chr() function, for example, its entire operation that seeks a character from the integer provided by the user is nested in the function body. We don't have access to it, but each built-in functions has dozens of operations going on.
5) return value: after all the operations are written, use the 'return' keyword so the function will hold a value
   - for a function called sum() for example, the function body would be the operations (sum of all provided arguments), and the return would be the final sum
   - a function body can have many return values that are only reached depending on conditions (if-elif-else statements)
   - 'return' exits the current function and—optionally—sends a value back to the code that called it (Python returns None by default)
6) function call: after the function body and its return values are all set, you can call it any time during the code to accomplish its operations
   - a functions that has a set return value is stored in a variable
   - 'return' is different to 'print()', if there's a print() operation in the function body it will be executed after the function is called. Now, if there's no return value defined, the function will hold 'None'
   - Phython raised 'TypeError' if the number of argument provided when it's called is less or more than the expected
   - to avoid dangerous lines, the initial structure for function definition could be given a default value for each parameter (e.g. 'def function_name(parameter1=0, parameter2=1):'

PYTHON BUILT-IN FUNCTIONS COVERED DURING THE COURSE

- print() : to display a message or value on the screen.
- input() : to prompt the user for input (usually stored in a variable).
- type() : to identify the data type of a value or object.
- str() : to convert a value into a string.
- int() : to convert a value into an integer.
- float() : to convert a value into a floating-point number (decimal).
- bool() : to convert a value into a Boolean (True or False).
- chr() : to convert an integer (Unicode code point) into its corresponding character.
- ord() : to return the Unicode code point of a character as an integer.
- range() : to generate a sequence of integers, commonly used in loops.
- len() : to return the number of items in an object (e.g., characters in a string or elements in a list).
- max() : to return the largest item in an iterable or the largest of multiple arguments.
- min() : to return the smallest item in an iterable or the smallest of multiple arguments.
- sum() : to calculate the sum of all items in an iterable.
- sorted() : to return a new sorted list from an iterable without modifying the original.
- open() : to open a file for reading, writing, or appending.

OTHER IMPORTANT BUILT-IN FUNCTIONS

