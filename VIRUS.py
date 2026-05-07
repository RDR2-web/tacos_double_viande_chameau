from tkinter import messagebox
import tkinter as tk
import time
import random

root = tk.Tk()
root.withdraw()  # cache la fenêtre principale

messages = [
    "Connexion aux satellites NASA...",
    "Téléchargement des croissants...",
    "Injection de fromage dans le système...",
    "Suppression des devoirs...",
    "Activation du mode giga génie..."
]

while True:
    for i in range(10):
        print(random.choice(messages))
        time.sleep(0.8)

        messagebox.showinfo(
            "Alerte",
            "Erreur critique : tu t'es fait avoir encore."
        )

    print("\nERREUR FATALE : trop drôle.\n")