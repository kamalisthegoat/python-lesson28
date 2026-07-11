class reversing:
    def __init__(self, text):
        self.__text = text

    def reversed(self):
        words = self.__text.split()
        return " ".join(words[::-1])

s = input("Enter a string: ")
obj = reversing(s)

print("the string after reversed is :", obj.reversed())