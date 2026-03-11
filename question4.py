# Define the Dog class with its own implementation of make_sound()
class Dog:
    def make_sound(self):
        return "Woof!"

# Define the Cat class with its own implementation of make_sound()
class Cat:
    def make_sound(self):
        return "Meow!"

# Define a function that works with any object that has a make_sound() method
def process_sound(sound_object):
        print(sound_object.make_sound())

# Demonstration: creating Dog and Cat objects and pass them to process_sound()
dog = Dog()
cat = Cat()

process_sound(dog)
process_sound(cat)
