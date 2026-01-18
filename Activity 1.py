class MyClass():
    __privateVar = 27;
    def __privMeth(self):
        print("I'm inside class Myclass")
    def hello(self):
        print("Private variable value",MyClass.__privateVar)

foo  = MyClass()
foo.hello()
foo.__privMeth
