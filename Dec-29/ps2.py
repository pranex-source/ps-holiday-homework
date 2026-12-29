"""
Binary search: print the number of comparisons in descending order 
"""
numbers = [90, 75, 60, 45, 30, 15, 5]
target = 155

low = 0
high = len(numbers) - 1
comparisons = 0
v=-1

while low <= high:
  mid = (low + high) // 2
  comparisons+=1
  if numbers[mid] == target:
    v=mid
    break
  elif numbers[mid] < target:
    high = mid - 1 
  else:
    low = mid + 1  
print("Comparisons:", comparisons)
print("Position:",v)
