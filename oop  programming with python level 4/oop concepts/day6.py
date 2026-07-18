class calculation:
    def area(self,shape,h,w=0):
        if (shape == 'circle'):
            return 3.14*(h**2)
        elif(shape == 'triangle'):
            return 1/2 * w * h
        elif(shape == 'rectangle'or shape == 'square'):
            return h*w
        else:
            return 'Invalid shape'
        

calculator = calculation()

structure = input("Enter the name of the shape:").lower()
if structure == 'circle':
    height = int(input("Enter the radius:"))
    print(calculator.area(structure,height))
else:
    height = int(input("Enter the height:"))
    width = int(input("Enter the length/width/base:"))
    print(calculator.area(structure,height,width))


