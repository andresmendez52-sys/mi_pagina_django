WIDTH = 500
HEIGHT = 400

x = 250
y = 200
speed = 4

def draw():
    screen.clear()
    screen.fill("black")
    screen.draw.filled_rect(Rect((x, y), (50, 50)), "red")

def update():
    global x
    
    x += speed
    
    if x > WIDTH:
        x = -50