import tkinter as tk
from tkinter import ttk, messagebox
import csv
from datetime import datetime

root = tk.Tk()
root.title("Inventory Reorder Alert System")
root.geometry("1200x750")
root.configure(bg="#f4f6f8")
root.resizable(False, False)

title = tk.Label(
    root,
    text="📦 Inventory Reorder Alert System",
    font=("Arial", 24, "bold"),
    bg="#f4f6f8",
    fg="#2c3e50"
)
title.pack(pady=10)

time_label = tk.Label(
    root,
    text="Report Generated : " +
    datetime.now().strftime("%d-%m-%Y %I:%M:%S %p"),
    font=("Arial",11),
    bg="#f4f6f8"
)
time_label.pack()

dashboard = tk.Frame(root,bg="#f4f6f8")
dashboard.pack(pady=15)

card_title=("Arial",12,"bold")
card_value=("Arial",22,"bold")

def create_card(parent,title,color,column):

    frame=tk.Frame(
        parent,
        bg=color,
        padx=25,
        pady=15,
        relief="raised",
        bd=2
    )

    frame.grid(row=0,column=column,padx=10)

    tk.Label(
        frame,
        text=title,
        bg=color,
        fg="white",
        font=card_title
    ).pack()

    value=tk.Label(
        frame,
        text="0",
        bg=color,
        fg="white",
        font=card_value
    )

    value.pack()

    return value

total_label=create_card(
    dashboard,
    "Total Items",
    "#3498db",
    0
)

healthy_label=create_card(
    dashboard,
    "Healthy",
    "#27ae60",
    1
)

low_label=create_card(
    dashboard,
    "Low",
    "#f39c12",
    2
)

critical_label=create_card(
    dashboard,
    "Critical",
    "#e74c3c",
    3
)

restock_label=create_card(
    dashboard,
    "Need Restock",
    "#8e44ad",
    4
)

table_frame=tk.Frame(root)
table_frame.pack(pady=15)

columns=(
    "Item",
    "Quantity",
    "Threshold",
    "Status",
    "Reorder Qty"
)

tree=ttk.Treeview(
    table_frame,
    columns=columns,
    show="headings",
    height=16
)

for col in columns:

    tree.heading(col,text=col)

tree.column("Item",width=250,anchor="center")
tree.column("Quantity",width=120,anchor="center")
tree.column("Threshold",width=120,anchor="center")
tree.column("Status",width=140,anchor="center")
tree.column("Reorder Qty",width=170,anchor="center")

tree.tag_configure(
    "healthy",
    background="#d4edda"
)

tree.tag_configure(
    "low",
    background="#fff3cd"
)

tree.tag_configure(
    "critical",
    background="#f8d7da"
)

scrollbar=ttk.Scrollbar(
    table_frame,
    orient="vertical",
    command=tree.yview
)

tree.configure(
    yscrollcommand=scrollbar.set
)

tree.pack(side="left")

scrollbar.pack(
    side="right",
    fill="y"
)
def add_product():

    window = tk.Toplevel(root)
    window.title("Add Product")
    window.geometry("350x250")
    window.resizable(False, False)

    tk.Label(window, text="Item Name").pack(pady=5)
    item_entry = tk.Entry(window, width=30)
    item_entry.pack()

    tk.Label(window, text="Current Quantity").pack(pady=5)
    qty_entry = tk.Entry(window, width=30)
    qty_entry.pack()

    tk.Label(window, text="Reorder Threshold").pack(pady=5)
    threshold_entry = tk.Entry(window, width=30)
    threshold_entry.pack()

    def save_product():

        item = item_entry.get().strip()

        try:
            quantity = int(qty_entry.get())
            threshold = int(threshold_entry.get())

        except ValueError:
            messagebox.showerror(
                "Error",
                "Quantity and Threshold must be numbers."
            )
            return

        if item == "":
            messagebox.showerror(
                "Error",
                "Item name cannot be empty."
            )
            return

        with open(
            "inventory.csv",
            "a",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.writer(file)

            writer.writerow([
                item,
                quantity,
                threshold
            ])

        messagebox.showinfo(
            "Success",
            "Product added successfully."
        )

        window.destroy()

        load_csv()

    tk.Button(
        window,
        text="Save Product",
        command=save_product,
        bg="#27ae60",
        fg="white",
        width=18
    ).pack(pady=20)

def load_csv():

    for row in tree.get_children():
        tree.delete(row)

    total = 0
    healthy = 0
    low = 0
    critical = 0

    try:

        with open("inventory.csv", "r", newline="", encoding="utf-8") as file:

            reader = csv.DictReader(file)

            for row in reader:

                try:

                    item = row["item_name"].strip()
                    quantity = int(row["current_quantity"])
                    threshold = int(row["reorder_threshold"])

                    total += 1

                    if quantity < threshold:

                        reorder = (threshold * 2) - quantity

                        if quantity <= threshold * 0.25:
                            status = "Critical"
                            tag = "critical"
                            critical += 1
                        else:
                            status = "Low"
                            tag = "low"
                            low += 1

                    else:

                        status = "Healthy"
                        tag = "healthy"
                        reorder = "-"

                        healthy += 1

                    tree.insert(
                        "",
                        "end",
                        values=(
                            item,
                            quantity,
                            threshold,
                            status,
                            reorder
                        ),
                        tags=(tag,)
                    )

                except (ValueError, KeyError):
                    continue

        total_label.config(text=str(total))
        healthy_label.config(text=str(healthy))
        low_label.config(text=str(low))
        critical_label.config(text=str(critical))
        restock_label.config(text=str(low + critical))

        status_bar.config(
            text="Status : Inventory loaded successfully."
        )

    except FileNotFoundError:

        messagebox.showerror(
            "Error",
            "inventory.csv not found."
        )


def export_report():

    try:

        with open(
            "restock_report.csv",
            "w",
            newline="",
            encoding="utf-8"
        ) as report:

            writer = csv.writer(report)

            writer.writerow([
                "Item",
                "Current Quantity",
                "Threshold",
                "Status",
                "Suggested Reorder"
            ])

            for row in tree.get_children():

                writer.writerow(
                    tree.item(row)["values"]
                )

        messagebox.showinfo(
            "Success",
            "restock_report.csv exported successfully."
        )

        status_bar.config(
            text="Status : Report exported successfully."
        )

    except Exception as error:

        messagebox.showerror(
            "Error",
            str(error)
        )


def view_email():

    try:

        with open(
            "restock_email.txt",
            "r",
            encoding="utf-8"
        ) as file:

            email = file.read()

        window = tk.Toplevel(root)

        window.title("Restock Email")

        window.geometry("700x500")

        text = tk.Text(
            window,
            font=("Consolas",11),
            wrap="word"
        )

        text.pack(
            fill="both",
            expand=True
        )

        text.insert(
            "1.0",
            email
        )

        text.config(
            state="disabled"
        )

    except FileNotFoundError:

        messagebox.showwarning(
            "Missing File",
            "restock_email.txt not found.\nRun inventory_reorder.py first."
        )
button_frame = tk.Frame(root, bg="#f4f6f8")
button_frame.pack(pady=20)

button_font = ("Arial", 11, "bold")

load_button = tk.Button(
    button_frame,
    text="Load CSV",
    command=load_csv,
    width=15,
    bg="#3498db",
    fg="white",
    font=button_font,
    cursor="hand2"
)

refresh_button = tk.Button(
    button_frame,
    text="Refresh Data",
    command=load_csv,
    width=15,
    bg="#27ae60",
    fg="white",
    font=button_font,
    cursor="hand2"
)
add_button = tk.Button(
    button_frame,
    text="Add Product",
    command=add_product,
    width=15,
    bg="#16a085",
    fg="white",
    font=button_font,
    cursor="hand2"
)


export_button = tk.Button(
    button_frame,
    text="Export Report",
    command=export_report,
    width=15,
    bg="#f39c12",
    fg="white",
    font=button_font,
    cursor="hand2"
)

email_button = tk.Button(
    button_frame,
    text="View Email",
    command=view_email,
    width=15,
    bg="#8e44ad",
    fg="white",
    font=button_font,
    cursor="hand2"
)

exit_button = tk.Button(
    button_frame,
    text="Exit",
    command=root.destroy,
    width=15,
    bg="#e74c3c",
    fg="white",
    font=button_font,
    cursor="hand2"
)

load_button.grid(row=0, column=0, padx=8)
refresh_button.grid(row=0, column=1, padx=8)
add_button.grid(row=0, column=2, padx=8)
export_button.grid(row=0, column=3, padx=8)
email_button.grid(row=0, column=4, padx=8)
exit_button.grid(row=0, column=5, padx=8)

status_bar = tk.Label(
    root,
    text="Status : Ready",
    bd=1,
    relief=tk.SUNKEN,
    anchor="w",
    bg="#ecf0f1",
    font=("Arial", 10)
)

status_bar.pack(
    side=tk.BOTTOM,
    fill=tk.X
)

footer = tk.Label(
    root,
    text="Inventory Reorder Alert System | Version 1.0 | Developed by Bharath M",
    bg="#2c3e50",
    fg="white",
    font=("Arial", 9)
)

footer.pack(
    side=tk.BOTTOM,
    fill=tk.X
)

load_csv()

root.mainloop()       