# Variable Assignment & Bitwise Operations

# p = 9, q = 7, r = 9
# p = (1 + 5) & p
# p = p + p
# p = (3 + 9) ^ q
# r = 3 + p
# Print p + q + r

p, q, r = 9, 7, 9
p = (1 + 5) & p  # Bitwise AND
p = p + p
p = (3 + 9) ^ q  # Bitwise XOR
r = 3 + p
print(p + q + r)

#Basic IF and IF-ELSE Conditions
# DECLARE x: INTEGER
# READ x
# IF x >= 5 THEN
#     PRINT "x is greater than or equal to 5"
# END IF

x = int(input("Enter x: "))
if x >= 5:
    print("x is greater than or equal to 5")

#Even or Odd
# DECLARE num: INTEGER
# READ num
# IF num MOD 2 == 0 THEN
#     PRINT "Even"
# ELSE
#     PRINT "odd"
# END IF

num = int(input("Enter num: "))
if num % 2 == 0:
    print("Even")
else:
    print("odd")

#Positive or Negative
# DECLARE num: INTEGER
# READ num
# IF num >= 0 THEN
#     PRINT "POSITIVE"
# ELSE
#     PRINT "NEGATIVE"
# END IF

num = int(input("Enter num: "))
if num >= 0:
    print("POSITIVE")
else:
    print("NEGATIVE")

#IF-ELSE-IF Ladders
#Greatest of Two Numbers

# DECLARE num1: INTEGER
# DECLARE num2: INTEGER
# READ num1, num2
# IF num1 > num2 THEN
#     PRINT "num1 is greater"
# ELSE IF num2 > num1 THEN
#     PRINT "num2 is greater"
# ELSE IF num2 == num1 THEN
#     PRINT "Both are equal"
# END IF

num1 = int(input("Enter num1: "))
num2 = int(input("Enter num2: "))

if num1 > num2:
    print("num1 is greater")
elif num2 > num1:
    print("num2 is greater")
elif num2 == num1:
    print("Both are equal")
#Grading System

# DECLARE cn, cd, pm, dbms, ml: INTEGER
# READ cn, cd, pm, dbms, ml
# DECLARE per: REAL
# per = (cn + cd + pm + dbms + ml) / 5
# IF per >= 90 THEN
#     PRINT "A+"
# ELSE IF per >= 70 THEN
#     PRINT "B+"
# ELSE IF per >= 60 THEN
#     PRINT "A"
# ELSE IF per >= 50 THEN
#     PRINT "C"
# ELSE IF per >= 40 THEN
#     PRINT "D"
# ELSE
#     PRINT "F"
# END IF

cn, cd, pm, dbms, ml = map(int, input("Enter marks for 5 subjects: ").split())
per = (cn + cd + pm + dbms + ml) / 5.0

if per >= 90:
    print("A+")
elif per >= 70:
    print("B+")
elif per >= 60:
    print("A")
elif per >= 50:
    print("C")
elif per >= 40:
    print("D")
else:
    print("F")

#Nested Conditions & Coordinate Quadrants
# DECLARE quad1, quad2: INTEGER
# READ quad1, quad2
# IF (quad1 > 0) THEN
#     IF (quad2 > 0) THEN
#         PRINT "quadrant 1"
#     ELSE IF (quad2 < 0) THEN
#         PRINT "quadrant 4"
#     END IF
# END IF
# IF (quad1 < 0 AND quad2 > 0) THEN
#     PRINT "quadrant 2"
# ELSE IF (quad1 < 0 AND quad2 < 0) THEN
#     PRINT "quadrant 3"
# ELSE IF (quad1 == 0 AND quad2 == 0) THEN
#     PRINT "Origin"
# END IF

quad1 = int(input("Enter X coordinate: "))
quad2 = int(input("Enter Y coordinate: "))

if quad1 > 0:
    if quad2 > 0:
        print("quadrant 1")
    elif quad2 < 0:
        print("quadrant 4")

if quad1 < 0 and quad2 > 0:
    print("quadrant 2")
elif quad1 < 0 and quad2 < 0:
    print("quadrant 3")
elif quad1 == 0 and quad2 == 0:
    print("Origin")

#Login System (Nested IF)

# DECLARE uid, pass: STRING
# READ uid, pass
# IF uid == "TIT" THEN
#     IF pass == "TIT" THEN
#         PRINT "Welcome"
#     ELSE
#         PRINT "Invalid Password"
#     END IF
# ELSE
#     PRINT "Invalid uid"
# END IF

uid = input("Enter User ID: ")
password = input("Enter Password: ")

if uid == "TIT":
    if password == "TIT":
        print("Welcome")
    else:
        print("Invalid Password")
else:
    print("Invalid uid")

#Loops and Bitwise Expressions

# INTEGER a, b, cc
# a = 0, b = 0, cc = 0
# FOR EACH a FROM 1 to 5 LOOP
#     PRINT c
#     b = b + 1
#     cc = cc + b
# NEXT a
a = 0
b = 0
cc = 0
for a in range(1, 6): # Loop from 1 to 5
    print(cc)
    b = b + 1
    cc = cc + b



#While Loop

# INTEGER value, n
# value = 32, n = 1
# WHILE value GREATER THAN OR EQUAL TO n LOOP
#     value = value / 2
# END LOOP

value = 32
n = 1
while value >= n:
    value = value // 2

#Logic and Bitwise Shifts

# INTEGER a, b, c
# c = 12, b = 4
# a = c / b
# c = b >> a   // Bitwise Right Shift
# PRINT c

c = 12
b = 4
a = c // b       # Integer division, a becomes 3
c = b >> a       # 4 shifted right by 3 bits = 0
print(c)

#Complex Conditionals and Variable Manipulation

#Arithmetic & Logical Updates

# DECLARE p, q, r: INTEGER
# q = 30, p = 10, r = 20
# IF ((r > r + p)) THEN
#     q = 1
# ELSE
#     p = p - 2
#     r = r - 2
# END IF
#
# IF (r > (q + p) OR 1) THEN
#     q = (0 ^ 5)
#     p = p + 2
#     r = p + 2
# END IF
# PRINT p + q + r

q, p, r = 30, 10, 20

if r > (r + p):
    q = 1
else:
    p -= 2
    r -= 2

# "OR 1" in pseudocode typically evaluates to True
if (r > (q + p)) or 1:
    q = 0 ^ 5  # Bitwise XOR
    p += 2
    r = p + 2

print(p + q + r)

#Q2

# INTEGER p, q, r
# p = 4, q = 6, r = 5
# IF ((6 + p) & (7 ^ q) > (q ^ r)) THEN
#     p = p + 2
# END IF
# PRINT p + q + r

p, q, r = 4, 6, 5

# Using parentheses to explicitly match the pseudocode's order of operations
if ((6 + p) & (7 ^ q)) > (q ^ r):
    p = p + 2

print(p + q + r)

#1D Arrays (Creation, Sum, Max, Min)

# DECLARE a : ARRAY[0:4] OF INTEGER
# FOR i = 0 TO 4
#     READ a[i]
# END FOR
# FOR i = 0 TO 4
#     PRINT a[i]
# END FOR

a = [0] * 5  # Initializing an array of size 5

for i in range(5):
    a[i] = int(input(f"Enter element {i}: "))

for i in range(5):
    print(a[i])

#Sum of Array Elements

# DECLARE sum : INTEGER
# SET sum = 0
# DECLARE a : ARRAY[0:4] OF INTEGER
# FOR i = 0 TO 4
#     READ a[i]
# END FOR
# FOR i = 0 TO 4
#     sum = sum + a[i]
# END FOR
# PRINT sum

sum_val = 0
a = [0] * 5

for i in range(5):
    a[i] = int(input(f"Enter element {i}: "))

for i in range(5):
    sum_val += a[i]

print(sum_val)

#Finding the Maximum Element

# DECLARE a : ARRAY[5] OF INTEGER
# DECLARE max : INTEGER
# FOR i = 0 TO 4
#     READ a[i]
# END FOR
# SET max = a[0]
# FOR i = 0 TO 4
#     IF a[i] > max THEN
#         max = a[i]
#     END IF
# END FOR
# PRINT max

a = [0] * 5

for i in range(5):
    a[i] = int(input(f"Enter element {i}: "))

max_val = a[0]
for i in range(5):
    if a[i] > max_val:
        max_val = a[i]

print(max_val)

#Finding the Minimum Element

# DECLARE a : ARRAY[10] OF INTEGER
# DECLARE min : INTEGER
# FOR i = 0 TO 9
#     READ a[i]
# END FOR
# SET min = a[0]
# FOR i = 1 TO 9
#     IF min > a[i] THEN
#         min = a[i]
#     END IF
# END FOR
# PRINT min

a = [0] * 10

for i in range(10):
    a[i] = int(input(f"Enter element {i}: "))

min_val = a[0]
for i in range(1, 10):
    if min_val > a[i]:
        min_val = a[i]

print(min_val)

#2D Arrays (Matrices)

# DECLARE x : ARRAY[2][2] OF INTEGER
# FOR r = 0 TO 1
#     FOR c = 0 TO 1
#         PRINT x[r][c]
#     END FOR
# END FOR

# Assuming x is already populated
x = [[1, 2], [3, 4]]

for r in range(2):
    for c in range(2):
        print(x[r][c])

#Sum of a Matrix & Counting Even/Odd Elements

# DECLARE even : INTEGER, odd : INTEGER
# SET even = 0, SET odd = 0
# DECLARE y : ARRAY[3][3] OF INTEGER
# FOR r = 0 TO 2
#     FOR c = 0 TO 2
#         IF y[r][c] % 2 == 0 THEN
#             even = even + 1
#         ELSE
#             odd = odd + 1
#         END IF
#     END FOR
# END FOR
# PRINT "even no " + even
# PRINT "odd no " + odd

even = 0
odd = 0
y = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

for r in range(3):
    for c in range(3):
        if y[r][c] % 2 == 0:
            even += 1
        else:
            odd += 1

print("even no", even)
print("odd no", odd)

#Matrix Subtraction

# DECLARE x : ARRAY[3][3] OF INTEGER
# DECLARE y : ARRAY[3][3] OF INTEGER
# DECLARE z : ARRAY[3][3] OF INTEGER
# FOR r = 0 TO 2
#     FOR c = 0 TO 2
#         READ x[r][c]
#         READ y[r][c]
#         z[r][c] = x[r][c] - y[r][c]
#         PRINT z[r][c]
#     END FOR
# END FOR

# Initializing 3x3 matrices with zeros
x = [[0] * 3 for _ in range(3)]
y = [[0] * 3 for _ in range(3)]
z = [[0] * 3 for _ in range(3)]

for r in range(3):
    for c in range(3):
        x[r][c] = int(input(f"Enter x[{r}][{c}]: "))
        y[r][c] = int(input(f"Enter y[{r}][{c}]: "))
        z[r][c] = x[r][c] - y[r][c]
        print(z[r][c])

#Procedures (Functions that don't return a value)

# PROCEDURE pn(n: STRING)
#     PRINT n
# END PROCEDURE
# CALL pn("Ashish")
#
# PROCEDURE add(a: INTEGER, b: INTEGER)
#     PRINT a + b
# END PROCEDURE
# CALL add(2, 3)
#
# PROCEDURE cube(n: INTEGER)
#     PRINT n * n * n
# END PROCEDURE
# CALL cube(7)

def pn(n: str):
    print(n)
pn("Ashish")

def add(a: int, b: int):
    print(a + b)
add(2, 3)

def cube(n: int):
    print(n * n * n)
cube(7)

# Functions (Subroutines that return a value)

# FUNCTION add(a: INTEGER, b: INTEGER)
#     RETURN a + b
# END FUNCTION
# PRINT add(2, 3)
#
# FUNCTION aoc(rad: REAL) : REAL
#     RETURN 3.14 * rad * rad
# END FUNCTION
# PRINT aoc(6.6)
#
# FUNCTION max(a: INTEGER, b: INTEGER): INTEGER
#     DECLARE c : INTEGER
#     IF a > b THEN
#         c = a
#     ELSE
#         c = b
#     END IF
#     RETURN c
# END FUNCTION
# PRINT max(23, 6)

def add_func(a: int, b: int) -> int:
    return a + b
print(add_func(2, 3))

def area_of_circle(rad: float) -> float:
    return 3.14 * rad * rad
print(area_of_circle(6.6))

def get_max(a: int, b: int) -> int:
    c = 0
    if a > b:
        c = a
    else:
        c = b
    return c
print(get_max(23, 6))

# Absolute Value Function
#
# FUNCTION abs(a: INTEGER): INTEGER
#     DECLARE c: INTEGER
#     IF a > 0 THEN
#         c := a
#     ELSE
#         c := a * -1
#     END IF
#     RETURN c
# END FUNCTION
# PRINT abs(-5)

def get_abs(a: int) -> int:
    if a > 0:
        c = a
    else:
        c = a * -1
    return c

print(get_abs(-5))

# Factorial Function
#
# FUNCTION factorial(n: INTEGER)
#     DECLARE fact: INTEGER
#     SET fact := 1
#     FOR i = n TO 1 STEP -1
#         fact = fact * i
#     END FOR
#     RETURN fact
# END FUNCTION
# PRINT factorial(5)

def factorial(n: int) -> int:
    fact = 1
    # Python's range(start, stop, step) is exclusive of the stop value, so we use 0
    for i in range(n, 0, -1):
        fact = fact * i
    return fact

print(factorial(5))

#Modulo Addition Function
#
# INTEGER funn(INTEGER a, INTEGER b)
#     DECLARE c: INTEGER
#     SET c := 2
#     b := b mod c
#     a := a mod c
#     RETURN a + b
# END FUNCTION
# PRINT funn(9, 7)  // this equals 2

def funn(a: int, b: int) -> int:
    c = 2
    b = b % c
    a = a % c
    return a + b

print(funn(9, 7))  # 9%2 is 1, 7%2 is 1. 1 + 1 = 2

# Logic & Bitwise Function
#
# funn(Integer a, Integer b, Integer c)
#     IF ((a + c) < (b - a)) THEN
#         c = 4 + b
#         b = (c + c) + b
#     ELSE
#         c = (a + 3) ^ a
#         c = (10 & 8) + 6
#     END IF
#     RETURN a + b + c
# END funn


def funn_complex(a: int, b: int, c: int) -> int:
    if (a + c) < (b - a):
        c = 4 + b
        b = (c + c) + b
    else:
        c = (a + 3) ^ a  # Bitwise XOR
        # Overwrites the previous value of 'c'
        c = (10 & 8) + 6  # Bitwise AND, then Addition

    return a + b + c



# Read n
# i = 0, s = 0
# Function sample(int n)
#     while (n > 0)
#         r = n % 10
#         p = 8 ^ i
#         s = s + p * r
#         i++
#         n = n / 10
#     end while
#     return s

def sample(n: int) -> int:
    i = 0
    s = 0
    while n > 0:
        r = n % 10
        p = 8 ^ i        # Bitwise XOR
        s = s + p * r
        i += 1
        n = n // 10      # Integer division to drop the last digit
    return s

# Read number
# Function divisible(number)
#     even_counter = 0, num_remainder = number
#     while (num_remainder)  // Implicitly means > 0
#         digit = num_remainder % 10
#         if digit != 0 AND number % digit == 0 THEN
#             even_counter = even_counter + 1
#         end if
#         num_remainder = num_remainder / 10
#     end while
#     return even_counter

def divisible(number: int) -> int:
    even_counter = 0
    num_remainder = number

    while num_remainder > 0:
        digit = num_remainder % 10
        # Check that digit isn't 0 to avoid division by zero errors
        if digit != 0 and number % digit == 0:
            even_counter += 1
        num_remainder = num_remainder // 10

    return even_counter

# Integer countBits(Integer n)
#     Integer count = 0
#     while (n > 0)
#         count = count + (n mod 2)
#         n = n / 2
#     end while
#     return count
# end function

def count_bits(n: int) -> int:
    count = 0
    while n > 0:
        count = count + (n % 2)
        n = n // 2
    return count

# Integer funn(Integer a, Integer b, Integer c)
#     b = (a ^ 11) & b
#     for (each c from 3 to 6)
#         if (c < b || (a & c) < (3 - a)) THEN
#             a = (c + 2) + c
#             b = c + c
#             Jump out of the loop
#         end if
#     end for
#     return a + b
# end funn

def funn(a: int, b: int, c_initial: int) -> int:
    b = (a ^ 11) & b

    # Loop from 3 to 6 (inclusive)
    for c in range(3, 7):
        if (c < b) or ((a & c) < (3 - a)):
            a = (c + 2) + c
            b = c + c
            break  # "Jump out of the loop"

    return a + b

