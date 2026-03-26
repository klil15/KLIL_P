import tkinter as tk
from tkinter import ttk

class Dashboard(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Sample Dashboard")
        self.geometry("600x400")
        self.configure(bg="#f0f0f0")
        self.create_widgets()

    def create_widgets(self):
        title_label = tk.Label(self, text="Dashboard", font=("Arial", 24), bg="#f0f0f0")
        title_label.pack(pady=20)

        # Example table (Treeview)
        columns = ("ID", "Name", "Value")
        tree = ttk.Treeview(self, columns=columns, show="headings")
        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, anchor=tk.CENTER, width=120)
        
        # Sample data
        data = [
            (1, "Metric A", 100),
            (2, "Metric B", 200),
            (3, "Metric C", 150)
        ]
        for row in data:
            tree.insert("", tk.END, values=row)
        tree.pack(pady=10, fill="x", padx=40)

        # Example button
        refresh_button = ttk.Button(self, text="Refresh", command=self.refresh_data)
        refresh_button.pack(pady=20)

    def refresh_data(self):
        # Placeholder for refresh logic
        print("Dashboard data refreshed!")

if __name__ == "__main__":
    app = Dashboard()
    app.mainloop()