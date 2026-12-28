import tkinter as tk
from gamelogic import Board

def ask_config():
    result = []

    def on_play():
        try:
            w = int(entry_w.get())
            h = int(entry_h.get())
            wc = int(entry_wc.get())
        except ValueError:
            status.config(text="Only integers!")
            return

        try:
            Board(w, h, wc)
        except ValueError as e:
            status.config(text=str(e))
            return

        result.append((w, h, wc))
        root.destroy()

    root = tk.Tk()
    root.title("Connect Four")

    tk.Label(root, text="Latime:").grid(row=0, column=0, padx=5, pady=5, sticky="e")
    entry_w = tk.Entry(root)
    entry_w.grid(row=0, column=1, padx=5, pady=5)
    entry_w.insert(0, "7")

    tk.Label(root, text="Inaltime:").grid(row=1, column=0, padx=5, pady=5, sticky="e")
    entry_h = tk.Entry(root)
    entry_h.grid(row=1, column=1, padx=5, pady=5)
    entry_h.insert(0, "6")

    tk.Label(root, text="Conditie de castig:").grid(row=2, column=0, padx=5, pady=5, sticky="e")
    entry_wc = tk.Entry(root)
    entry_wc.grid(row=2, column=1, padx=5, pady=5)
    entry_wc.insert(0, "4")

    status = tk.Label(root, text="", fg="red", wraplength=250)
    status.grid(row=3, column=0, columnspan=2, pady=5)

    tk.Button(root, text="Play", command=on_play).grid(row=4, column=0, columnspan=2, pady=10)

    root.bind("<Return>", lambda event: on_play())

    root.mainloop()
    return result[0] if result else None

if __name__ == "__main__":
    config = ask_config()
    print("Configuratia aleasa:", config)