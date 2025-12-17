import tkinter as tk
from tkinter import messagebox
import matplotlib.pyplot as plt
import csv
import os
import winsound  # ✅ Sound support 

expenses = {}
FILE_NAME = "expenses.csv"

# ------------------- LOAD & SAVE -------------------
def load_expenses():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, mode="r") as file:
            reader = csv.reader(file)
            for row in reader:
                if row:
                    expenses[row[0]] = float(row[1])
        update_list()

def save_expenses():
    with open(FILE_NAME, mode="w", newline="") as file:
        writer = csv.writer(file)
        for category, amount in expenses.items():
            writer.writerow([category, amount])

# ------------------- ADD EXPENSE -------------------
def add_expense():
    category = category_entry.get()
    amount = amount_entry.get()

    if category == "" or amount == "":
        messagebox.showerror("Error", "Please fill all fields")
        return

    try:
        amount = float(amount)
    except ValueError:
        messagebox.showerror("Error", "Amount should be a number")
        return

    expenses[category] = expenses.get(category, 0) + amount

    category_entry.delete(0, tk.END)
    amount_entry.delete(0, tk.END)

    save_expenses()
    update_list()

    # Play sound
    winsound.MessageBeep(winsound.MB_OK)

# ------------------- DELETE SELECTED -------------------
def delete_selected():
    selected = list_box.curselection()
    if not selected:
        messagebox.showerror("Error", "Select an item to delete")
        return

    item = list_box.get(selected[0])
    category = item.split(":")[0]

    if category in expenses:
        del expenses[category]

    save_expenses()
    update_list()

    winsound.MessageBeep(winsound.MB_ICONHAND)

# ------------------- UPDATE LIST -------------------
def update_list():
    list_box.delete(0, tk.END)
    total = sum(expenses.values())

    for category, amount in expenses.items():
        list_box.insert(tk.END, f"{category}: ₹{amount}")

    total_label.config(text=f"Total Expense: ₹{total}")

# ------------------- SEARCH -------------------
def search_expenses(query):
    list_box.delete(0, tk.END)
    total = 0
    query = query.lower()

    for category, amount in expenses.items():
        if query in category.lower():
            list_box.insert(tk.END, f"{category}: ₹{amount}")
            total += amount

    total_label.config(text=f"Total Expense: ₹{total}")

# ------------------- GRAPHS -------------------
def show_bar_graph():
    if not expenses:
        messagebox.showinfo("No Data", "No expenses to show")
        return

    categories = list(expenses.keys())
    amounts = list(expenses.values())

    plt.figure()
    plt.bar(categories, amounts)
    plt.xlabel("Categories")
    plt.ylabel("Amount (₹)")
    plt.title("Expense Tracker Summary (Bar Chart)")
    plt.show()

def show_pie_chart():
    if not expenses:
        messagebox.showinfo("No Data", "No expenses to show")
        return

    categories = list(expenses.keys())
    amounts = list(expenses.values())

    plt.figure()
    plt.pie(amounts, labels=categories, autopct='%1.1f%%')
    plt.title("Expense Distribution (Pie Chart)")
    plt.show()

# ------------------- RESET -------------------
def reset_expenses():
    if messagebox.askyesno("Confirm Reset", "Delete all expenses?"):
        expenses.clear()
        save_expenses()
        update_list()

# ------------------- EDIT SELECTED (NEW) -------------------
def select_item():
    selected = list_box.curselection()
    if not selected:
        return

    item = list_box.get(selected[0])
    category = item.split(":")[0]
    amount = item.split("₹")[1]

    category_entry.delete(0, tk.END)
    category_entry.insert(0, category)

    amount_entry.delete(0, tk.END)
    amount_entry.insert(0, amount)

def update_expense():
    selected = list_box.curselection()
    if not selected:
        messagebox.showerror("Error", "Select an item to update")
        return

    old_item = list_box.get(selected[0])
    old_category = old_item.split(":")[0]

    new_category = category_entry.get()
    new_amount = amount_entry.get()

    if new_category == "" or new_amount == "":
        messagebox.showerror("Error", "Please fill all fields")
        return

    try:
        new_amount = float(new_amount)
    except ValueError:
        messagebox.showerror("Error", "Amount should be a number")
        return

    # remove old
    if old_category in expenses:
        del expenses[old_category]

    # add updated
    expenses[new_category] = new_amount

    save_expenses()
    update_list()

    messagebox.showinfo("Success", "Expense updated successfully")

    winsound.MessageBeep(winsound.MB_OK)

# ------------------- DARK / LIGHT MODE -------------------
current_theme = "light"

light_theme = {
    "bg": "white",
    "fg": "black",
    "entry_bg": "white",
    "entry_fg": "black",
    "button_bg": "#e0e0e0",
    "button_fg": "black"
}

dark_theme = {
    "bg": "#1e1e1e",
    "fg": "white",
    "entry_bg": "#2b2b2b",
    "entry_fg": "white",
    "button_bg": "#3a3a3a",
    "button_fg": "white"
}

def apply_theme(root, widgets):
    theme = light_theme if current_theme == "light" else dark_theme
    root.config(bg=theme["bg"])
    for w in widgets:
        if isinstance(w, tk.Label) or isinstance(w, tk.Button):
            w.config(bg=theme["button_bg"], fg=theme["button_fg"])
        if isinstance(w, tk.Entry):
            w.config(bg=theme["entry_bg"], fg=theme["entry_fg"])
        if isinstance(w, tk.Frame):
            w.config(bg=theme["bg"])

def toggle_theme():
    global current_theme
    current_theme = "dark" if current_theme == "light" else "light"
    apply_theme(root, all_widgets)

# ------------------- UI SETUP -------------------
root = tk.Tk()
root.title("Expense Tracker")
root.geometry("380x650")

# Category & Amount
label_cat = tk.Label(root, text="Category:")
label_cat.pack()
category_entry = tk.Entry(root)
category_entry.pack()

label_amt = tk.Label(root, text="Amount (₹):")
label_amt.pack()
amount_entry = tk.Entry(root)
amount_entry.pack()

add_btn = tk.Button(root, text="Add Expense", command=add_expense)
add_btn.pack(pady=5)

# NEW: UPDATE EXPENSE BUTTON
update_btn = tk.Button(root, text="Update Expense", command=update_expense)
update_btn.pack(pady=5)

# Delete Selected
delete_btn = tk.Button(root, text="Delete Selected", command=delete_selected)
delete_btn.pack(pady=5)

# Search
search_label = tk.Label(root, text="Search Category:")
search_label.pack()
search_entry = tk.Entry(root)
search_entry.pack()
search_btn = tk.Button(root, text="Search", command=lambda: search_expenses(search_entry.get()))
search_btn.pack(pady=5)
reset_search_btn = tk.Button(root, text="Reset Search", command=update_list)
reset_search_btn.pack(pady=5)

# Listbox
list_box = tk.Listbox(root, width=45, height=10)
list_box.pack()

# Bind selection (NEW)
list_box.bind("<<ListboxSelect>>", lambda e: select_item())

# Total Label
total_label = tk.Label(root, text="Total Expense: ₹0", font=("Arial", 10, "bold"))
total_label.pack(pady=5)

# Graph Buttons
bar_btn = tk.Button(root, text="Show Bar Graph", command=show_bar_graph)
bar_btn.pack(pady=5)
pie_btn = tk.Button(root, text="Show Pie Chart", command=show_pie_chart)
pie_btn.pack(pady=5)

# Reset Button
reset_btn = tk.Button(root, text="Reset Expenses", command=reset_expenses)
reset_btn.pack(pady=5)

# Theme Button
theme_btn = tk.Button(root, text="Toggle Dark/Light", command=toggle_theme)
theme_btn.pack(pady=10)

# All widgets list (for theme application)
all_widgets = [
    label_cat, category_entry,
    label_amt, amount_entry,
    add_btn, update_btn, delete_btn,
    search_label, search_entry, search_btn, reset_search_btn,
    list_box, total_label,
    bar_btn, pie_btn,
    reset_btn, theme_btn
]

# Load data + start app
load_expenses()
root.mainloop()