import tkinter as tk

root = tk.Tk()
root.title("Hamo Free V")
root.geometry("360x600")
root.configure(bg="#111111")

title = tk.Label(
    root,
    text="HAMO FREE «V»",
    font=("Arial", 23, "bold"),
    fg="#ff3030",
    bg="#111111"
)
title.pack(pady=25)

subtitle = tk.Label(
    root,
    text="REWARDS • SECURITY • BALANCE",
    fg="white",
    bg="#111111"
)
subtitle.pack(pady=10)

features = [
    "Vodafone Offers",
    "Internet Packages",
    "Security Alerts",
    "Remaining Balance"
]

for feature in features:
    tk.Button(
        root,
        text=feature,
        font=("Arial", 13, "bold"),
        bg="#c90020",
        fg="white",
        width=25,
        pady=12
    ).pack(pady=9)

footer = tk.Label(
    root,
    text="BY MOHAMED ELSAIYED",
    fg="#888888",
    bg="#111111"
)
footer.pack(side="bottom", pady=20)

root.mainloop()
