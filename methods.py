"""
Class illustrating three different method types in Python:

1. Instance method (displayaddress):
   - Bound to an object (instance) of the class.
   - Takes 'self' as first parameter.
   - Can access and modify instance variables (like self.branch_address).

2. Static method (displaybranch):
   - Decorated with @staticmethod.
   - Not tied to an object or the class; behaves like a normal function.
   - Cannot access 'self' or 'cls'; you must pass data as arguments.
   - Good for utility functions related to the class but not the instance.

3. Class method (displaycreds):
   - Decorated with @classmethod.
   - Takes 'cls' as first parameter, which refers to the class itself.
   - Can access class variables (like userid, password) but not instance variables.
   - Useful for operations on the class or for alternate constructors.
"""



class methodsexamples:
    userid = 'Nikitha'
    password = '12345'

    def __init__(self, branch_name: str, address_name: str):
        self.branch_name = branch_name
        self.branch_address = address_name

    @staticmethod
    def displaybranch(branch_name):
        print("Welcome to", branch_name)

    def displayaddress(self):
        print(self.branch_address)

    @classmethod
    def displaycreds(cls):
        print("Hello", cls.userid, '!!')
        print("This is your one time password:", cls.password)


userinfo = methodsexamples("Kingston Branch", "3829 Victoria Street")
userinfo.displaybranch(userinfo.branch_name)          # static method (no self)
userinfo.displayaddress()                              # instance method (uses self)
userinfo.displaycreds()                                # class method (uses cls)
