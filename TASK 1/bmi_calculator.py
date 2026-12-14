
import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
from pathlib import Path
from datetime import datetime

import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


# ---------------- DATABASE SETUP ----------------

from pathlib import Path

DB_PATH = Path(__file__).with_name("bmi_database.db")


def initialize_database():
    try:
        with sqlite3.connect(DB_PATH) as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS bmi_records (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL COLLATE NOCASE,
                    weight REAL NOT NULL,
                    height REAL NOT NULL,
                    bmi REAL NOT NULL,
                    category TEXT NOT NULL,
                    recorded_at TEXT NOT NULL
                )
            """)
    except sqlite3.Error as error:
        messagebox.showerror(
            "Database Error",
            f"Could not initialize database:\n{error}"
        )
        raise


# ---------------- BMI LOGIC ----------------

def calculate_bmi(weight, height):
    return weight / (height ** 2)


def classify_bmi(bmi):
    if bmi < 18.5:
        return "Underweight", "#3498DB"
    elif bmi < 25:
        return "Normal Weight", "#27AE60"
    elif bmi < 30:
        return "Overweight", "#E67E22"
    else:
        return "Obese", "#E74C3C"


# ---------------- SAVE RECORD ----------------

def save_record():
    name = name_entry.get().strip()
    weight_text = weight_entry.get().strip()
    height_text = height_entry.get().strip()

    if not name or not weight_text or not height_text:
        messagebox.showwarning(
            "Missing Information",
            "Please enter your name, weight and height."
        )
        return

    try:
        weight = float(weight_text)
        height = float(height_text)

        if weight <= 0 or height <= 0:
            messagebox.showwarning(
                "Invalid Input",
                "Weight and height must be greater than zero."
            )
            return

        if weight > 500 or height > 3:
            messagebox.showwarning(
                "Invalid Input",
                "Please check your weight and height values."
            )
            return

        bmi = calculate_bmi(weight, height)
        category, color = classify_bmi(bmi)

        recorded_at = datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )

        with sqlite3.connect(DB_PATH) as conn:
            conn.execute("""
                INSERT INTO bmi_records
                (name, weight, height, bmi, category, recorded_at)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (
                name, weight, height, bmi,
                category, recorded_at
            ))

        result_label.config(
            text=f"BMI: {bmi:.2f}\nCategory: {category}",
            fg=color
        )

        messagebox.showinfo(
            "Success",
            "BMI record saved successfully!"
        )

    except ValueError:
        messagebox.showerror(
            "Invalid Input",
            "Please enter valid numeric values."
        )

    except sqlite3.Error as error:
        messagebox.showerror(
            "Database Error",
            f"Unable to save record:\n{error}"
        )


# ---------------- BMI HISTORY GRAPH ----------------

def show_history():
    name = name_entry.get().strip()

    if not name:
        messagebox.showwarning(
            "Missing Name",
            "Enter a user name to view BMI history."
        )
        return

    try:
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.execute("""
                SELECT recorded_at, bmi
                FROM bmi_records
                WHERE name = ? COLLATE NOCASE
                ORDER BY recorded_at, id
            """, (name,))

            records = cursor.fetchall()

        if not records:
            messagebox.showinfo(
                "No Records",
                "No BMI history found for this user."
            )
            return

        dates = [
            datetime.strptime(row[0], "%Y-%m-%d %H:%M:%S")
            for row in records
        ]

        bmi_values = [row[1] for row in records]

        graph_window = tk.Toplevel(root)
        graph_window.title(f"BMI History - {name}")
        graph_window.geometry("750x500")

        figure, axis = plt.subplots(figsize=(8, 4))

        axis.plot(
            dates,
            bmi_values,
            marker="o",
            linewidth=2,
            label="BMI"
        )

        axis.axhspan(
            18.5, 24.9,
            alpha=0.12,
            label="Normal BMI range"
        )

        axis.set_title(f"BMI Trend for {name}")
        axis.set_xlabel("Date and Time")
        axis.set_ylabel("BMI")
        axis.grid(True)
        axis.legend()

        figure.autofmt_xdate()
        figure.tight_layout()

        canvas = FigureCanvasTkAgg(
            figure, master=graph_window
        )
        canvas.draw()
        canvas.get_tk_widget().pack(
            fill=tk.BOTH, expand=True
        )

    except (sqlite3.Error, ValueError) as error:
        messagebox.showerror(
            "History Error",
            f"Unable to display BMI history:\n{error}"
        )


# ---------------- MAIN GUI ----------------

root = tk.Tk()
root.title("BMI Calculator - OIBSIP")
root.geometry("520x570")
root.configure(bg="#F1F5F9")
root.resizable(False, False)

initialize_database()

title_label = tk.Label(
    root,
    text="BMI CALCULATOR",
    font=("Arial", 23, "bold"),
    bg="#F1F5F9",
    fg="#1E293B"
)
title_label.pack(pady=20)

subtitle = tk.Label(
    root,
    text="Calculate and track your Body Mass Index",
    font=("Arial", 10),
    bg="#F1F5F9",
    fg="#64748B"
)
subtitle.pack(pady=3)


# Input frame

input_frame = tk.Frame(
    root,
    bg="white",
    padx=25,
    pady=20
)
input_frame.pack(padx=30, pady=15, fill="x")


def create_input(label_text, row):
    label = tk.Label(
        input_frame,
        text=label_text,
        font=("Arial", 11, "bold"),
        bg="white"
    )
    label.grid(row=row, column=0, sticky="w", pady=12)

    entry = tk.Entry(
        input_frame,
        font=("Arial", 12),
        width=23,
        relief="solid",
        bd=1
    )
    entry.grid(row=row, column=1, padx=12, pady=12)

    return entry


name_entry = create_input("User Name:", 0)
weight_entry = create_input("Weight (kg):", 1)
height_entry = create_input("Height (m):", 2)


# Calculate and save button

save_button = tk.Button(
    root,
    text="Calculate BMI & Save Record",
    font=("Arial", 11, "bold"),
    bg="#2563EB",
    fg="white",
    activebackground="#1D4ED8",
    activeforeground="white",
    relief="flat",
    padx=15,
    pady=10,
    command=save_record
)
save_button.pack(pady=12)


# Result display

result_label = tk.Label(
    root,
    text="Your BMI result will appear here",
    font=("Arial", 14, "bold"),
    bg="#F1F5F9",
    fg="#334155",
    justify="center"
)
result_label.pack(pady=15)


# History graph button

history_button = tk.Button(
    root,
    text="View BMI History Graph",
    font=("Arial", 11, "bold"),
    bg="#16A34A",
    fg="white",
    activebackground="#15803D",
    activeforeground="white",
    relief="flat",
    padx=15,
    pady=10,
    command=show_history
)
history_button.pack(pady=10)


footer = tk.Label(
    root,
    text="AICTE Oasis Infobyte Python Internship",
    font=("Arial", 9),
    bg="#F1F5F9",
    fg="#64748B"
)
footer.pack(side="bottom", pady=15)


root.mainloop()
