"""
This module demonstrates:
- Creating a class with methods and attributes.
- Using a constructor (__init__) to initialize instance variables,
  which can be accessed using 'self' in all methods.
- Showing public, protected (_prefixed), and private (__prefixed) variables.
- Using a class variable and creating objects from the class.

Public attributes:
- gptmodel1: name of the first premium GPT model.
- gptmodel2: name of the second premium GPT model.
- gptmodel3: name of the third premium GPT model.

Class also contains:
- One class variable `platform`.
- One protected variable `_developer_notes`.
- One private variable `__internal_code`.
"""


class ListPremiumGPTModels:
    """A class to represent a list of premium GPT models with public, protected, and private attributes."""

    # Class variable (shared across all instances)
    platform = "AI Models Marketplace"

    def __init__(self, gptmodel1, gptmodel2, gptmodel3):
        """
        Initialize a ListPremiumGPTModels instance with three model names.

        Parameters
        ----------
        gptmodel1 : str
            Name of the first premium model.
        gptmodel2 : str
            Name of the second premium model.
        gptmodel3 : str
            Name of the third premium model.
        """
        self.gptmodel1 = gptmodel1   # public instance variable
        self.gptmodel2 = gptmodel2   # public instance variable
        self.gptmodel3 = gptmodel3   # public instance variable

        # Protected variable (convention that it should be treated as internal)
        self._developer_notes = "These models are for premium users."

        # Private variable (name‑mangled; not meant to be accessed directly)
        self.__internal_code = "SECRET_CODE_123"

    def gptmodel1info(self):
        """
        Print info about the first premium GPT model.
        """
        print(f'First top is the model that has been trained using GOOGLE: {self.gptmodel1}')

    def gptmodel2info(self):
        """
        Print info about the second premium GPT model.
        """
        print(f'Second top is the model that has been trained using Instagram: {self.gptmodel2}')

    def gptmodel3info(self):
        """
        Print info about the third premium GPT model.
        """
        print(f'Third top is the model that has been trained using Facebook: {self.gptmodel3}')

    def show_class_variable(self):
        """
        Print the shared class variable (platform).
        """
        print(f"Platform: {ListPremiumGPTModels.platform}")

    def show_protected(self):
        """
        Print the protected developer notes (intended for internal/dev use).
        """
        print(f"Developer notes: {self._developer_notes}")

    def show_private(self):
        """
        Print the private internal code (only meant to be accessed within the class).
        """
        print(f"Internal code: {self.__internal_code}")


# Object creation
listtopmodels = ListPremiumGPTModels("Gemini-10.5", "gpt-5.5", "gpt-5.9")

# Accessing instance and class variables

listtopmodels.gptmodel1info()       # public instance var
print(f'Other available models are:', listtopmodels.gptmodel2 +' and '+ listtopmodels.gptmodel3)
print(listtopmodels.platform)             # class var
print(listtopmodels._developer_notes)     # protected (by convention)
listtopmodels.show_private()              # private via method