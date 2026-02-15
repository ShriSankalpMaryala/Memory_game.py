import turtle
import random

# Game setup
pairs = ["🍎", "🍊", "🍓", "🍇", "🍉", "🍍", "🥝", "🍒"]  # C
pairs*=2 # Duplicate symbols for pairs
random.shuffle(pairs)
GRID_ROWS = 4
GRID_COLS = 4
CELL_SIZE = 100
BOARD = [[pairs.pop() for _ in range(GRID_COLS)] for _ in range(GRID_ROWS)]
screen = turtle.Screen()
screen.setup(width = 600, height = 600)
screen.tracer(0)
visible_board = [["?" for _ in range(GRID_COLS)] for _ in range(GRID_ROWS)]
drawer = turtle.Turtle()
drawer.penup()
drawer.hideturtle()
def draw_grid():
    drawer.clear()
    for row in range(GRID_ROWS):
        for col in range(GRID_COLS):
            x = col * CELL_SIZE - (GRID_COLS * CELL_SIZE) // 2
            y = (GRID_ROWS * CELL_SIZE) // 2 - row * CELL_SIZE
            drawer.goto(x + CELL_SIZE // 2, y - CELL_SIZE //2)
            drawer.write(visible_board[row][col], align = "center", font = ("Arial" , 24, "normal"))
            drawer.goto(x,y)
            drawer.pendown()
            for _ in range(4): #Draw a square
                drawer.forward(CELL_SIZE)
                drawer.right(90)
                drawer.penup()
        screen.update()


def get_cell_from_click(x,y):
    col = int((x+ (GRID_COLS * CELL_SIZE)// 2)//CELL_SIZE)
    row = int(((GRID_ROWS * CELL_SIZE) // 2 - y) // CELL_SIZE)
    if 0 <= row <GRID_ROWS and 0 <= col < GRID_COLS:
        return row,col
    return None,None






































get_cell_from_click(x,y)
draw_grid()
screen.mainloop()
