#1. Ask your favorite VA to “Write a function called repeat that takes a string and an integer and prints the string the given number of times.”

def repeat(text, n):
    for _ in range(n):
        print(text)

#2. If the result uses a for loop, you could ask, “Can you do it without a for loop?” It's funny cause it wrote what yours had in the exercise you posted.

def repeat(text, n):
    print(text * n)

#3. Pick any other function in this chapter and ask a VA to write it. The challenge is to describe the function precisely enough to get what you want. Use the vocabulary you have learned so far in this book.

def draw_triangle(height):
    for i in range(1, height + 1):
        print("*" * i)

#4. Ask a VA what’s wrong with this version of print_twice.
def print_twice(string):
    print(string)
    print(string)

#5. Write a function named print_right that takes a string named text as a parameter and prints the string with enough leading spaces that the last letter of the string is in the 40th column of the display.

def print_right(text):
    spaces_forty = 40 - len(text)
    outcome = " " * spaces_forty +text

#I don't think I did it right!!

#6. Write a function called triangle that takes a string and an integer and draws a pyramid with the given height, made up using copies of the string. Here’s an example of a pyramid with 5 levels, using the string 'L'.

def triangle(char, height):
    for i in range(1, height + 1):
        print(char * i)
triangle("L", 5)

#7.

def rectangle(char, height, width):
    for _ in range(height):
       row = char * width
       print(row)
rectangle('H', 5, 4)

#8.

def bottle_verse(n):
   if n > 1:
      print (f"bottle_verse(n - 1) bottles of beer on the wall")
      if n -1 == 1:
           print("1 bottle of beer on the wall\n")
        elif n == 1
for n in range(99, 0, -1):
            bottle_verse(n)