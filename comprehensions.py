numbers = [1, 2, 3, 4, 5]
evens = [n*2 for n in numbers]

# Conditional comprehension
even_squares = [n * n for n in numbers if n % 2 == 0]


labels = ["even" if n % 2 == 0 else "odd" for n in numbers]

names = ["aisha", "ravi", "meera"]
name_lenghts={name: len(name) for name in names}

# Dictionary comprehension
scores = {
    "Aisha": 92,
    "Ravi": 88,
    "Meera": 77,
    "Rahul": 56
}

passed = {name: marks for name, marks in scores.items() if marks >= 60}
print(passed)


#Generator expression
squares = (n*n for n in numbers)
print(squares)

colors = ["red", "pink", "blue"]
sizes = ["s", "m", "l"]


shirts = [(color, shirt) for color in colors for shirt in sizes]
print(shirts)