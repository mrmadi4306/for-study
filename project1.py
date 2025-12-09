import tkinter as tk
import random

SIZE = 4  # 4x4 тор

class FifteenPuzzle:
    def __init__(self, root):   # <-- исправлено здесь
        self.root = root
        self.root.title("Пятнашки ойыны")

        self.buttons = []
        self.empty = (SIZE-1, SIZE-1)

        self.numbers = list(range(1, SIZE*SIZE))
        self.numbers.append("")

        random.shuffle(self.numbers)

        while not self.is_solvable(self.numbers):
            random.shuffle(self.numbers)

        self.create_grid()

    def create_grid(self):
        index = 0
        for r in range(SIZE):
            row = []
            for c in range(SIZE):
                value = self.numbers[index]
                btn = tk.Button(self.root, text=value, font=("Arial", 20),
                                width=4, height=2,
                                command=lambda r=r, c=c: self.move(r, c))

                btn.grid(row=r, column=c, padx=5, pady=5)
                row.append(btn)

                if value == "":
                    self.empty = (r, c)

                index += 1

            self.buttons.append(row)

    def move(self, r, c):
        er, ec = self.empty

        if abs(r - er) + abs(c - ec) == 1:
            self.buttons[er][ec]["text"], self.buttons[r][c]["text"] = \
                self.buttons[r][c]["text"], self.buttons[er][ec]["text"]

            self.empty = (r, c)

            if self.check_win():
                self.win_message()

    def check_win(self):
        count = 1
        for r in range(SIZE):
            for c in range(SIZE):
                text = self.buttons[r][c]["text"]
                if r == SIZE - 1 and c == SIZE - 1:
                    return text == ""
                if str(count) != text:
                    return False
                count += 1
        return True

    def win_message(self):
        win = tk.Toplevel(self.root)
        win.title("Жеңіс!")
        tk.Label(win, text="Сіз пазлды шештіңіз!", font=("Arial", 20)).pack(padx=20, pady=20)
        tk.Button(win, text="OK", font=("Arial", 14), command=win.destroy).pack(pady=10)

    def is_solvable(self, nums):
        inv = 0
        array = [x for x in nums if x != ""]
        for i in range(len(array)):
            for j in range(i+1, len(array)):
                if array[i] > array[j]:
                    inv += 1

        empty_row = nums.index("") // SIZE

        if SIZE % 2 == 1:
            return inv % 2 == 0
        else:
            return (inv + empty_row) % 2 == 0


root = tk.Tk()
game = FifteenPuzzle(root)
root.mainloop()
