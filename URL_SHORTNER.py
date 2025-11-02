#creating gui url shortner for github projects using python 
import pyshorteners
import tkinter as tk
from tkinter import messagebox

short_url_var = ""

def shorten_url():
    global short_url_var
    url = url_entry.get().strip()
    if url == "":
        messagebox.showwarning("Input error", "Please enter URL")
    else:
        try:
            shortener = pyshorteners.Shortener()
            short_url = shortener.tinyurl.short(url)
            short_url_var = short_url
            result_label.config(text=f"Shortened URL: {short_url}")
            copy_button.config(state=tk.NORMAL)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to shorten URL: {e}")
            copy_button.config(state=tk.DISABLED)

def copy_url():
    if short_url_var:
        root.clipboard_clear()
        root.clipboard_append(short_url_var)
        messagebox.showinfo("Copied", "Shortened URL copied to clipboard")
    else:
        messagebox.showwarning("No URL", "Nothing to copy")

# Creating main window
root = tk.Tk()
root.title("URL Shortener")
root.geometry("400x200")

# Creating widgets
url_label = tk.Label(root, text="Enter URL:")
url_label.pack(pady=(10, 0))

url_entry = tk.Entry(root, width=50)
url_entry.pack(pady=5)

shorten_button = tk.Button(root, text="Shorten URL", command=shorten_url)
shorten_button.pack(pady=5)

result_label = tk.Label(root, text="")
result_label.pack(pady=5)

copy_button = tk.Button(root, text="Copy", command=copy_url, state=tk.DISABLED)
copy_button.pack(pady=5)

root.mainloop()
