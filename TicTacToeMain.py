import tkinter as tk

player = 1
global winner
window = tk.Tk()
window.title("TicTacToe")
title = tk.Label(window, text="TicTacToe by Trip Moser")
title.pack()
info = tk.Label(window, text = "Player 1 is X's and Player 2 is O's")
info.pack()

grid_frame = tk.Frame(window)
grid_frame.pack()
buttons = []

#function that puts the user's symbol into the button and disables the button
def button_clicked(row, col):
    print(f"Button at row {row}, column {col} clicked!")
    buttons[row][col].config(text=determine_turn())
    buttons[row][col].config(state = tk.DISABLED)# Example action

    determine_winner(row, col)

# nested for loops to create a 3 x 3 array of buttons
for r in range(3):
    row_buttons = []
    for c in range(3):
        btn = tk.Button(grid_frame, text="", width=10, height=4,
                        command=lambda row=r, col=c: button_clicked(row, col),
                        bg = "white",
                        disabledforeground = "white",
                        fg = "black")
        btn.grid(row=r, column=c, padx=5, pady=5)
        row_buttons.append(btn)
    buttons.append(row_buttons)

#function that determines who's turn it is.
def determine_turn():
    global player

    # if statements to switch the turns based on the input between player 1 and player 2
    if player == 1:
        player = 0
        return "X"
    elif player == 0:
        player = 1
        return "O"

#function that checks who the winner is
def determine_winner(row, col):
    global winner
    info =[]

    #this nested for loop creates an array storing the information clicked in a button (X's and O's)
    for m in range(3):
        infoRows = []
        for n in range(3):
            texts = buttons[m][n].cget("text")
            infoRows.append(texts)
        info.append(infoRows)

    # this if statement checks the columns
    if info[row][col] == info[(row+1)%3][col] == info[(row+2)%3][col]:
        winner = info[row][col]
        print(winner)
        create_popup()
        return True

    # this if statement checks the rows
    if info[row][col] == info[row][(col+1)%3] == info[row][(col+2)%3]:
        winner = info[row][col]
        print(winner)
        create_popup()
        return True

    # these nested if statements check the diagonal beginning in the top left
    if (row == 0 and col == 0) or (row == 1 and col == 1) or (row == 2 and col == 2):
        if info[row][col] == info[(row+1)%3][(col+1)%3] == info[(row+2)%3][(col+2)%3]:
            winner = info[row][col]
            print(winner)
            create_popup()
            return True

    #these nested if statements check the diagonal beginning in the top right
    if (row == 0 and col == 2) or (row == 1 and col == 1) or (row == 2 and col == 0):
        if info[row][col] == info[(row+1)%3][(col-1)%3] == info[(row+2)%3][(col-2)%3]:
            winner = info[row][col]
            print(winner)
            create_popup()
            return True
    board_filled = all(btn.cget("text") != "" for row in buttons for btn in row)
    if board_filled:
        winner = "No one"
        create_popup()
        return True
    return None

#function that disables all buttons
def disable_allButtons():
    for row in buttons:
        for btn in row:
            btn.config(state=tk.DISABLED)

#function that tells the user the results of the game
def create_popup():
    global winner
    popup_window = tk.Toplevel(window)
    popup_window.title("Game Over")
    popup_window.geometry("300x150")
    label = tk.Label(popup_window, text = winner+" wins!"+"\n"+"Have a nice day!", fg="red")
    label.pack(pady = 10)
    disable_allButtons()

    return determine_turn()


window.mainloop()


