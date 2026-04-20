#class creation
class myclass:
     # private variable
    __privatevar = 27;
    # private method
    def __privmeth(self):
        print("im inside class myclass")
    #function to print value  of private variable
    def hello(self):
        print("private varible value: ",myclass.__privatevar)
#object creation and method call
foo = myclass()
foo.hello()
foo.privmeth()