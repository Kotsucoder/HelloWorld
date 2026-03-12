class Greeting:
    def __init__(self, message):
        self.message = message

    def display(self):
        print(self.message)

class HelloWorld(Greeting):
    def __init__(self):
        super().__init__("Hello World")
    

def create_greeting():
    return HelloWorld()

if __name__ == '__main__':
    greeting = create_greeting()
    greeting.display()