class car:
    def no_of_wheels(self):
        print('most commonly cars have 4 wheels')

    def no_of_seaters(self):
        print('most commonly as per avg car space 4 people can sit in a normal car')

    def advantage(self):
        print('very comfortable for family travel')

class bus:
    def no_of_wheels(self):
        print('most commonly bus have 4 wheels')

    def no_of_seaters(self):
        print('most commonly as per avg bus space numerous people can accomadate')

    def advantage(self):
        print('available for cheap travel')

obj1=car()
obj2=bus()

for vehicle in(obj1,obj2):
    vehicle.no_of_wheels()
    vehicle.no_of_seaters()
    vehicle.advantage()
