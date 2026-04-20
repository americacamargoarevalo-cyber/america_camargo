# America Camargo Arevalo

import turtle

flor = turtle.Turtle()
flor.speed(0)

colores = ["red", "blue", "yellow", "green", "purple", "orange"]

for i in range(36):
    flor.color(colores[i % 6])
    flor.circle(100)
    flor.left(10)

turtle.done()