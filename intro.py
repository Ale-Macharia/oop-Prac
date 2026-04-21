
class Dog:
    def __init__(self, name, age, voice):
        self.name = name
        self.age = age
        self.voice = voice
    
    def sond(self):
        return f'This dog is {self.name} and it sounds like {self.voice} '
    
    def birthday(self):
        self.age = self.age + 1
        return f'Happy brthday {self.name}, you are now {self.age} years old.!!! {self.voice * 3}'

dog1 = Dog('Lexx', 4, 'Woff! ')
dog2 = Dog('Mercy',3, 'Woff! ')

# print(dog1.name)
# print()
# print(dog2.sond())

print(dog1.birthday())
