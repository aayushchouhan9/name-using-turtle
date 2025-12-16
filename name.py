import turtle as t

t1 = t.Turtle()
t1.speed(3)
t1.penup()
t1.goto(-350, 0)

colors = ["red", "green", "blue", "violet", "orange", "black", "brown", "purple", "cyan"]
name = "AAYUSHMAN"

for i in range(len(name)):
    t1.pencolor(colors[i % len(colors)])
    t1.write(name[i], font=("Arial", 40, "bold"))
    t1.forward(60)
    t1.speed(1)

t.done()
