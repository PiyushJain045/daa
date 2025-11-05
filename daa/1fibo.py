res = [0,1]

def fibonacci_recursive(n):
    # Error handling for invalid input
    if n < 0:
        return "Fibonacci is not defined for negative numbers"
    
    # Base Case 1: The 0th Fibonacci number is 0
    if n == 0:
        return res[0]
    
    # Base Case 2: The 1st Fibonacci number is 1
    if n == 1:
        return res[1]
    
    # Recursive Step: F(n) = F(n-1) + F(n-2)
    # 
    else:
        return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)

def fibonacci_iterative(n):
    # Error handling for invalid input
    if n < 0:
        return "Fibonacci is not defined for negative numbers"
    
    # Handle the base cases
    if n == 0:
        return res[0]
    if n == 1:
        return res[1]

    # Initialize the first two numbers in the sequence
    a = 0
    b = 1
    
    # Loop from 2 up to n.
    # We already have the 0th and 1st numbers, so we start at 2.
    for _ in range(2, n + 1):
        # Calculate the next number in the sequence
        c = a + b
        res.append(c)
        
        # Shift the numbers for the next iteration:
        # 'a' becomes what 'b' was
        a = b
        # 'b' becomes the new number we just calculated
        b = c
        
    # 'b' holds the n-th Fibonacci number at the end
    return b


print(fibonacci_recursive(10))
print(fibonacci_iterative(10))
print(res)

# fibonacci_recursive(n)
# Time: O(2ⁿ) (Exponential) - Very slow. It recalculates the same values over and over.

# Space: O(n) (Linear) - Memory usage grows with n due to the depth of the recursive function calls.

# fibonacci_iterative(n)
# Time: O(n) (Linear) - Fast and efficient. The work is directly proportional to n.

# Space: O(1) (Constant) - Excellent memory usage. It uses the same small amount of memory no matter how large n is.