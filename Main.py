

class Car:

    def __init__(self,shape,width,color,speed):
        self.shape = shape
        self.width = width
        self.color = color
        self.speed = speed

    def get_val(self):
        print(self.speed)

    def change_val(self,new_speed):
        self.speed = new_speed
        print(self.speed)
    
    def user_input(self):
        self.color = input("what color do you want the car to be? ")
        print(self.color)

    def show(self):
        print("Your car is a {} shape, it is {} wide, it is {}, and it can go {} Fast ".format(self.shape,self.width,self.color,self.speed))

car1 = Car('rectangular','1m','red','120 kmph')
car1.user_input()
car1.get_val()
car1.change_val('140 kmph')
car1.show()

car2 = Car('circular','1.5 m','red','140kmph')
car2.user_input()
car2.get_val()
car2.change_val('160 kmph')
car2.show()

         
