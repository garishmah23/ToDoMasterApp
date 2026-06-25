import customtkinter as ctk
import json
import os
from datetime import datetime

# ---------------- SETTINGS ---------------- #

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

TASK_FILE = "tasks.json"


# ---------------- APP ---------------- #

class TodoApp:

    def __init__(self, root):
        self.root = root
        self.root.title("TaskFlow Pro")
        self.root.geometry("650x750")
        self.root.resizable(False, False)

        self.tasks = []
        self.load_tasks()

        self.create_ui()
        self.display_tasks()

    # ---------- UI ---------- #

    def create_ui(self):

        # Title
        title = ctk.CTkLabel(
            self.root,
            text="TASKFLOW PRO",
            font=("Segoe UI", 34, "bold")
        )
        title.pack(pady=(15, 5))

        # Dark Mode
        self.theme_switch = ctk.CTkSwitch(
            self.root,
            text="Dark Mode",
            command=self.toggle_theme
        )
        self.theme_switch.pack()

        # Header Card
        self.header = ctk.CTkFrame(
            self.root,
            corner_radius=20,
            fg_color="#5B5FEF",
            height=150
        )
        self.header.pack(fill="x", padx=20, pady=15)

        today = datetime.now().strftime("%A, %d %B")

        self.date_label = ctk.CTkLabel(
            self.header,
            text=today,
            font=("Segoe UI", 18, "bold"),
            text_color="white"
        )
        self.date_label.pack(pady=(15, 10))

        stats_frame = ctk.CTkFrame(
            self.header,
            fg_color="transparent"
        )
        stats_frame.pack()

        self.total_label = ctk.CTkLabel(
            stats_frame,
            text="0\nTotal",
            font=("Segoe UI", 16, "bold"),
            text_color="white"
        )
        self.total_label.grid(row=0, column=0, padx=40)

        self.remaining_label = ctk.CTkLabel(
            stats_frame,
            text="0\nRemaining",
            font=("Segoe UI", 16, "bold"),
            text_color="white"
        )
        self.remaining_label.grid(row=0, column=1, padx=40)

        self.done_label = ctk.CTkLabel(
            stats_frame,
            text="0\nDone",
            font=("Segoe UI", 16, "bold"),
            text_color="white"
        )
        self.done_label.grid(row=0, column=2, padx=40)

        self.progress = ctk.CTkProgressBar(
            self.header,
            width=350
        )
        self.progress.pack(pady=15)
        self.progress.set(0)

        # Entry
        self.task_entry = ctk.CTkEntry(
            self.root,
            height=45,
            corner_radius=15,
            placeholder_text="✍ Add a new task...",
            font=("Segoe UI", 14)
        )
        self.task_entry.pack(fill="x", padx=20, pady=10)

        # Add Button
        add_btn = ctk.CTkButton(
            self.root,
            text="+ Add New Task",
            height=45,
            width=220,
            corner_radius=15,
            font=("Segoe UI", 15, "bold"),
            fg_color="#5B5FEF",
            hover_color="#4A4ED8",
            command=self.add_task
        )
        add_btn.pack(pady=10)

        # Task Area
        self.task_frame = ctk.CTkScrollableFrame(
            self.root,
            width=600,
            height=400
        )
        self.task_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=15
        )

    # ---------- FUNCTIONS ---------- #

    def add_task(self):

        task = self.task_entry.get().strip()

        if task:

            self.tasks.append({
                "task": task,
                "done": False
            })

            self.task_entry.delete(0, "end")

            self.save_tasks()
            self.display_tasks()

    def toggle_task(self, index):

        self.tasks[index]["done"] = not self.tasks[index]["done"]

        self.save_tasks()
        self.display_tasks()

    def delete_task(self, index):

        del self.tasks[index]

        self.save_tasks()
        self.display_tasks()

    def display_tasks(self):

        for widget in self.task_frame.winfo_children():
            widget.destroy()

        for index, task in enumerate(self.tasks):

            card = ctk.CTkFrame(
                self.task_frame,
                corner_radius=15,
                height=60
            )
            card.pack(fill="x", pady=8, padx=5)

            checkbox = ctk.CTkCheckBox(
                card,
                text=task["task"],
                font=("Segoe UI", 14),
                command=lambda i=index:
                self.toggle_task(i)
            )

            if task["done"]:
                checkbox.select()

            checkbox.pack(
                side="left",
                padx=15,
                pady=15
            )

            delete_btn = ctk.CTkButton(
                card,
                text="🗑",
                width=40,
                fg_color="red",
                hover_color="darkred",
                command=lambda i=index:
                self.delete_task(i)
            )
            delete_btn.pack(
                side="right",
                padx=10
            )

        self.update_stats()

    def update_stats(self):

        total = len(self.tasks)

        done = sum(task["done"] for task in self.tasks)

        remaining = total - done

        self.total_label.configure(
            text=f"{total}\nTotal"
        )

        self.remaining_label.configure(
            text=f"{remaining}\nRemaining"
        )

        self.done_label.configure(
            text=f"{done}\nDone"
        )

        if total > 0:
            self.progress.set(done / total)
        else:
            self.progress.set(0)

    def toggle_theme(self):

        if self.theme_switch.get():
            ctk.set_appearance_mode("dark")
        else:
            ctk.set_appearance_mode("light")

    # ---------- JSON ---------- #

    def save_tasks(self):

        with open(TASK_FILE, "w") as file:
            json.dump(
                self.tasks,
                file,
                indent=4
            )

    def load_tasks(self):

        if os.path.exists(TASK_FILE):

            try:
                with open(TASK_FILE, "r") as file:
                    self.tasks = json.load(file)

            except:
                self.tasks = []


# ---------------- RUN ---------------- #

root = ctk.CTk()

app = TodoApp(root)

root.mainloop()