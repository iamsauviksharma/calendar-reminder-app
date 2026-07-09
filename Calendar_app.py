import tkinter as tk
from tkinter import simpledialog, messagebox
import calendar
from datetime import datetime

class CalendarApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Monthly Calendar with Reminders")

        self.current_year = datetime.now().year
        self.current_month = datetime.now().month
        self.reminders = {} 

        self.header = tk.Label(root, text="", font=("Arial", 16))
        self.header.pack(pady=10)

        self.calendar_frame = tk.Frame(root)
        self.calendar_frame.pack()

        self.nav_frame = tk.Frame(root)
        self.nav_frame.pack(pady=10)

        tk.Button(self.nav_frame, text="<< Prev", command=self.prev_month).pack(side=tk.LEFT)
        tk.Button(self.nav_frame, text="Next >>", command=self.next_month).pack(side=tk.LEFT)

        self.display_calendar()

    def display_calendar(self):
        for widget in self.calendar_frame.winfo_children():
            widget.destroy()

        self.header.config(text=f"{calendar.month_name[self.current_month]} {self.current_year}")

        cal = calendar.monthcalendar(self.current_year, self.current_month)

        days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
        for day in days:
            tk.Label(self.calendar_frame, text=day, font=("Arial", 12, "bold"), width=8).grid(row=0, column=days.index(day))

        for row, week in enumerate(cal, start=1):
            for col, day in enumerate(week):
                if day == 0:
                    tk.Label(self.calendar_frame, text="", width=8).grid(row=row, column=col)
                else:
                    btn = tk.Button(self.calendar_frame, text=str(day), width=8,
                                    command=lambda d=day: self.add_reminder(d))
                    btn.grid(row=row, column=col)

    def add_reminder(self, day):
        date_str = f"{day}-{self.current_month}-{self.current_year}"
        reminder = simpledialog.askstring("Add Reminder", f"Enter reminder for {date_str}:")
        if reminder:
            if date_str not in self.reminders:
                self.reminders[date_str] = []
            self.reminders[date_str].append(reminder)
            messagebox.showinfo("Reminder Added", f"Reminder for {date_str}:\n{reminder}")

    def prev_month(self):
        if self.current_month == 1:
            self.current_month = 12
            self.current_year -= 1
        else:
            self.current_month -= 1
        self.display_calendar()

    def next_month(self):
        if self.current_month == 12:
            self.current_month = 1
            self.current_year += 1
        else:
            self.current_month += 1
        self.display_calendar()

if __name__ == "__main__":
    root = tk.Tk()
    app = CalendarApp(root)
    root.mainloop()
