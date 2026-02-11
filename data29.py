students = {
    "Arun": 78,
    "Bala": 85,
    "Charan": 92,
    "Deepa": 67,
    "Esha": 88
}
print("Students with scores above 80:")
for name, score in students.items():
    if score > 80:
        print(name, ":", score)
