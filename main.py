import tkinter as tk
from tkinter import ttk
from database import Database
from ui.employees_tab import EmployeesTab
from ui.fabrics_tab import FabricsTab
from ui.production_tab import ProductionTab
from ui.reports_tab import ReportsTab

class FabricTrackerApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Fabric Production Tracker")
        self.geometry("1024x768")
        
        self.db = Database()
        
        self.create_widgets()
        
    def create_widgets(self):
        self.notebook = ttk.Notebook(self)
        self.notebook.pack(expand=True, fill='both')
        
        # Dashboard Tab
        self.dashboard_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.dashboard_frame, text="Dashboard")
        ttk.Label(self.dashboard_frame, text="Welcome to Fabric Tracker").pack(pady=20)
        
        # Production Tab
        self.production_tab = ProductionTab(self.notebook, self.db)
        self.notebook.add(self.production_tab, text="Daily Production")
        
        # Employees Tab
        self.employees_tab = EmployeesTab(self.notebook, self.db)
        self.notebook.add(self.employees_tab, text="Employees")
        
        # Fabrics Tab
        self.fabrics_tab = FabricsTab(self.notebook, self.db)
        self.notebook.add(self.fabrics_tab, text="Fabrics")
        
        # Reports Tab
        self.reports_tab = ReportsTab(self.notebook, self.db)
        self.notebook.add(self.reports_tab, text="Reports")

if __name__ == "__main__":
    app = FabricTrackerApp()
    app.mainloop()
