import tkinter as tk
from tkinter import messagebox
from script import organize

def run():
    organize()
    messagebox.showinfo("完了", "写真整理が完了しました！")

root = tk.Tk()
root.title("写真整理ツール")

root.geometry("300x150")

btn = tk.Button(root, text="📂 一括整理スタート", command=run, height=2)
btn.pack(pady=30)

root.mainloop()