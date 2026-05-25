import turtle

def pythagoras_tree(t, size, level):
    if level == 0:
        return
    t.forward(size)
    t.left(45)
    pythagoras_tree(t, size * 0.7, level - 1)
    t.right(90)
    pythagoras_tree(t, size * 0.7, level - 1)
    t.left(45)
    t.backward(size)

level = int(input("Рівень рекурсії: "))
t = turtle.Turtle()
t.speed(0)
t.left(90)
t.up()
t.goto(0, -200)
t.down()
pythagoras_tree(t, 100, level)
turtle.done()
