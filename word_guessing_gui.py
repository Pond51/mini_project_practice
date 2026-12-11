import random
import tkinter as tk

words = ['test', 'game', 'hope']

word = random.choice(words)

turns = 12
guesses =''
failes = 0


def Guess_Word(event:"tk.Event" | Noun = None):
    global turns, guesses

    if turns <= 0 or "_"not in word_label.cget("text"):
         return
    
    guess = e1.get().lower().strip()
    e1.delete(0, tk.END)

    if len(guess) != 1:
         status_label.config(
              text = "Please input a single character, Try again", fg = "orange"
         )
         return

    if not guess.isalpha():
         status_label.config(
              text = 'Please input alphabet', fg = "orange"
                )
         return

    if guess in guesses:
         status_label.config(
              text = "Your character is a already, Try again", fg = "orange"
         )
         return


    guesses += guess

    if guess not in word:
        turns -= 1
        status_label.config(
             text = f"Wrong,Yor turn is {turns} / 12 please try again", fg = "red"
        )
    else:
         status_label.config(
              text = "Correct", fg = "green"
         )

    display_word = ""
    failed = 0
    for char in word:
        if char in guesses:
              display_word += char + " "
        else:
             display_word += "_ "
             failed += 1

    word_label.config(
         text = display_word.strip()
    )

    if failed == 0:
         status_label.config(
              text = f"You win the word is {word}", fg = "green"
         )
         e1.config(state = "disabled")
    elif turns == 0:
         status_label.config(
              text = f"You Won \n The game is over, The corract word is {word.upper()}", fg = "red"
         )
         e1.config(state = "disabled")

root = tk.Tk()
root.title("Guess Word")
root.geometry("400x300")

initial_display = " ".join(["_" for _ in word])
word_label = tk.Label(root, text = initial_display, font = ("Arial", 28, "bold"))
word_label.pack(pady = 20)



label = tk.Label(
     root, text = "Please input your character", font = ("Arial", 16)
     )
label.pack(pady = 5)

e1 = tk.Entry(
     root, font = ("Arial", 16), justify = "center", width = 5
)
e1.pack(pady= 10)
e1.focus()
e1.bind("<Return>", Guess_Word)

status_label = tk.Label(
     root, text = f"Your turn is {turns} / 12", font = ("Arial", 13)
)
status_label.pack(pady = 20)

                
root.mainloop()