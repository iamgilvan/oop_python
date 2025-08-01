from item import Item
class Phone(Item):
    def __init__(self, name: str, price: float, quantity: int = 0, broken_phones=0):
        # call to super function to have access to all attributes / methods
        super().__init__(
            name, price, quantity
        )
        # Run validations to reciveid arguments
        assert broken_phones >= 0 , f"Broken Phones {quantity} is not greater than or equal to zero"

        # Assign to self object
        self.broken_phones = broken_phones
