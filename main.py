import tkinter as tk
from tkinter import messagebox, ttk, filedialog
import sqlite3
import datetime
import csv

# =====================================================================
# 1. LIVE ENTERPRISE RELATIONAL DATABASE ENGINE
# =====================================================================
def init_advanced_database():
    conn = sqlite3.connect("electrical_contractor_pro.db")
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS project_ledger (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            client_name TEXT NOT NULL,
            phone_number TEXT NOT NULL,
            torrent_ref TEXT DEFAULT 'Not Filed',
            application_status TEXT,
            total_quotation REAL DEFAULT 0.0,
            amount_paid REAL DEFAULT 0.0,
            material_expenses REAL DEFAULT 0.0,
            balance_remaining REAL DEFAULT 0.0,
            payment_status TEXT,
            last_updated TEXT
        )
    ''')
    conn.commit()
    conn.close()


# =====================================================================
# 2. DUAL INTERACTIVE PORTAL SELECTION / LOGIN GATES
# =====================================================================
class GlobalPortalGateway:
    def __init__(self, root):
        self.root = root
        self.root.title("System Gateway - Electrical Contractor Portal")
        self.root.geometry("450x320")
        self.root.configure(bg="#0f172a")
        self.root.resizable(False, False)
        
        init_advanced_database()
        self.build_gateway_ui()

    def build_gateway_ui(self):
        tk.Label(self.root, text="TORRENT METER CONSOLE GATEWAY", font=("Segoe UI", 12, "bold"), fg="#38bdf8", bg="#0f172a").pack(pady=20)
        
        # Dual Path Access Choice Toggles
        self.user_mode = tk.StringVar(value="Client")
        
        radio_frame = tk.Frame(self.root, bg="#0f172a")
        radio_frame.pack(pady=10)
        
        tk.Radiobutton(radio_frame, text="Contractor Login (Admin)", variable=self.user_mode, value="Admin", font=("Segoe UI", 10), fg="#f8fafc", bg="#0f172a", selectcolor="#0f172a", activebackground="#0f172a", command=self.adapt_input_labels).grid(row=0, column=0, padx=15)
        tk.Radiobutton(radio_frame, text="Track Meter Status (Client)", variable=self.user_mode, value="Client", font=("Segoe UI", 10), fg="#f8fafc", bg="#0f172a", selectcolor="#0f172a", activebackground="#0f172a", command=self.adapt_input_labels).grid(row=0, column=1, padx=15)

        # Dynamic Variable Prompt Entry Block
        self.lbl_prompt = tk.Label(self.root, text="Enter Registered Mobile Number:", font=("Segoe UI", 10), fg="#94a3b8", bg="#0f172a")
        self.lbl_prompt.pack(pady=5)
        
        self.entry_auth = tk.Entry(self.root, font=("Segoe UI", 11), width=25, bd=1, relief="solid", justify="center")
        self.entry_auth.pack(pady=5)
        
        btn_go = tk.Button(self.root, text="Access System Profile", command=self.route_user_access, bg="#0284c7", fg="white", font=("Segoe UI", 10, "bold"), relief="flat", padx=20, pady=5)
        btn_go.pack(pady=20)

    def adapt_input_labels(self):
        if self.user_mode.get() == "Admin":
            self.lbl_prompt.config(text="Enter Admin Security Passcode:")
            self.entry_auth.config(show="*")
        else:
            self.lbl_prompt.config(text="Enter Registered Mobile Number:")
            self.entry_auth.config(show="")

    def route_user_access(self):
        mode = self.user_mode.get()
        auth_string = self.entry_auth.get().strip()

        if mode == "Admin":
            if auth_string == "admin123":
                self.root.destroy()
                self.launch_admin_dashboard()
            else:
                messagebox.showerror("Security Warning", "Invalid Admin Authorization Passcode.")
        
        elif mode == "Client":
            if not auth_string:
                messagebox.showwarning("Input Missing", "Please enter your registered phone number to track your meter status.")
                return
                
            conn = sqlite3.connect("electrical_contractor_pro.db")
            cursor = conn.cursor()
            cursor.execute("SELECT client_name, torrent_ref, application_status, total_quotation, amount_paid, balance_remaining FROM project_ledger WHERE phone_number=?", (auth_string,))
            client_record = cursor.fetchone()
            conn.close()

            if client_record:
                self.root.destroy()
                self.launch_client_status_view(client_record)
            else:
                messagebox.showerror("Not Found", f"No meter application found matching the number: '{auth_string}'\nPlease verify with the contractor.")

    def launch_admin_dashboard(self):
        admin_window = tk.Tk()
        admin_window.protocol("WM_DELETE_WINDOW", admin_window.quit)
        ElectricalProDashboard(admin_window)
        admin_window.mainloop()

    def launch_client_status_view(self, data):
        client_window = tk.Tk()
        client_window.protocol("WM_DELETE_WINDOW", client_window.quit)
        ClientStatusViewPanel(client_window, data)
        client_window.mainloop()


# =====================================================================
# 3. HIGH-END CLIENT RECOGNITION PANEL (READ-ONLY SCREEN)
# =====================================================================
class ClientStatusViewPanel:
    def __init__(self, root, profile_data):
        self.root = root
        self.root.title("Client Connection Status Window")
        self.root.geometry("500x420")
        self.root.configure(bg="#ffffff")
        self.data = profile_data
        
        self.build_client_display_ui()

    def build_client_display_ui(self):
        # Header Welcome Branding Banner
        top_bar = tk.Frame(self.root, bg="#10b981", height=60)
        top_bar.pack(fill="x", side="top")
        tk.Label(top_bar, text=f"WELCOME, {self.data[0].upper()}", font=("Segoe UI", 12, "bold"), fg="white", bg="#10b981").pack(pady=15)

        card_container = tk.Frame(self.root, bg="#ffffff", padx=25, pady=20)
        card_container.pack(fill="both", expand=True)

        # Technical Connection Variables
        tk.Label(card_container, text="TORRENT APPLICATION PROFILE", font=("Segoe UI", 10, "bold"), fg="#64748b", bg="#ffffff").pack(anchor="w", pady=5)
        
        ref_id = self.data[1] if self.data[1] else "Not Filed / Processing Papers"
        tk.Label(card_container, text=f"Torrent Tracking ID: {ref_id}", font=("Segoe UI", 11), fg="#0f172a", bg="#ffffff").pack(anchor="w", pady=3)
        
        # Stage Progress Status Bar Notification Box
        stage_frame = tk.Frame(card_container, bg="#eff6ff", bd=1, relief="solid", padx=15, pady=10)
        stage_frame.pack(fill="x", pady=15)
        tk.Label(stage_frame, text="Current Installation Stage:", font=("Segoe UI", 9), fg="#1e40af", bg="#eff6ff").pack(anchor="w")
        tk.Label(stage_frame, text=self.data[2], font=("Segoe UI", 12, "bold"), fg="#1d4ed8", bg="#eff6ff").pack(anchor="w", pady=2)

        # Divider Separator Line
        canvas = tk.Canvas(card_container, height=2, bg="#e2e8f0", bd=0, highlightthickness=0)
        canvas.pack(fill="x", pady=10)

        # Financial Tracking Accounts Metrics Card Rows
        tk.Label(card_container, text="ACCOUNT BALANCE STATEMENT", font=("Segoe UI", 10, "bold"), fg="#64748b", bg="#ffffff").pack(anchor="w", pady=5)

        # Convert numbers cleanly to localized format strings
        quote, paid, balance = self.data[3], self.data[4], self.data[5]

        self.add_stat_row(card_container, "Total Agreed Contract Value:", f"₹{quote:,.2f}", "#475569")
        self.add_stat_row(card_container, "Total Cash Received / Advance paid:", f"₹{paid:,.2f}", "#16a34a")
        self.add_stat_row(card_container, "Outstanding Due Balance Remaining:", f"₹{balance:,.2f}", "#dc2626" if balance > 0 else "#16a34a")

        # Bottom Close Interface Trigger Button
        btn_exit = tk.Button(self.root, text="Close Status View", command=self.root.destroy, bg="#64748b", fg="white", font=("Segoe UI", 9, "bold"), relief="flat", padx=15, pady=5)
        btn_exit.pack(pady=20)

    def add_stat_row(self, parent, label_text, value_text, value_color):
        row = tk.Frame(parent, bg="#ffffff")
        row.pack(fill="x", pady=4)
        tk.Label(row, text=label_text, font=("Segoe UI", 10.5), fg="#334155", bg="#ffffff").pack(side="left")
        tk.Label(row, text=value_text, font=("Segoe UI", 11, "bold"), fg=value_color, bg="#ffffff").pack(side="right")


# =====================================================================
# 4. MASTER ENTERPRISE OPERATIONAL EXECUTIVE INTERFACE (ADMIN PANEL)
# =====================================================================
class ElectricalProDashboard:
    def __init__(self, root):
        self.root = root
        self.root.title("Enterprise Contractor Console & Project Accountant")
        self.root.geometry("1120x740")
        self.root.configure(bg="#f8fafc")
        
        self.build_dashboard_layout()
        self.refresh_master_ledger()
        self.selected_id = None

    def build_dashboard_layout(self):
        header = tk.Frame(self.root, bg="#0284c7", height=70)
        header.pack(fill="x", side="top")
        
        lbl_title = tk.Label(
            header, text="CONTRACTOR COMPREHENSIVE BUSINESS MANAGER (ADMIN LOGGED IN)", 
            font=("Segoe UI", 13, "bold"), fg="#ffffff", bg="#0284c7"
        )
        lbl_title.pack(pady=20)

        workspace = tk.Frame(self.root, bg="#f8fafc")
        workspace.pack(fill="x", padx=20, pady=10)

        # Left Panel (Profile Setup)
        panel_left = tk.LabelFrame(workspace, text=" 1. Register Account / Core Contract ", font=("Segoe UI", 10, "bold"), bg="#ffffff", fg="#334155", padx=15, pady=10)
        panel_left.pack(side="left", fill="both", expand=True, padx=5)

        tk.Label(panel_left, text="Client Name:", bg="#ffffff", font=("Segoe UI", 10)).grid(row=0, column=0, sticky="w", pady=4)
        self.ent_name = tk.Entry(panel_left, width=22, font=("Segoe UI", 10), bd=1, relief="solid")
        self.ent_name.grid(row=0, column=1, padx=10, pady=4)

        tk.Label(panel_left, text="Phone Contact:", bg="#ffffff", font=("Segoe UI", 10)).grid(row=1, column=0, sticky="w", pady=4)
        self.ent_phone = tk.Entry(panel_left, width=22, font=("Segoe UI", 10), bd=1, relief="solid")
        self.ent_phone.grid(row=1, column=1, padx=10, pady=4)

        tk.Label(panel_left, text="Torrent Ref ID:", bg="#ffffff", font=("Segoe UI", 10)).grid(row=2, column=0, sticky="w", pady=4)
        self.ent_ref = tk.Entry(panel_left, width=22, font=("Segoe UI", 10), bd=1, relief="solid")
        self.ent_ref.grid(row=2, column=1, padx=10, pady=4)

        tk.Label(panel_left, text="Total Budget (₹):", bg="#ffffff", font=("Segoe UI", 10)).grid(row=3, column=0, sticky="w", pady=4)
        self.ent_quote = tk.Entry(panel_left, width=22, font=("Segoe UI", 10), bd=1, relief="solid")
        self.ent_quote.grid(row=3, column=1, padx=10, pady=4)
        self.ent_quote.insert(0, "0.0")

        tk.Label(panel_left, text="Advance Collected (₹):", bg="#ffffff", font=("Segoe UI", 10)).grid(row=4, column=0, sticky="w", pady=4)
        self.ent_paid = tk.Entry(panel_left, width=22, font=("Segoe UI", 10), bd=1, relief="solid")
        self.ent_paid.grid(row=4, column=1, padx=10, pady=4)
        self.ent_paid.insert(0, "0.0")

        tk.Label(panel_left, text="Torrent Stage:", bg="#ffffff", font=("Segoe UI", 10)).grid(row=5, column=0, sticky="w", pady=4)
        self.cb_stage = ttk.Combobox(panel_left, values=[
            "1. Documents Pending", "2. Submitted to Torrent", "3. Field Inspection", "4. Charges Disbursed", "5. Meter Active / Online"
        ], state="readonly", width=19, font=("Segoe UI", 9))
        self.cb_stage.grid(row=5, column=1, padx=10, pady=4)
        self.cb_stage.set("1. Documents Pending")

        btn_save = tk.Button(panel_left, text="Establish Profile", command=self.action_register_client, bg="#0284c7", fg="white", font=("Segoe UI", 9, "bold"), relief="flat", padx=12, pady=4)
        btn_save.grid(row=6, column=1, pady=10, sticky="e")

        # Right Panel (Quick Operational Modifier Tools)
        panel_right = tk.LabelFrame(workspace, text=" 2. Process Cash Collection & Materials Expenses ", font=("Segoe UI", 10, "bold"), bg="#ffffff", fg="#b91c1c", padx=15, pady=10)
        panel_right.pack(side="right", fill="both", expand=True, padx=5)

        self.lbl_focus = tk.Label(panel_right, text="Active Context: Choose Row Record", font=("Segoe UI", 11, "bold"), bg="#ffffff", fg="#64748b")
        self.lbl_focus.pack(anchor="w", pady=2)
        
        self.lbl_profit = tk.Label(panel_right, text="Project Net Earnings: --", font=("Segoe UI", 11, "bold"), bg="#ffffff", fg="#16a34a")
        self.lbl_profit.pack(anchor="w", pady=2)

        tk.Label(panel_right, text="Increment Application Flow Status:", bg="#ffffff", font=("Segoe UI", 10)).pack(anchor="w", pady=1)
        self.cb_quick_stage = ttk.Combobox(panel_right, values=[
            "1. Documents Pending", "2. Submitted to Torrent", "3. Field Inspection", "4. Charges Disbursed", "5. Meter Active / Online"
        ], state="readonly", width=34, font=("Segoe UI", 9))
        self.cb_quick_stage.pack(anchor="w", pady=3)

        input_subframe = tk.Frame(panel_right, bg="#ffffff")
        input_subframe.pack(fill="x", pady=5)

        tk.Label(input_subframe, text="Add Received Income (₹):", bg="#ffffff", fg="#15803d", font=("Segoe UI", 10, "bold")).grid(row=0, column=0, sticky="w")
        self.ent_add_money = tk.Entry(input_subframe, width=16, font=("Segoe UI", 10, "bold"), bd=1, relief="solid")
        self.ent_add_money.grid(row=0, column=1, padx=5, pady=3)
        self.ent_add_money.insert(0, "0.0")

        tk.Label(input_subframe, text="Add Costs/Expenses (₹):", bg="#ffffff", fg="#b91c1c", font=("Segoe UI", 10, "bold")).grid(row=1, column=0, sticky="w")
        self.ent_add_expense = tk.Entry(input_subframe, width=16, font=("Segoe UI", 10, "bold"), bd=1, relief="solid")
        self.ent_add_expense.grid(row=1, column=1, padx=5, pady=3)
        self.ent_add_expense.insert(0, "0.0")

        action_strip = tk.Frame(panel_right, bg="#ffffff")
        action_strip.pack(fill="x", pady=10)

        self.btn_apply = tk.Button(action_strip, text="Apply Changes", command=self.action_apply_updates, bg="#10b981", fg="white", font=("Segoe UI", 10, "bold"), relief="flat", state="disabled", padx=15, pady=4)
        self.btn_apply.pack(side="left", padx=2)

        self.btn_delete = tk.Button(action_strip, text="Purge Record", command=self.action_purge_record, bg="#ef4444", fg="white", font=("Segoe UI", 9), relief="flat", state="disabled", padx=10, pady=4)
        self.btn_delete.pack(side="left", padx=2)

        # Bottom Master Registry
        view_frame = tk.LabelFrame(self.root, text=" Master Database Portfolio Ledger ", font=("Segoe UI", 10, "bold"), bg="#ffffff", fg="#334155", padx=10, pady=10)
        view_frame.pack(fill="both", expand=True, padx=25, pady=5)

        columns = ("id", "name", "phone", "ref", "stage", "quote", "paid", "exp", "bal", "flag")
        self.table = ttk.Treeview(view_frame, columns=columns, show="headings", height=10)
        
        self.table.heading("id", text="ID")
        self.table.heading("name", text="Client Profile Name")
        self.table.heading("phone", text="Phone No")
        self.table.heading("ref", text="Torrent ID")
        self.table.heading("stage", text="Meter Pipeline Status")
        self.table.heading("quote", text="Contract Price")
        self.table.heading("paid", text="Cash Collected")
        self.table.heading("exp", text="Material Outgoings")
        self.table.heading("bal", text="Due Balance")
        self.table.heading("flag", text="Bill State")

        self.table.column("id", width=35, anchor="center")
        self.table.column("name", width=140)
        self.table.column("phone", width=105)
        self.table.column("ref", width=100)
        self.table.column("stage", width=160)
        self.table.column("quote", width=95, anchor="e")
        self.table.column("paid", width=95, anchor="e")
        self.table.column("exp", width=110, anchor="e")
        self.table.column("bal", width=100, anchor="e")
        self.table.column("flag", width=100, anchor="center")
        
        self.table.pack(fill="both", expand=True, pady=5)
        
        self.table.tag_configure("fully_paid", background="#d1fae5", foreground="#065f46")
        self.table.tag_configure("pending", background="#fef3c7", foreground="#92400e")
        
        self.table.bind("<<TreeviewSelect>>", self.action_handle_selection)

        bottom_controls = tk.Frame(self.root, bg="#f8fafc")
        bottom_controls.pack(fill="x", padx=25, pady=10)

        btn_export = tk.Button(
            bottom_controls, text="📊 Export Entire Logbook to CSV (Excel)", 
            command=self.action_export_to_csv, bg="#0f172a", fg="#ffffff", 
            font=("Segoe UI", 10, "bold"), relief="flat", padx=20, pady=6
        )
        btn_export.pack(side="right")

    # =====================================================================
    # ADMIN CORE FUNCTIONAL BACKEND
    # =====================================================================
    def action_export_to_csv(self):
        file_path = filedialog.asksaveasfilename(defaultextension=".csv", filetypes=[("CSV Files", "*.csv")])
        if not file_path: return
        try:
            conn = sqlite3.connect("electrical_contractor_pro.db")
            cursor = conn.cursor()
            # FIX: Corrected column name to last_updated to match table schema
            cursor.execute("SELECT id, client_name, phone_number, torrent_ref, application_status, total_quotation, amount_paid, material_expenses, balance_remaining, payment_status, last_updated FROM project_ledger")
            rows = cursor.fetchall()
            conn.close()
            headers = ["ID", "Customer Name", "Contact", "Torrent ID", "Progress Phase", "Total Budget", "Cash Collected", "Material Cost", "Balance Due", "Bill State", "Last Updated"]
            with open(file_path, mode="w", newline="", encoding="utf-8") as file:
                writer = csv.writer(file)
                writer.writerow(headers)
                writer.writerows(rows)
            messagebox.showinfo("Export Successful", "Data exported safely.")
        except Exception as error:
            messagebox.showerror("Export Failed", str(error))

    def action_register_client(self):
        name = self.ent_name.get().strip()
        phone = self.ent_phone.get().strip()
        ref_num = self.ent_ref.get().strip()
        stage = self.cb_stage.get()

        if not name or not phone:
            messagebox.showwarning("Form Error", "Name and Phone parameters are required.")
            return

        try:
            quote = float(self.ent_quote.get().strip())
            paid = float(self.ent_paid.get().strip())
        except ValueError:
            messagebox.showerror("Value Error", "Please provide numerical data fields only.")
            return

        balance = quote - paid
        bill_flag = "Cleared" if balance <= 0 else "Due Balance"
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")

        conn = sqlite3.connect("electrical_contractor_pro.db")
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO project_ledger (client_name, phone_number, torrent_ref, application_status, total_quotation, amount_paid, material_expenses, balance_remaining, payment_status, last_updated)
            VALUES (?, ?, ?, ?, ?, ?, 0.0, ?, ?, ?)
        ''', (name, phone, ref_num, stage, quote, paid, balance, bill_flag, timestamp))
        conn.commit()
        conn.close()

        messagebox.showinfo("Logged", f"Profile initialized for: {name}")
        self.reset_form_parameters()
        self.refresh_master_ledger()

    def action_apply_updates(self):
        if not self.selected_id: return
        target_stage = self.cb_quick_stage.get()
        try:
            add_cash = float(self.ent_add_money.get().strip())
            add_costs = float(self.ent_add_expense.get().strip())
        except ValueError:
            messagebox.showerror("Error", "Numerical parameters required.")
            return

        conn = sqlite3.connect("electrical_contractor_pro.db")
        cursor = conn.cursor()
        cursor.execute("SELECT total_quotation, amount_paid, material_expenses FROM project_ledger WHERE id=?", (self.selected_id,))
        quote, current_paid, current_expenses = cursor.fetchone()

        new_paid_total = current_paid + add_cash
        new_expenses_total = current_expenses + add_costs
        new_balance = quote - new_paid_total
        new_bill_flag = "Cleared" if new_balance <= 0 else "Due Balance"
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")

        cursor.execute('''
            UPDATE project_ledger 
            SET application_status=?, amount_paid=?, material_expenses=?, balance_remaining=?, payment_status=?, last_updated=?
            WHERE id=?
        ''', (target_stage, new_paid_total, new_expenses_total, new_balance, new_bill_flag, timestamp, self.selected_id))
        conn.commit()
        conn.close()

        messagebox.showinfo("Saved", "Ledger updated.")
        self.reset_form_parameters()
        self.refresh_master_ledger()

    def action_purge_record(self):
        if not self.selected_id: return
        if messagebox.askyesno("Confirm Delete", "Delete this project profile permanently?"):
            conn = sqlite3.connect("electrical_contractor_pro.db")
            cursor = conn.cursor()
            cursor.execute("DELETE FROM project_ledger WHERE id=?", (self.selected_id,))
            conn.commit()
            conn.close()
            self.reset_form_parameters()
            self.refresh_master_ledger()

    def refresh_master_ledger(self):
        for item in self.table.get_children(): self.table.delete(item)
        conn = sqlite3.connect("electrical_contractor_pro.db")
        cursor = conn.cursor()
        cursor.execute("SELECT id, client_name, phone_number, torrent_ref, application_status, total_quotation, amount_paid, material_expenses, balance_remaining, payment_status FROM project_ledger")
        for record in cursor.fetchall():
            row_data = list(record)
            row_data[5] = f"₹{record[5]:,.2f}"
            row_data[6] = f"₹{record[6]:,.2f}"
            row_data[7] = f"₹{record[7]:,.2f}"
            row_data[8] = f"₹{record[8]:,.2f}"
            row_tag = "fully_paid" if record[9] == "Cleared" else "pending"
            self.table.insert("", "end", values=row_data, tags=(row_tag,))
        conn.close()

    def action_handle_selection(self, event):
        selected = self.table.selection()
        if not selected: return
        vals = self.table.item(selected, "values")
        self.selected_id = vals[0]
        name = vals[1]
        current_stage = vals[4]
        cleaned_paid = float(vals[6].replace("₹", "").replace(",", ""))
        cleaned_expenses = float(vals[7].replace("₹", "").replace(",", ""))
        net_profit = cleaned_paid - cleaned_expenses
        
        self.lbl_focus.config(text=f"Active Context: {name}", fg="#0284c7")
        self.lbl_profit.config(text=f"Project Net Earnings: ₹{net_profit:,.2f}", fg="#16a34a" if net_profit >= 0 else "#dc2626")
        self.cb_quick_stage.set(current_stage)
        self.btn_apply.config(state="normal")
        self.btn_delete.config(state="normal")

    def reset_form_parameters(self):
        self.selected_id = None
        self.ent_name.delete(0, tk.END)
        self.ent_phone.delete(0, tk.END)
        self.ent_ref.delete(0, tk.END)
        self.ent_quote.delete(0, tk.END)
        self.ent_quote.insert(0, "0.0")
        self.ent_paid.delete(0, tk.END)
        self.ent_paid.insert(0, "0.0")
        self.cb_stage.set("1. Documents Pending")
        self.lbl_focus.config(text="Active Context: Choose Row Record", fg="#64748b")
        self.lbl_profit.config(text="Project Net Earnings: --", fg="#16a34a")
        self.ent_add_money.delete(0, tk.END)
        self.ent_add_money.insert(0, "0.0")
        self.ent_add_expense.delete(0, tk.END)
        self.ent_add_expense.insert(0, "0.0")
        self.btn_apply.config(state="disabled")
        self.btn_delete.config(state="disabled")


# =====================================================================
# INTERFACE MAIN LOOP RUNTIME BOOTSTRAPPER
# =====================================================================
if __name__ == "__main__":
    gateway_window = tk.Tk()
    app_gateway = GlobalPortalGateway(gateway_window)
    gateway_window.mainloop()