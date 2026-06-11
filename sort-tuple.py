#We can't sort a tuple in place, sorted function also returns a list rather than tuple
numbers = (30, 10, 20)
sorted_numbers = sorted(numbers)
# List have sort function but tuple don't 
desc_sorted_numbers = sorted(numbers, reverse=True)
print(desc_sorted_numbers)