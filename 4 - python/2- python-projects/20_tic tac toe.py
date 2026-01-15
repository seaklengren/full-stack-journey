import tkinter # tk-interface (graphical user interface libary)

# game setup
playerX = "X"
playerO = "O"
current_player = playerX
board = [[0,0,0],
         [0,0,0],
         [0,0,0]]

color_blue = "#4584b6"
color_yellow = "#ffde57"
color_gray = "#343434"
color_light_gray = "#646464"

#window setup
window = tkinter.Tk() # create the game window (Tk is casensitive)
window.title("Tic Tack Toe")
window.resizable(False, False)

frame = tkinter.Frame(window)
label = tkinter.Label(frame, 
                      text=current_player+" 's turn", 
                      font=("Consolas",20), 
                      background=color_gray,
                      foreground="white")
label.pack()
frame.pack()
window.mainloop()