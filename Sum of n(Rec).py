#Sum of n numbers using Recursion
def recursive_sum(n):
    # Base case: if n is 0, the sum is 0
    if n == 0:
        return 0
    # Recursive case: add n to the sum of numbers from 1 to n-1
    else:
        return n + recursive_sum(n - 1)
print(recursive_sum(6))