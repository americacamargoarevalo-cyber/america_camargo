# America Camargo Arevalo
import turtle

espiral = turtle.Turtle()

for i in range(50):
    espiral.forward(i * 5)
    espiral.right(45)

turtle.done()