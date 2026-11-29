S1= 1
type(S1)                                        # used to check the datatype of object S1

mirthful_addition = 12381 + 91817               # + operator is used to perform addition operation
amazing_subtraction = 981 - 312                 # - operator is used to perform subtraction operation
trippy_multiplication = 38 * 902                # * operator is used to perform multiplication operation
happy_division = 540 / 45                       # / operator is used to perform division operation
sassy_combinations = 129 * 1345 + 120 / 6 - 12  # The python interpreter follows the order of operations (PEMDAS) to evaluate this expression, which includes multiplication, division, addition, and subtraction.

print(mirthful_addition)
print(amazing_subtraction)
print(trippy_multiplication)
print(happy_division)
print(sassy_combinations)

remainder = 1398%11                            # % operator is used to find the remainder of a division operation
quotient = 1398//11                            # // operator is used to find the quotient of a division operation
value = 1398/11                                # / operator is used to find the value of a division operation

print(remainder)
print(quotient)
print(value)

# PRECEDENCE OF OPERATORS IN PYTHON
#____________________________________________________________________________________________________________
#| Order |            Symbols               |                    Operator types                              |
#|_______|__________________________________|________________________________________________________________|
#|  1	 |  ()   []   ->   .   ::	        |  Function call, scope, array/member access                     |  () -> Parameters, []-> Indexing, -> -> Pointer access, . -> Member access, :: -> Scope resolution
#|  2	 |  !   ~   -   +   *   &   sizeof  |  (most) unary operators, sizeof and type casts (right to left) |  ! -> Logical NOT, ~  -> Bitwise NOT, - -> Negation, + -> Unary plus, * -> Dereference, & -> Address-of, sizeof -> Size of object
#|       |  type cast   ++   --  	        |                                                                |  typecast -> Type casting, ++ -> Increment, -- -> Decrement
#|  3	 |  *   /   % MOD	                |   Multiplication, division, modulo                             |  * -> Multiplication, / -> Division, % -> Modulo
#|  4	 |  +   -	                        |   Addition and subtraction                                     |  + -> Addition, - -> Subtraction
#|  5    |	<<   >>                         |	Bitwise shift left and right                                 |  << -> Bitwise left shift, >> -> Bitwise right shift
#|  6	 |  <   <=   >   >=	                |   Comparisons: less-than and greater-than                      |  < -> Less than, <= -> Less than or equal to, > -> Greater than, >= -> Greater than or equal to
#|  7	 |  ==   !=	                        |   Comparisons: equal and not equal                             |  == -> Equal to, != -> Not equal to
#|  8	 |  &	                            |   Bitwise AND                                                  |  
#|  9	 |  ^	                            |   Bitwise exclusive OR (XOR)                                   |
#|  10	 |  |	                            |   Bitwise inclusive (normal) OR                                |
#|  11	 |  &&	                            |   Logical AND                                                  |
#| 12    |  ||	                            |   Logical OR                                                   |
#|  13	 |  ? :	                            |   Conditional expression (ternary)                             | ? -> If true, : -> Else
#|  14   |  =   +=   -=   *=   /=   %=   &= |   Assignment operators (right to left)                         | = -> Assignment, += -> Add and assign, -= -> Subtract and assign, *= -> Multiply and assign, /= -> Divide and assign, %= -> Modulus and assign, &= -> Bitwise AND and assign
#|       |  |=   ^=   <<=   >>=	            |                                                                | |= -> Bitwise OR and assign, ^= -> Bitwise XOR and assign, <<= -> Left shift and assign, >>= -> Right shift and assign
#|  15   |  ,	                            |   Comma operator                                               | , -> Comma operator used to separate expressions, function arguments, or items in a list
#|_______|__________________________________|________________________________________________________________|

# ""  -> Double quotes are used to define string literals in Python. They can be used interchangeably with single quotes ('') to create strings. For example, both "Hello" and 'Hello' are valid string representations in Python. Double quotes are often preferred when the string contains single quotes, as it avoids the need for escaping them.
# """ -> Triple quotes are used to define multi-line string literals in Python. They can be used with either double quotes (""") or single quotes ('''). Triple quotes allow you to create strings that span multiple lines without the need for explicit line continuation characters. They are commonly used for docstrings, which are documentation strings that describe the purpose and usage of functions, classes, or modules.

# If you use int() on a floating point string value, it will raise a ValueError: example :-  string_float = "7.5" print int(string_float)

float_1 = 0.25
float_2 = 40.0
product = float_1 * float_2
print(product)
big_string = "The product was " + str(product)
print(big_string)

skill_completed = "Python Syntax"
exercises_completed = 13
#The amount of points for each exercise may change, because points don't exist yet
points_per_exercise = 5
point_total = 100
result = exercises_completed * points_per_exercise
point_total += result
print("I got " + str(point_total) + " points!")

meal = 44.50
tax = 6.75/100
tip = 15/100
meal = meal + meal*tax
print(meal)
total = meal + meal*tip
print(total)

from datetime import datetime       # importing the datetime module from the datetime library to work with date and time in Python
# All methods in the datetime module are as follows:

# datetime.now()                                                                             - returns the current local date and time
# datetime.today()                                                                           - returns the current local date and time (same as now())
# datetime.fromtimestamp(timestamp)                                                          - returns the local date and time corresponding to the given timestamp
# datetime.utcfromtimestamp(timestamp)                                                       - returns the UTC date and time corresponding to the given timestamp
# datetime.strptime(date_string, format)                                                     - parses a string representing a date and time according to the given format and returns a datetime object
# datetime.strftime(format)                                                                  - formats a datetime object as a string according to the given format
# datetime.date()                                                                            - returns the date part of a datetime object
# datetime.time()                                                                            - returns the time part of a datetime object
# datetime.combine(date, time)                                                               - combines a date and a time into a single datetime object
# datetime.replace(year, month, day, hour, minute, second, microsecond)                      - returns a new datetime object with the specified components replaced
# datetime.timedelta(days, seconds, microseconds, milliseconds, minutes, hours, weeks)       - represents a duration of time and can be used for arithmetic operations with datetime objects
# datetime.max                                                                               - returns the maximum representable datetime object
# datetime.min                                                                               - returns the minimum representable datetime object

print(datetime.now())               # printing the current date and time using the now() method of the datetime class

# The methods can also be used seperately to find the specific method --> .year, .month, .day, .hour, .minute, .second, .microsecond
print ('%02d/%02d/%04d', datetime.now().day, datetime.now().month, datetime.now().year)  # %02d is used to format the day and month as two-digit numbers with leading zeros if necessary, and %04d is used to format the year as a four-digit number. The resulting string will be in the format "DD/MM/YYYY".
