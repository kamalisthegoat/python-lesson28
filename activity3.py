class india():
    def capital(self):
        print("new delhi is the capital of india")

    def lang(self):
        print("hindi is the most spoken language of india")    

    def type(self):
        print("india is a devepoing country")    

class japan():
    def capital(self):
        print("Tokyo is the captial of japan")

    def lang(self):
        print("japanese is mostly spoken here")

    def type(self):
        print("Japan is a developed country")                

obj_in = india()
obj_japan = japan()

for country in(obj_in, obj_japan):
    country.capital()
    country.lang()
    country.type()
