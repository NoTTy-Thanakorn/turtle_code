import turtle
import random

class PolygonArt:
    def __init__(self):
        turtle.colormode(255)
        turtle.bgcolor("black")
        turtle.speed(0)
        turtle.tracer(0)

    def rand_color(self):
        return (random.randint(60, 255), random.randint(60, 255), random.randint(60, 255))

    def draw_polygon(self, sides, size, x, y, heading, thickness, color):
        turtle.penup()
        turtle.goto(x, y)
        turtle.setheading(heading)
        turtle.pensize(thickness)
        turtle.color(color)
        turtle.pendown()
        for _ in range(sides):
            turtle.forward(size)
            turtle.left(360 / sides)
        turtle.penup()

    def generate(self, sides_list, count):
        for _ in range(count):
            sides = random.choice(sides_list)
            size = random.randint(30, 140)
            x = random.randint(-320, 320)
            y = random.randint(-260, 260)
            heading = random.randint(0, 360)
            color = self.rand_color()
            thickness = random.randint(1, 5)

            self.draw_polygon(sides, size, x, y, heading, thickness, color)

            # nested polygons
            nested_size = size * 0.75
            for _ in range(random.randint(2, 4)):
                nested_size *= 0.75
                self.draw_polygon(sides, nested_size, x+3, y+3, heading, max(1, thickness-1), color)

        turtle.update()


class ArtMenu:
    def __init__(self):
        self.art = PolygonArt()

    def art1(self): self.art.generate([3], 40)
    def art2(self): self.art.generate([4], 45)
    def art3(self): self.art.generate([5], 45)
    def art4(self): self.art.generate([4,5,6], 50)
    def art5(self): self.art.generate([3], 45)
    def art6(self): self.art.generate([4], 50)

    # 🔥 เติมตามรูปตัวอย่าง
    def art7(self):  
        # งานแน่นและใช้รูปหลายเหลี่ยมด้านเยอะ ๆ
        self.art.generate([6,7,8,9], 65)

    def art8(self):
        # คล้าย art7 แต่เพิ่มสามเหลี่ยมและสี่เหลี่ยมด้วย
        self.art.generate([3,4,5,6,7], 70)

    def art9(self):
        # งานที่แน่นที่สุด ตามภาพตัวอย่าง 9
        self.art.generate([3,4,5,6,7,8,9,10], 80)


def main():
    menu = ArtMenu()
    choice = int(input("Which art do you want to generate? Enter 1-9: "))
    funcs = {
        1: menu.art1, 2: menu.art2, 3: menu.art3,
        4: menu.art4, 5: menu.art5, 6: menu.art6,
        7: menu.art7, 8: menu.art8, 9: menu.art9
    }
    if choice in funcs:
        funcs[choice]()
        turtle.done()
    else:
        print("Invalid choice.")

main()
