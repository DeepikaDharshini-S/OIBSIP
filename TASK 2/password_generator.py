
import tkinter as tk
from tkinter import ttk, messagebox
import secrets
import string


class PasswordGenerator:
    def __init__(self, root):
        self.root = root
        self.root.title("Advanced Password Generator")
        self.root.geometry("540x620")
        self.root.resizable(False, False)
        self.root.configure(bg="#172033")

        self.password = tk.StringVar()
        self.length = tk.IntVar(value=16)
        self.uppercase = tk.BooleanVar(value=True)
        self.lowercase = tk.BooleanVar(value=True)
        self.numbers = tk.BooleanVar(value=True)
        self.symbols = tk.BooleanVar(value=True)

        self.create_interface()

    def create_interface(self):
        title = tk.Label(
            self.root,
            text="PASSWORD GENERATOR",
            font=("Arial", 22, "bold"),
            bg="#172033",
            fg="#ffffff"
        )
        title.pack(pady=(25, 5))

        subtitle = tk.Label(
            self.root,
            text="Create strong and secure passwords",
            font=("Arial", 11),
            bg="#172033",
            fg="#b8c5d9"
        )
        subtitle.pack(pady=5)

        main = tk.Frame(self.root, bg="#24324a", padx=25, pady=22)
        main.pack(padx=25, pady=25, fill="both", expand=True)

        tk.Label(
            main, text="Password Length",
            font=("Arial", 12, "bold"),
            bg="#24324a", fg="white"
        ).pack(anchor="w")

        self.length_label = tk.Label(
            main, text="16 characters",
            font=("Arial", 11),
            bg="#24324a", fg="#55d6be"
        )
        self.length_label.pack(anchor="w", pady=5)

        length_scale = tk.Scale(
            main,
            from_=8,
            to=32,
            orient="horizontal",
            variable=self.length,
            command=self.update_length,
            bg="#24324a",
            fg="white",
            highlightthickness=0,
            troughcolor="#55d6be",
            activebackground="#55d6be"
        )
        length_scale.pack(fill="x", pady=(0, 15))

        tk.Label(
            main, text="Character Options",
            font=("Arial", 12, "bold"),
            bg="#24324a", fg="white"
        ).pack(anchor="w", pady=(5, 10))

        options = [
            ("Uppercase letters (A-Z)", self.uppercase),
            ("Lowercase letters (a-z)", self.lowercase),
            ("Numbers (0-9)", self.numbers),
            ("Special symbols (!@#$)", self.symbols)
        ]

        for text, variable in options:
            tk.Checkbutton(
                main,
                text=text,
                variable=variable,
                font=("Arial", 10),
                bg="#24324a",
                fg="white",
                selectcolor="#172033",
                activebackground="#24324a",
                activeforeground="white"
            ).pack(anchor="w", pady=3)

        tk.Label(
            main, text="Generated Password",
            font=("Arial", 12, "bold"),
            bg="#24324a", fg="white"
        ).pack(anchor="w", pady=(20, 8))

        password_entry = tk.Entry(
            main,
            textvariable=self.password,
            font=("Consolas", 13),
            justify="center",
            state="readonly",
            readonlybackground="#ffffff",
            fg="#172033",
            relief="flat"
        )
        password_entry.pack(fill="x", ipady=10)

        self.strength_label = tk.Label(
            main,
            text="Password strength: Not generated",
            font=("Arial", 10, "bold"),
            bg="#24324a",
            fg="#55d6be"
        )
        self.strength_label.pack(pady=12)

        button_frame = tk.Frame(main, bg="#24324a")
        button_frame.pack(fill="x", pady=12)

        tk.Button(
            button_frame,
            text="GENERATE",
            command=self.generate_password,
            bg="#55d6be",
            fg="#172033",
            font=("Arial", 10, "bold"),
            relief="flat",
            cursor="hand2",
            padx=12,
            pady=10
        ).pack(side="left", expand=True, fill="x", padx=4)

        tk.Button(
            button_frame,
            text="COPY",
            command=self.copy_password,
            bg="#3978d4",
            fg="white",
            font=("Arial", 10, "bold"),
            relief="flat",
            cursor="hand2",
            padx=12,
            pady=10
        ).pack(side="left", expand=True, fill="x", padx=4)

        tk.Button(
            button_frame,
            text="CLEAR",
            command=self.clear_password,
            bg="#d9534f",
            fg="white",
            font=("Arial", 10, "bold"),
            relief="flat",
            cursor="hand2",
            padx=12,
            pady=10
        ).pack(side="left", expand=True, fill="x", padx=4)

        tk.Label(
            main,
            text="Tip: Use at least 12 characters for better security.",
            font=("Arial", 9),
            bg="#24324a",
            fg="#b8c5d9"
        ).pack(pady=(12, 0))

    def update_length(self, value):
        self.length_label.config(
            text=f"{int(float(value))} characters"
        )

    def generate_password(self):
        characters = ""
        required = []

        if self.uppercase.get():
            characters += string.ascii_uppercase
            required.append(secrets.choice(string.ascii_uppercase))

        if self.lowercase.get():
            characters += string.ascii_lowercase
            required.append(secrets.choice(string.ascii_lowercase))

        if self.numbers.get():
            characters += string.digits
            required.append(secrets.choice(string.digits))

        if self.symbols.get():
            characters += "!@#$%^&*()-_=+"
            required.append(secrets.choice("!@#$%^&*()-_=+"))

        if not characters:
            messagebox.showwarning(
                "Selection Required",
                "Please select at least one character option."
            )
            return

        password_length = self.length.get()

        if len(required) > password_length:
            messagebox.showwarning(
                "Invalid Length",
                "Increase the password length."
            )
            return

        remaining = [
            secrets.choice(characters)
            for _ in range(password_length - len(required))
        ]

        password_list = required + remaining

        # Securely shuffle the characters
        for i in range(len(password_list) - 1, 0, -1):
            j = secrets.randbelow(i + 1)
            password_list[i], password_list[j] = (
                password_list[j], password_list[i]
            )

        generated = "".join(password_list)
        self.password.set(generated)

        self.check_strength(generated)

    def check_strength(self, password):
        score = 0

        if len(password) >= 12:
            score += 1
        if len(password) >= 16:
            score += 1
        if any(c.isupper() for c in password):
            score += 1
        if any(c.islower() for c in password):
            score += 1
        if any(c.isdigit() for c in password):
            score += 1
        if any(not c.isalnum() for c in password):
            score += 1

        if score <= 2:
            strength = "Weak"
        elif score <= 4:
            strength = "Medium"
        else:
            strength = "Strong"

        self.strength_label.config(
            text=f"Password strength: {strength}"
        )

    def copy_password(self):
        generated = self.password.get()

        if not generated:
            messagebox.showwarning(
                "No Password",
                "Generate a password before copying."
            )
            return

        self.root.clipboard_clear()
        self.root.clipboard_append(generated)
        self.root.update()
        messagebox.showinfo(
            "Copied",
            "Password copied to clipboard!"
        )

    def clear_password(self):
        self.password.set("")
        self.strength_label.config(
            text="Password strength: Not generated"
        )


if __name__ == "__main__":
    root = tk.Tk()
    app = PasswordGenerator(root)
    root.mainloop()
