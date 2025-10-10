def minmax(data):
    if len(data) < 3:
        return "List must contain at least 3 numbers"
    smallest = min(data)
    largest = max(data)
    return smallest, largest
nums = [5, 10, -3, 7, 20]
print(minmax(nums))   
