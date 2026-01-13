from enum import auto, IntEnum


class CardColor(IntEnum):
    """
    Enum class for the color of the card
    """
    RED = 0
    BLUE = auto()
    GREEN = auto()
    YELLOW = auto()
    CRAZY = auto()


class CardLabel(IntEnum):
    """
    Enum class for the value of the card
    """
    ZERO = 0
    ONE = auto()
    TWO = auto()
    THREE = auto()
    FOUR = auto()
    FIVE = auto()
    SIX = auto()
    SEVEN = auto()
    EIGHT = auto()
    NINE = auto()
    SKIP = auto()
    REVERSE = auto()
    DRAW_TWO = auto()
    CRAZY = auto()
    DRAW_FOUR = auto()


class Card:
    def __init__(self, color: CardColor, label: CardLabel) -> None:
        """
        Constructor for the Card class

        Args:
            color (CardColor): The color of the card
            label (CardLabel): The label of the card

        Returns:
            None

        Complexity:
            Best Case Complexity:O(1)
            Worst Case Complexity:O(1)
        """
        self.color = color
        self.label = label

    def __eq__(self, other: object) -> bool:
        """
        Checks if two Card objects are equal.

        Args:
            other (object): The object to compare with the current Card instance.

        Returns:
            bool: True if both cards have the same color and label, otherwise False.

        Complexity:
            Best Case Complexity: O(1)
            Worst Case Complexity: O(1)
        """
        return self.color == other.color and self.label == other.label

    def __lt__(self, other: object) -> bool:
        """
        Checks if the current Card object is less than another Card object.

        Args:
            other (object): The object to compare with the current Card instance.

        Returns:
            bool: True if the current Card is less than the other Card, otherwise False.

        Complexity:
            Best Case Complexity: O(1)
            Worst Case Complexity: O(1)
        """
        if self.color == other.color:
            return self.label.value < other.label.value
        return self.color.value < other.color.value

    def __le__(self, other: object) -> bool:
        """
        Checks if the current Card object is less than or equal to another Card object.

        Args:
            other (object): The object to compare with the current Card instance.

        Returns:
            bool: True if the current Card is less than or equal to the other Card, otherwise False.

        Complexity:
            Best Case Complexity: O(1)
            Worst Case Complexity: O(1)
        """
        return self == other or self < other

    