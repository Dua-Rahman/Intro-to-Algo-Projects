def duplicate(nums):
    # Iterate over each element in the list
    for i in range(len(nums)):
        # Compare with every subsequent element
        for j in range(i + 1, len(nums)): #+1 so it compares with the one after it
            if nums[i] == nums[j]:
                return True  # Return True as soon as a duplicate is found
    return False  # Return False if no duplicates are found



print (duplicate(nums=[5,9,28,6,7]))



def count_one(n):
    # Convert the number to its binary string representation and count the '1' bits
    return bin(n).count('1')

print((count_one(5)), (count_one(11)))


def count_words(s):
    # Convert the string to lowercase to make the counting case-insensitive
    s = s.lower()
    
    # Split the string into words
    words = s.split()
    
    # Initialize an empty dictionary to store word counts
    word_count = {}
    
    # Count the occurrences of each word
    for word in words:
        if word in word_count:
            word_count[word] += 1
        else:
            word_count[word] = 1
    
    # Print the word counts
    for word, count in word_count.items():
        print(f"{word} = {count}")

# Test the function
count_words("Test this test")
count_words("a dog a cat")



def print_sublists(L):
    # The length of the list
    n = len(L)
    
    # Loop over all possible lengths of sublists (from 1 to n)
    for i in range(1, n + 1):
        # Loop over all possible starting points of sublists
        for j in range(n - i + 1):
            # Print the sublist from index j to j+i
            print(L[j:j + i])

# Test the function
L = [1, 2, 3]
print_sublists(L)




# Dictionary to store previously computed results
memo = {}

def sumsquares(n):
    # If the result is already computed, return it from the memo dictionary
    if n in memo:
        return memo[n]
    
    # Compute the sum of squares for the current n
    result = sum(i ** 2 for i in range(1, n + 1))
    
    # Store the result in the memo dictionary for future use
    memo[n] = result
    
    return result

# Test the function
print(sumsquares(3))  # Output should be 13 (1^2 + 2^2 + 3^2)
print(sumsquares(5))  # Output should be 55 (1^2 + 2^2 + 3^2 + 4^2 + 5^2)

# The second time sumsquares is called with the same value, it should be O(1)
print(sumsquares(3))  # This should return 13 instantly from memo





def farthest_pair(x_values, y_values):
    max_distance = 0
    farthest_points = None
    
    # Compare every pair of points
    for i in range(len(x_values)):
        for j in range(i + 1, len(x_values)):
            # Calculate the squared distance between the two points (no square root)
            dist_squared = (x_values[j] - x_values[i]) ** 2 + (y_values[j] - y_values[i]) ** 2
            
            # If the squared distance is larger than the current max, update it
            if dist_squared > max_distance:
                max_distance = dist_squared
                farthest_points = ((x_values[i], y_values[i]), (x_values[j], y_values[j]))
    
    # Get the square root of the max distance squared (optional, if you want the actual distance)
    max_distance = max_distance ** 0.5  # Square root calculation
    
    return farthest_points, max_distance

# Example usage
x_values = [1, 2, 3, 4]
y_values = [1, 2, 3, 4]

farthest_points, max_dist = farthest_pair(x_values, y_values)
print("Farthest points:", farthest_points)
print("Maximum distance:", max_dist)



