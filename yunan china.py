class dog:
    animal="dog"
    def __init__(self,breed,color):
        self.breed=breed
        self.color=color
rodger=dog("pug","brown")
buzo=dog("bulldog","black")

print("rodger details")
print("rodger is a=",rodger.animal)
print("breed=",rodger.breed)
print("color=",rodger.color)

print("buzo details=")
print("buzo is a=",buzo.animal)
print("breed=",buzo.breed)
print("color=",buzo.color)