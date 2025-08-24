class HelloWorld:
    name: str = ""

    def __init__(self, name: str = None):
        if name and isinstance(name, str) and name != "":
            self.name = name
        else:
            self.name = "world"

    def say_hello(self)->None:
        print(f"Hello, {self.name}.\n")

def main():
    prompt: str = "Please enter your name.\n"
    name = input(prompt)
    obj = HelloWorld(name=name)
    obj.say_hello()

if __name__=="__main__":
    main()