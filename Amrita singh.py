import sqlite3
import tkinter as tk
from tkinter import messagebox
import matplotlib.pyplot as plt

conn = sqlite3.connect("students.db")
cursor = conn.cursor()


cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    roll_no INTEGER PRIMARY KEY,
    name TEXT,
    marks INTEGER
)
""")
conn.commit()

def add_student():
    roll = roll_entry.get()
    name = name_entry.get()
    marks = marks_entry.get()

    if roll == "" or name == "" or marks == "":
        messagebox.showerror("Error", "All fields are required!")
        return
    
    try:
        cursor.execute("INSERT INTO students VALUES (?, ?, ?)", (roll, name, marks))
        conn.commit()
        messagebox.showinfo("Success", "Student record added!")
        clear_fields()
    except sqlite3.IntegrityError:
        messagebox.showerror("Error", "Roll number already exists!")


def view_students():
    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()
    output_text.delete("1.0", tk.END)
    if rows:
        for row in rows:
            output_text.insert(tk.END, f"Roll No: {row[0]}, Name: {row[1]}, Marks: {row[2]}\n")
    else:
        output_text.insert(tk.END, "No records found.")


def update_student():
    roll = roll_entry.get()
    name = name_entry.get()
    marks = marks_entry.get()

    if roll == "":
        messagebox.showerror("Error", "Please enter Roll No to update!")
        return

    cursor.execute("SELECT * FROM students WHERE roll_no=?", (roll,))
    if cursor.fetchone() is None:
        messagebox.showerror("Error", "Roll number not found!")
        return

    cursor.execute("UPDATE students SET name=?, marks=? WHERE roll_no=?", (name, marks, roll))
    conn.commit()
    messagebox.showinfo("Success", "Student record updated successfully!")
    clear_fields()


def delete_student():
    roll = roll_entry.get()
    if roll == "":
        messagebox.showerror("Error", "Please enter Roll No to delete!")
        return

    cursor.execute("SELECT * FROM students WHERE roll_no=?", (roll,))
    if cursor.fetchone() is None:
        messagebox.showerror("Error", "Roll number not found!")
        return

    cursor.execute("DELETE FROM students WHERE roll_no=?", (roll,))
    conn.commit()
    messagebox.showinfo("Deleted", "Student record deleted successfully!")
    clear_fields()


def search_student():
    roll = roll_entry.get()
    if roll == "":
        messagebox.showerror("Error", "Please enter Roll No to search!")
        return

    cursor.execute("SELECT * FROM students WHERE roll_no=?", (roll,))
    row = cursor.fetchone()
    output_text.delete("1.0", tk.END)
    if row:
        output_text.insert(tk.END, f"Roll No: {row[0]}\nName: {row[1]}\nMarks: {row[2]}")
    else:
        messagebox.showinfo("Not Found", "No record found for this Roll No!")


def show_chart():
    cursor.execute("SELECT name, marks FROM students")
    data = cursor.fetchall()
    
    if not data:
        messagebox.showinfo("No Data", "No student records found!")
        return
    
    names = [d[0] for d in data]
    marks = [d[1] for d in data]

    plt.figure(figsize=(6, 4))
    plt.bar(names, marks, color='skyblue', edgecolor='black')
    plt.xlabel("Student Name")
    plt.ylabel("Marks")
    plt.title("Student Performance Chart")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()


def clear_fields():
    roll_entry.delete(0, tk.END)
    name_entry.delete(0, tk.END)
    marks_entry.delete(0, tk.END)
    output_text.delete("1.0", tk.END)


root = tk.Tk()
root.title("Student Management System")
root.geometry("700x600")
root.config(bg="#f0f8ff")

tk.Label(root, text="Student Management System", font=("Arial", 18, "bold"), bg="#4a90e2", fg="white", width=40, pady=10).pack()

frame = tk.Frame(root, bg="#f0f8ff")
frame.pack(pady=10)

tk.Label(frame, text="Roll No:", font=("Arial", 12), bg="#f0f8ff").grid(row=0, column=0, padx=10, pady=5, sticky="e")
roll_entry = tk.Entry(frame, font=("Arial", 12))
roll_entry.grid(row=0, column=1, pady=5)

tk.Label(frame, text="Name:", font=("Arial", 12), bg="#f0f8ff").grid(row=1, column=0, padx=10, pady=5, sticky="e")
name_entry = tk.Entry(frame, font=("Arial", 12))
name_entry.grid(row=1, column=1, pady=5)

tk.Label(frame, text="Marks:", font=("Arial", 12), bg="#f0f8ff").grid(row=2, column=0, padx=10, pady=5, sticky="e")
marks_entry = tk.Entry(frame, font=("Arial", 12))
marks_entry.grid(row=2, column=1, pady=5)

btn_frame = tk.Frame(root, bg="#f0f8ff")
btn_frame.pack(pady=10)

tk.Button(btn_frame, text="Add", command=add_student, bg="#4caf50", fg="white", width=12).grid(row=0, column=0, padx=5, pady=5)
tk.Button(btn_frame, text="View All", command=view_students, bg="#2196f3", fg="white", width=12).grid(row=0, column=1, padx=5, pady=5)
tk.Button(btn_frame, text="Search", command=search_student, bg="#9c27b0", fg="white", width=12).grid(row=0, column=2, padx=5, pady=5)
tk.Button(btn_frame, text="Update", command=update_student, bg="#ff9800", fg="white", width=12).grid(row=0, column=3, padx=5, pady=5)
tk.Button(btn_frame, text="Delete", command=delete_student, bg="#f44336", fg="white", width=12).grid(row=0, column=4, padx=5, pady=5)
tk.Button(btn_frame, text="Clear", command=clear_fields, bg="#607d8b", fg="white", width=12).grid(row=0, column=5, padx=5, pady=5)
tk.Button(btn_frame, text="Chart", command=show_chart, bg="#00bcd4", fg="white", width=12).grid(row=0, column=6, padx=5, pady=5)

output_text = tk.Text(root, height=12, width=80, font=("Courier", 10))
output_text.pack(pady=10)

root.mainloop()