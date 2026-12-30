
class ksort:
    def __init__(self):
        self.items = [None] * 799

    def index(self, s: str) -> int:
        if not self.is_valid(s):
            return -1
        return (ord(s[0]) - 97) * 100 + int(s[1:])

    def add(self, s: str) -> bool:
        ind: int = self.index(s)
        if ind < 0:
            return False
        self.items[ind] = s
        return True

    def is_valid(self, s: str) -> bool:
        if len(s) == 3 and s[0] in 'abcdefgh' and s[1] in '0123456789' and s[2] in '0123456789':
            return True
        return False



