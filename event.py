def register(name):
    if name:
        return "Registration successful: " + name
    return "Invalid name"

print(register("John"))