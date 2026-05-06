import tkinter as tk
from tkinter import messagebox
import ast
import os
import csv

# File paths
files = ["1serial.txt", "2RFID.txt", "3name.txt", "4email.txt"]

# Ensure files exist
for file in files:
    if not os.path.exists(file):
        with open(file, "w") as f:
            f.write("[]")

# Function to load data from files
def load_data():
    data = []
    for file in files:
        with open(file, "r") as f:
            content = f.read().strip()
            data.append(ast.literal_eval(content) if content else [])
    return data

# Function to save data back to files
def save_data(data):
    for i in range(len(files)):
        with open(files[i], "w") as f:
            f.write(str(data[i]))

# Function to update the listbox
def refresh_listbox():
    listbox.delete(0, tk.END)
    serials, rfids, names, emails = load_data()
    for i in range(len(serials)):
        listbox.insert(tk.END, f"{serials[i]} | {rfids[i]} | {names[i+1]} | {emails[i]}")

# Function to create a new entry
def create_entry():
    serial = serial_entry.get()
    rfid = rfid_entry.get()
    name = name_entry.get()
    email = email_entry.get()

    if not serial or not rfid or not name or not email:
        messagebox.showerror("Error", "All fields are required!")
        return

    serials, rfids, names, emails = load_data()

    if serial in serials:
        messagebox.showerror("Error", "Serial number already exists!")
        return

    serials.append(serial)
    rfids.append(rfid)
    names.append(name)
    emails.append(email)

    save_data([serials, rfids, names, emails])
    refresh_listbox()
    clear_fields()
    messagebox.showinfo("Success", "Record added successfully!")

# Function to update an existing entry
def update_entry():
    serial = serial_entry.get()
    rfid = rfid_entry.get()
    name = name_entry.get()
    email = email_entry.get()

    if not serial:
        messagebox.showerror("Error", "Serial number is required for updating!")
        return

    serials, rfids, names, emails = load_data()

    if serial in serials:
        index = serials.index(serial)
        rfids[index] = rfid if rfid else rfids[index]
        names[index+1] = name if name else names[index+1]
        emails[index] = email if email else emails[index]
        save_data([serials, rfids, names, emails])
        refresh_listbox()
        clear_fields()
        messagebox.showinfo("Success", "Record updated successfully!")
    else:
        messagebox.showerror("Error", "Serial number not found!")

# Function to delete an entry
def delete_entry():
    serial = serial_entry.get()

    if not serial:
        messagebox.showerror("Error", "Serial number is required for deletion!")
        return

    serials, rfids, names, emails = load_data()

    if serial in serials:
        index = serials.index(serial)
        del serials[index]
        del rfids[index]
        del names[index+1]
        del emails[index]
        save_data([serials, rfids, names, emails])
        refresh_listbox()
        clear_fields()
        messagebox.showinfo("Success", "Record deleted successfully!")
    else:
        messagebox.showerror("Error", "Serial number not found!")

# Function to clear input fields
def clear_fields():
    serial_entry.delete(0, tk.END)
    rfid_entry.delete(0, tk.END)
    name_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)

# Create GUI window
root = tk.Tk()
root.title("RFID Attendance Manager")
root.geometry("500x500")

# Labels and Entry Fields
tk.Label(root, text="Serial No:", font=("Arial", 12)).pack()
serial_entry = tk.Entry(root, width=30)
serial_entry.pack()

tk.Label(root, text="RFID:", font=("Arial", 12)).pack()
rfid_entry = tk.Entry(root, width=30)
rfid_entry.pack()

tk.Label(root, text="Name:", font=("Arial", 12)).pack()
name_entry = tk.Entry(root, width=30)
name_entry.pack()

tk.Label(root, text="Email:", font=("Arial", 12)).pack()
email_entry = tk.Entry(root, width=30)
email_entry.pack()

# Buttons
tk.Button(root, text="Create", command=create_entry, bg="green", fg="white").pack(pady=5)
tk.Button(root, text="Update", command=update_entry, bg="blue", fg="white").pack(pady=5)
tk.Button(root, text="Delete", command=delete_entry, bg="red", fg="white").pack(pady=5)

# Listbox to display stored data
listbox = tk.Listbox(root, width=60, height=10)
listbox.pack(pady=10)

# Load data into listbox on startup
refresh_listbox()

# Run the GUI
root.mainloop()

with open("monthfinder.txt","r") as file:
    a=file.read().strip()
    a=str(a)

def updatinglist(mode, a):
    file_path = "attendance_"+ mode + a + ".csv"

    # Read and update the first row
    with open(file_path, mode="r", newline="") as file:
        reader = csv.reader(file)
        rows = list(reader)
    serials, rfids, names, emails = load_data()
    # Modify the first row
    if rows:
        rows[0] = names  # Change values as needed

    # Write back the updated content
    with open(file_path, mode="w", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(rows)

    print("First row also updated successfully!")

updatinglist("day",a)
updatinglist("night",a)
