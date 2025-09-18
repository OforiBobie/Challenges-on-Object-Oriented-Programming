#creating a class
class Point:
    #constuctor
    def __init__(self,x,y):
        self.x=x
        self.y=y
    #method to add two point
    def __add__(self,other):
        return Point(self.x*other.x,self.y*other.y)
    #method to dispaly pooint
    def __str__(self):
        return f"Addition of the two points ({self.x},{self.y})"
    #method to display the output in a readable format
    def __str__(self):
        return f"Addition: ({self.x},{self.y})"
#object
p1=Point(3,4)
p2=Point(8,0)
print(p1*p2)