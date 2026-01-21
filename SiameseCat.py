from Cat import Cat


class SiameseCat(Cat):

    def __init__(self, state: str, name: str):
        super().__init__(state, name)

    def display(self) -> None:
        print(" ^_^\n" + "(" + Cat.getEyesFromState(self.State) + ")\n" + " (\"\"\"\"\")~\n" + "  °°  °°")
