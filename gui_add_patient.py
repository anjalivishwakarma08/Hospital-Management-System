import tkinter as tk
from tkinter import messagebox
import mysql.connector

def add_patient_to_db(name, age, disease):
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="anjali##24@",
            database="hospital_db"
        )
        cursor = conn.cursor()
        query = "INSERT INTO patients (name, age, disease) VALUES (%s, %s, %s)"
        values = (name, age, disease)
        cursor.execute(query, values)
        conn.commit()
        conn.close()
        return True
    except Exception as e:
        messagebox.showerror("Database Error", str(e))
        return False

def add_patient():
    name = entry_name.get()
    age = entry_age.get()
    disease = entry_disease.get()

    if name and age and disease:
        success = add_patient_to_db(name, age, disease)
        if success:
            messagebox.showinfo("Success", "Patient added successfully!")
            entry_name.delete(0, tk.END)
            entry_age.delete(0, tk.END)
            entry_disease.delete(0, tk.END)
    else:
        messagebox.showwarning("Input Error", "All fields are required!")

def back():
    root.destroy()

root = tk.Tk()
root.title("Hospital Management System")

tk.Label(root, text="Patient Name:").grid(row=0, column=0, padx=10, pady=5, sticky="w")
entry_name = tk.Entry(root, width=30)
entry_name.grid(row=0, column=1, padx=10)

tk.Label(root, text="Age:").grid(row=1, column=0, padx=10, pady=5, sticky="w")
entry_age = tk.Entry(root, width=30)
entry_age.grid(row=1, column=1, padx=10)

tk.Label(root, text="Disease:").grid(row=2, column=0, padx=10, pady=5, sticky="w")
entry_disease = tk.Entry(root, width=30)
entry_disease.grid(row=2, column=1, padx=10)

tk.Button(root, text="Add", command=add_patient).grid(row=3, column=0, padx=10, pady=10)
tk.Button(root, text="Back", command=back).grid(row=3, column=1, padx=10, pady=10)

root.mainloop()
