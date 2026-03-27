import customtkinter as ctk
import sqlite3
import random
import datetime
import webbrowser

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# ---------------- DATABASE ----------------
conn = sqlite3.connect("users.db")
cursor = conn.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS users(username TEXT, password TEXT)")
conn.commit()

current_user = None

# ---------------- GOOGLE MAP ----------------
def open_map(location):
    webbrowser.open("https://www.google.com/maps/search/" + location)

# ---------------- ATTENDANCE ----------------
def open_attendance():
    win = ctk.CTkToplevel()
    win.title("Attendance")
    win.geometry("300x300")

    ctk.CTkLabel(win, text="📊 Attendance Tracker").pack(pady=10)

    total = ctk.CTkEntry(win, placeholder_text="Total Classes")
    total.pack(pady=5)

    attended = ctk.CTkEntry(win, placeholder_text="Attended Classes")
    attended.pack(pady=5)

    result = ctk.CTkLabel(win, text="")
    result.pack(pady=10)

    def calc():
        try:
            t = int(total.get())
            a = int(attended.get())
            p = (a/t)*100
            status = "Eligible ✅" if p>=75 else "Not Eligible ❌"
            result.configure(text=f"{p:.2f}%\n{status}")
        except:
            result.configure(text="Invalid input")

    ctk.CTkButton(win, text="Calculate", command=calc).pack()

# ---------------- DASHBOARD ----------------
def open_dashboard():
    dash = ctk.CTkToplevel()
    dash.title("Student Dashboard")
    dash.geometry("400x400")

    ctk.CTkLabel(dash, text=f"Welcome {current_user} 🎓",
                 font=("Arial", 18)).pack(pady=15)

    ctk.CTkLabel(dash, text="📅 Today's Info").pack(pady=5)

    info = f"""
Classes: 9 AM - 4 PM
Attendance Required: 75%
Next Exam: 20 May
Library: 8 AM - 8 PM
    """
    ctk.CTkLabel(dash, text=info).pack(pady=10)

# ---------------- CHATBOT ----------------
def get_response(user):
    user = user.lower()

    if "hi" in user:
        return "Hello 👋 Welcome to UniBot!"

    elif "canteen" in user:
        return "🍔 Canteen near Block B"

    elif "library" in user:
        return "📚 Library in main building"

    elif "timetable" in user:
        return "9-10 Lecture\n10-12 Lab\n2-4 Practical"

    elif "attendance" in user:
        return "Minimum 75% required"

    elif "map" in user:
        open_map("university campus")
        return "Opening map..."

    return random.choice([
        "Tell me more!",
        "Interesting 🤔",
        "Ask about campus 🎓"
    ])

# ---------------- CHAT ----------------
def send():
    msg = entry.get()
    if not msg:
        return

    add_msg(msg, True)
    entry.delete(0, "end")

    root.after(800, lambda: add_msg(get_response(msg), False))

def add_msg(text, user):
    bubble = ctk.CTkLabel(chat_frame,
                          text=text,
                          fg_color="#2563eb" if user else "#1e293b",
                          corner_radius=15,
                          wraplength=300,
                          padx=10,
                          pady=8)
    bubble.pack(anchor="e" if user else "w", pady=5)

# ---------------- LOGIN ----------------
def login():
    global current_user
    u = user_entry.get()
    p = pass_entry.get()

    cursor.execute("SELECT * FROM users WHERE username=? AND password=?", (u,p))
    if cursor.fetchone():
        current_user = u
        login_frame.pack_forget()
        open_chat()
    else:
        status.configure(text="Invalid ❌")

def register():
    try:
        cursor.execute("INSERT INTO users VALUES (?,?)",
                       (user_entry.get(), pass_entry.get()))
        conn.commit()
        status.configure(text="Registered ✅")
    except:
        status.configure(text="User exists ⚠")

# ---------------- MAIN CHAT ----------------
def open_chat():
    global chat_frame, entry

    main = ctk.CTkFrame(root)
    main.pack(fill="both", expand=True)

    # HEADER
    header = ctk.CTkFrame(main)
    header.pack(fill="x")

    ctk.CTkLabel(header, text="🎓 UniBot",
                 font=("Arial", 18)).pack(side="left", padx=10)

    ctk.CTkButton(header, text="Dashboard", command=open_dashboard).pack(side="right", padx=5)
    ctk.CTkButton(header, text="Attendance", command=open_attendance).pack(side="right", padx=5)

    # CHAT AREA
    chat_frame = ctk.CTkScrollableFrame(main)
    chat_frame.pack(fill="both", expand=True)

    # INPUT
    bottom = ctk.CTkFrame(main)
    bottom.pack(fill="x")

    entry = ctk.CTkEntry(bottom)
    entry.pack(side="left", fill="x", expand=True, padx=10, pady=10)

    entry.bind("<Return>", lambda e: send())

    ctk.CTkButton(bottom, text="Send", command=send).pack(side="right", padx=10)

# ---------------- MAIN ----------------
root = ctk.CTk()
root.geometry("650x550")
root.title("UniBot Ultimate")

login_frame = ctk.CTkFrame(root, corner_radius=20)
login_frame.pack(pady=120, padx=150)

ctk.CTkLabel(login_frame, text="UniBot Login",
             font=("Arial", 20)).pack(pady=10)

user_entry = ctk.CTkEntry(login_frame, placeholder_text="Username")
user_entry.pack(pady=5)

pass_entry = ctk.CTkEntry(login_frame, placeholder_text="Password", show="*")
pass_entry.pack(pady=5)

ctk.CTkButton(login_frame, text="Login", command=login).pack(pady=10)
ctk.CTkButton(login_frame, text="Register", command=register).pack()

status = ctk.CTkLabel(login_frame, text="")
status.pack()

root.mainloop()