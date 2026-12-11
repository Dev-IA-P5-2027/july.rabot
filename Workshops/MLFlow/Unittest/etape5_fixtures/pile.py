class Pile:
    """Pile LIFO : le dernier élément ajouté est le premier retiré."""

    def __init__(self):
        self._elements = []

    def empiler(self, element):
        self._elements.append(element)

    def depiler(self):
        if not self._elements:
            raise IndexError("la pile est vide")
        return self._elements.pop()

    def sommet(self):
        if not self._elements:
            raise IndexError("la pile est vide")
        return self._elements[-1]

    def est_vide(self) -> bool:
        return not self._elements

    def __len__(self):
        return len(self._elements)
