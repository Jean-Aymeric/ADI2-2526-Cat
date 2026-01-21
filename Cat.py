from abc import ABC, abstractmethod


class Cat(ABC):
    __DEFAULT_STATE = "Sleeping"
    __DEFAULT_NAME = "Minou"
    __NUMBER_OF_LIVES = 9

    __state: str
    __name: str
    __numberOfLives: int

    def __init__(self, state: str = __DEFAULT_STATE, name: str = __DEFAULT_NAME):
        self.__state = state
        self.__name = name
        self.__numberOfLives = Cat.__NUMBER_OF_LIVES

    @classmethod
    def getEyesFromState(cls, state: str) -> str:
        match state:
            case "Sleeping":
                return "- -"
            case "Awake":
                return "o o"
            case _:
                return "x x"

    @abstractmethod
    def display(self) -> None:
        pass

    def die(self) -> None:
        if self.__numberOfLives > 0:
            self.__numberOfLives -= 1
        if self.__numberOfLives == 0:
            self.__state = "Dead"

    def sleep(self) -> None:
        if self.__state != "Dead":
            self.__state = "Sleeping"

    def wakeUp(self) -> None:
        if self.__state != "Dead":
            self.__state = "Awake"

    @property
    def State(self) -> str:
        return self.__state

    @property
    def Name(self) -> str:
        return self.__name

    @Name.setter
    def Name(self, name: str) -> None:
        self.__name = name

    @property
    def NumberOfLives(self) -> int:
        return self.__numberOfLives
     