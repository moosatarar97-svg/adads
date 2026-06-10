class Dog:
    # Class variable - shared by all instances
    animal = "Dog"
    
    def __init__(self, breed, colour):
        # Instance variables - unique to each object
        self.breed = breed
        self.colour = colour
    
    def display(self):
        print(f"Animal : {Dog.animal}")
        print(f"Breed  : {self.breed}")
        print(f"Colour : {self.colour}")


# Two different objects for different breeds
dog1 = Dog("Labrador", "Golden")
dog2 = Dog("German Shepherd", "Black and Brown")

print("--- Dog 1 ---")
dog1.display()

print("\n--- Dog 2 ---")
dog2.display()