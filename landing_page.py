import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import sqlite3
import random
import string
import datetime

class PGManagementSystem:

    def clear_window(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def __init__(self, root):
        self.root = root
        self.root.title("PG Management System")
        self.root.geometry("800x600")
        self.root.configure(bg="#f0f2f5") # Light grey background

        # --- 1. Database Setup (Placeholder) ---
        self.init_db()

        # --- 2. Header Section ---
        header_frame = tk.Frame(self.root, bg="#2c3e50", height=100)
        header_frame.pack(fill=tk.X)
        
        title_label = tk.Label(
            header_frame, 
            text="Welcome to PG Connect", 
            font=("Helvetica", 24, "bold"), 
            bg="#2c3e50", 
            fg="white"
        )
        title_label.pack(pady=30)

        # --- 3. Main Content / Landing Page ---
        self.main_frame = tk.Frame(self.root, bg="#f0f2f5")
        self.main_frame.pack(expand=True, fill=tk.BOTH)

        # Create a container for the selection cards
        selection_container = tk.Frame(self.main_frame, bg="#f0f2f5")
        selection_container.place(relx=0.5, rely=0.5, anchor=tk.CENTER)

        # Label asking "Who are you?"
        prompt_label = tk.Label(
            selection_container, 
            text="Please select your role to continue:", 
            font=("Arial", 14), 
            bg="#f0f2f5", 
            fg="#555"
        )
        prompt_label.grid(row=0, column=0, columnspan=2, pady=(0, 40))

        # --- 4. Role Selection Buttons (The "Icons") ---
        
        # PG Owner Button
        self.create_role_card(
            parent=selection_container,
            icon_text="🏠",  # Replace this with an image later
            role_name="PG Owner",
            description="Tenant management, Rent tracking & Manage maintenance requests",
            col=0,
            command=self.show_owner_login
        )

        # PG Tenant Button
        self.create_role_card(
            parent=selection_container,
            icon_text="👤",  # Replace this with an image later
            role_name="PG Tenant",
            description="Add payment details & add complaints",
            col=1,
            command=self.show_tenant_login
        )

        # Footer
        footer_label = tk.Label(self.root, text="© 2025 PG Connect Systems", bg="#f0f2f5", fg="#aaa")
        footer_label.pack(side=tk.BOTTOM, pady=10)

    def init_db(self):
        """Initializes the SQLite database connection."""
        try:
            self.conn = sqlite3.connect("pg_management.db")
            self.cursor = self.conn.cursor()
            # Example: Create Users table if not exists
            self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS tenants (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                phone TEXT,
                room_no TEXT UNIQUE,
                password TEXT UNIQUE,
                rent_amount INTEGER DEFAULT 0
            )
            ''')    
            self.cursor.execute('''
                CREATE TABLE IF NOT EXISTS rent_payments (
                    rent_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    tenant_id INTEGER,
                    tenant_name TEXT,
                    month_year TEXT,
                    amount TEXT,
                    status TEXT DEFAULT 'Pending',
                    transaction_ref TEXT,
                    FOREIGN KEY(tenant_id) REFERENCES tenants(id)
                )
            ''')

            self.cursor.execute('''
                CREATE TABLE IF NOT EXISTS complaints (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    tenant_id INTEGER,
                    tenant_name TEXT,
                    description TEXT,
                    status TEXT DEFAULT 'Not Resolved',
                    date_raised TEXT,
                    FOREIGN KEY(tenant_id) REFERENCES tenants(id)
                )
            ''')
                    
            self.conn.commit()
            print("Database connected successfully.")
        except Exception as e:
            messagebox.showerror("Database Error", f"Could not connect to database: {e}")


    def show_landing_page(self):
        self.clear_window() # Clear previous screen (like login)
        self.root.configure(bg="#f0f2f5")

        # Header Section
        header_frame = tk.Frame(self.root, bg="#2c3e50", height=100)
        header_frame.pack(fill=tk.X)
        
        title_label = tk.Label(
            header_frame, 
            text="Welcome to PG Connect", 
            font=("Helvetica", 24, "bold"), 
            bg="#2c3e50", fg="white"
        )
        title_label.pack(pady=30)

        # Main Content
        self.main_frame = tk.Frame(self.root, bg="#f0f2f5")
        self.main_frame.pack(expand=True, fill=tk.BOTH)

        selection_container = tk.Frame(self.main_frame, bg="#f0f2f5")
        selection_container.place(relx=0.5, rely=0.5, anchor=tk.CENTER)

        prompt_label = tk.Label(
            selection_container, 
            text="Please select your role to continue:", 
            font=("Arial", 14), bg="#f0f2f5", fg="#555"
        )
        prompt_label.grid(row=0, column=0, columnspan=2, pady=(0, 40))

        # PG Owner Button
        self.create_role_card(
            parent=selection_container,
            icon_text="🏠", 
            role_name="PG Owner",
            description="Tenant management, Rent tracking",
            col=0,
            command=self.show_owner_login
        )

        # PG Tenant Button
        self.create_role_card(
            parent=selection_container,
            icon_text="👤", 
            role_name="PG Tenant",
            description="Add payment details & complaints",
            col=1,
            command=self.show_tenant_login
        )

        # Footer
        footer_label = tk.Label(self.root, text="© 2025 PG Connect Systems", bg="#f0f2f5", fg="#aaa")
        footer_label.pack(side=tk.BOTTOM, pady=10)

    def create_role_card(self, parent, icon_text, role_name, description, col, command):
        """Creates a styled card-like button for the role selection."""
        
        # Card Frame (acts as the button background)
        card = tk.Frame(parent, bg="white", bd=1, relief=tk.RAISED, width=250, height=300)
        card.grid(row=1, column=col, padx=20, pady=10)
        card.pack_propagate(False) # Prevent frame from shrinking to fit content

        # Make the whole card clickable
        card.bind("<Button-1>", lambda e: command())

        # Icon (Large Text or Image)
        # To use real images, replace this Label with the Image code provided below
        icon_lbl = tk.Label(card, text=icon_text, font=("Segoe UI Emoji", 60), bg="white", fg="#3498db")
        icon_lbl.pack(pady=(40, 10))
        icon_lbl.bind("<Button-1>", lambda e: command())

        # Role Title
        title_lbl = tk.Label(card, text=role_name, font=("Arial", 16, "bold"), bg="white", fg="#333")
        title_lbl.pack(pady=5)
        title_lbl.bind("<Button-1>", lambda e: command())

        # Description
        desc_lbl = tk.Label(card, text=description, font=("Arial", 10), bg="white", fg="#777")
        desc_lbl.pack(pady=5)
        desc_lbl.bind("<Button-1>", lambda e: command())
        
        # Button (Visual cue)
        btn = ttk.Button(card, text="Login", command=command)
        btn.pack(side=tk.BOTTOM, pady=30)

    # ==========================
    # PAGE 2: LOGIN SCREEN
    # ==========================
    def show_owner_login(self):
        self.clear_window()
        self.root.configure(bg="#2c3e50") # Dark background for login

        # Login Frame
        login_frame = tk.Frame(self.root, bg="white", width=400, height=500)
        login_frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER)
        login_frame.pack_propagate(False)

        # Back Button
        tk.Button(self.root, text="← Back", command=self.show_landing_page, 
                  bg="#2c3e50", fg="white", bd=0, font=("Arial", 12)).place(x=20, y=20)

        # Login Content
        tk.Label(login_frame, text="Owner Login", font=("Arial", 22, "bold"), bg="white", fg="#333").pack(pady=(50, 30))

        # Username
        tk.Label(login_frame, text="Username", font=("Arial", 10, "bold"), bg="white", fg="#555").pack(anchor="w", padx=40)
        self.entry_user = ttk.Entry(login_frame, font=("Arial", 12))
        self.entry_user.pack(fill="x", padx=40, pady=(5, 20))

        # Password
        tk.Label(login_frame, text="Password", font=("Arial", 10, "bold"), bg="white", fg="#555").pack(anchor="w", padx=40)
        self.entry_pass = ttk.Entry(login_frame, font=("Arial", 12), show="*")
        self.entry_pass.pack(fill="x", padx=40, pady=(5, 30))

        # Login Button
        btn_login = tk.Button(login_frame, text="LOGIN", font=("Arial", 12, "bold"), 
                              bg="#3498db", fg="white", cursor="hand2", command=self.validate_login)
        btn_login.pack(fill="x", padx=40, pady=10)

    def validate_login(self):
        """Checks the hardcoded credentials"""
        username = self.entry_user.get()
        password = self.entry_pass.get()

        # HARDCODED CHECK
        if username == "owner123" and password == "572":
            self.show_dashboard()
        else:
            messagebox.showerror("Login Failed", "Invalid Username or Password")

    # ==========================
    # PAGE 3: DASHBOARD
    # ==========================
    def show_dashboard(self):
        self.clear_window()
        self.root.configure(bg="white")

        # Sidebar
        sidebar = tk.Frame(self.root, bg="#2c3e50", width=200)
        sidebar.pack(side=tk.LEFT, fill=tk.Y)
        
        tk.Label(sidebar, text="PG Owner\nDashboard", font=("Arial", 16, "bold"), bg="#2c3e50", fg="white").pack(pady=30)
        
        # Sidebar Menu Items
        # Define menu items and their corresponding functions
        menu_data = [
            ("Add Tenants", self.load_add_tenant_form),
            ("View Tenant details", self.load_view_tenants), # Assuming you have this from previous steps
            ("Track Rent Payments", self.load_track_rent),
            ("View Complaints", self.load_view_complaints)
        ]

        # Loop through the data to create buttons with commands
        for text, func in menu_data:
            tk.Button(sidebar, text=text, bg="#2c3e50", fg="white", bd=0, 
                      font=("Arial", 12), anchor="w", padx=20, 
                      command=func).pack(fill=tk.X, pady=5)
        # Logout Button
        tk.Button(sidebar, text="Logout", bg="#c0392b", fg="white", bd=0, 
                  font=("Arial", 12, "bold"), command=self.show_landing_page).pack(side=tk.BOTTOM, fill=tk.X, pady=20)

        # Main Content Area
        content = tk.Frame(self.root, bg="#ecf0f1")
        content.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

        # Welcome Message
        tk.Label(content, text="Welcome back, Owner!", font=("Arial", 28), bg="#ecf0f1", fg="#333").pack(pady=50)
        
        # Stats Cards
        stats_frame = tk.Frame(content, bg="#ecf0f1")
        stats_frame.pack(pady=20)

        try:
            # Count rows in the tenants table
            self.cursor.execute("SELECT COUNT(*) FROM tenants")
            total_tenants = self.cursor.fetchone()[0]
        except Exception:
            total_tenants = 0
            
        # Calculate Rooms Available (Total Capacity 15 - Occupied)
        total_capacity = 15
        rooms_available = total_capacity - total_tenants

        # --- 3. Update Cards with Variables ---
        # Convert numbers to strings for the display
        self.create_stat_card(stats_frame, "Total Tenants", str(total_tenants))
        self.create_stat_card(stats_frame, "Rooms Available", str(rooms_available))

        # --- Main Content Area (THE FIX IS HERE) ---
        # We use 'self.content_frame' so other functions can access it
        self.content_frame = tk.Frame(self.root, bg="#ecf0f1")
        self.content_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

        # Load default view (e.g., stats)
        self.load_dashboard_home()

    def create_stat_card(self, parent, title, value):
        frame = tk.Frame(parent, bg="white", width=150, height=100, bd=1, relief=tk.RIDGE)
        frame.pack(side=tk.LEFT, padx=20)
        frame.pack_propagate(False)
        tk.Label(frame, text=title, bg="white", fg="#7f8c8d").pack(pady=(20, 5))
        tk.Label(frame, text=value, bg="white", font=("Arial", 20, "bold"), fg="#2c3e50").pack()
        

    def load_add_tenant_form(self):
        """Form to Add a New Tenant with Room Check and Auto-Password"""
        # Clear previous content
        for widget in self.content_frame.winfo_children(): 
            widget.destroy()

        tk.Label(self.content_frame, text="Add New Tenant", font=("Arial", 24), bg="#ecf0f1").pack(pady=30)

        form_frame = tk.Frame(self.content_frame, bg="white", padx=40, pady=40)
        form_frame.pack()

        # --- Input Fields ---
        
        # Tenant Name
        tk.Label(form_frame, text="Tenant Name", bg="white").grid(row=0, column=0, sticky="w", pady=10)
        name_entry = ttk.Entry(form_frame, width=30)
        name_entry.grid(row=0, column=1, pady=10)

        # Contact No
        tk.Label(form_frame, text="Contact No", bg="white").grid(row=1, column=0, sticky="w", pady=10)
        phone_entry = ttk.Entry(form_frame, width=30)
        phone_entry.grid(row=1, column=1, pady=10)

        # Room Selection (Dropdown 1-15)
        tk.Label(form_frame, text="Select Room (1-15)", bg="white").grid(row=2, column=0, sticky="w", pady=10)
        
        # Logic: Find vacant rooms
        # 1. Get list of occupied rooms from DB
        try:
            self.cursor.execute("SELECT room_no FROM tenants")
            occupied_rooms = [row[0] for row in self.cursor.fetchall()]
        except sqlite3.OperationalError:
            occupied_rooms = [] # Handle case where table might be empty/missing

        # 2. Calculate available rooms
        all_rooms = [str(i) for i in range(1, 16)] # Strings "1" to "15"
        available_rooms = [r for r in all_rooms if r not in occupied_rooms]

        room_combo = ttk.Combobox(form_frame, values=available_rooms, state="readonly", width=28)
        room_combo.grid(row=2, column=1, pady=10)

        # Handle Full Capacity
        if not available_rooms:
            room_combo.set("No Rooms Available")
            room_combo.config(state="disabled")

        # --- Helper: Password Generator ---
        def generate_unique_password():
            while True:
                # Generate 6 digit number
                pwd = ''.join(random.choices(string.digits, k=6))
                # Ensure it is unique in DB
                self.cursor.execute("SELECT count(*) FROM tenants WHERE password=?", (pwd,))
                if self.cursor.fetchone()[0] == 0:
                    return pwd

        # --- Submit Logic ---
        def submit_tenant():
            name = name_entry.get()
            phone = phone_entry.get()
            room = room_combo.get()

            # Validation
            if not name or not phone:
                messagebox.showerror("Error", "Name and Contact Number are required.")
                return
            
            if not room or room == "No Rooms Available":
                messagebox.showerror("Error", "Please select a valid room.")
                return

            try:
                # Generate Password
                auto_password = generate_unique_password()

                # Insert into DB
                # Note: We do not insert 'id' manually, SQLite handles it
                self.cursor.execute('''
                    INSERT INTO tenants (name, phone, room_no, password) 
                    VALUES (?, ?, ?, ?)
                ''', (name, phone, room, auto_password))
                
                self.conn.commit()

                # Show Success Message with the generated password
                messagebox.showinfo(
                    "Success", 
                    f"Tenant Added Successfully!\n\n"
                    f"Room Assigned: {room}\n"
                    f"Generated Password: {auto_password}"
                )
                
                # Redirect to View List
                self.load_view_tenants() 

            except Exception as e:
                messagebox.showerror("Database Error", f"Could not add tenant: {e}")

        # Submit Button
        submit_btn = tk.Button(form_frame, text="Generate Password & Save", bg="#27ae60", fg="white", 
                               font=("Arial", 11, "bold"), command=submit_tenant)
        submit_btn.grid(row=3, column=0, columnspan=2, pady=30, sticky="we")

        # Disable submit if full
        if not available_rooms:
            submit_btn.config(state="disabled", bg="#95a5a6", text="No Vacancy")


    def load_view_tenants(self):
        """Displays all tenants in a tabular format"""
        
        # 1. Clear previous content in the content frame
        for widget in self.content_frame.winfo_children(): 
            widget.destroy()

        # 2. Page Title
        tk.Label(self.content_frame, text="All Tenant Details", font=("Arial", 24), bg="#ecf0f1", fg="#2c3e50").pack(pady=20)

        # 3. Create a Frame to hold the Table and Scrollbar
        table_frame = tk.Frame(self.content_frame)
        table_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)

        # 4. Define Columns
        columns = ("id", "name", "room", "phone", "password")
        
        # 5. Create Treeview (The Table)
        tree = ttk.Treeview(table_frame, columns=columns, show="headings", selectmode="browse")
        
        # Define Headings
        tree.heading("id", text="ID")
        tree.heading("name", text="Tenant Name")
        tree.heading("room", text="Room No")
        tree.heading("phone", text="Phone")
        tree.heading("password", text="Login Password")

        # Define Column Widths & Alignment
        tree.column("id", width=50, anchor=tk.CENTER)
        tree.column("name", width=200, anchor=tk.W)
        tree.column("room", width=100, anchor=tk.CENTER)
        tree.column("phone", width=150, anchor=tk.CENTER)
        tree.column("password", width=150, anchor=tk.CENTER)

        # 6. Add Scrollbar
        scrollbar = ttk.Scrollbar(table_frame, orient=tk.VERTICAL, command=tree.yview)
        tree.configure(yscrollcommand=scrollbar.set)
        
        # Pack Scrollbar and Tree
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        # 7. Fetch Data from SQLite
        try:
            # We select specific columns to match the treeview order
            # casting room_no to integer for proper sorting (so room 2 comes before room 10)
            self.cursor.execute("SELECT id, name, room_no, phone, password FROM tenants ORDER BY CAST(room_no as INTEGER) ASC")
            rows = self.cursor.fetchall()

            if not rows:
                # If no data found
                messagebox.showinfo("Info", "No tenants found in the database.")
            
            # Insert rows into table
            for row in rows:
                tree.insert("", tk.END, values=row)

        except Exception as e:
            messagebox.showerror("Database Error", f"Error fetching data: {e}")


    def load_dashboard_home(self):
        """Default Dashboard View with Stats"""
        # Clear previous content
        for widget in self.content_frame.winfo_children(): 
            widget.destroy()
        
        tk.Label(self.content_frame, text="Dashboard Overview", font=("Arial", 24), bg="#ecf0f1").pack(pady=30)
        
        stats_container = tk.Frame(self.content_frame, bg="#ecf0f1")
        stats_container.pack(pady=20)
        
        # Fetch real count from DB
        try:
            self.cursor.execute("SELECT COUNT(*) FROM tenants")
            count = self.cursor.fetchone()[0]
        except:
            count = 0

        self.create_stat_card(stats_container, "Total Tenants", str(count))
        # Add more stats if needed
        
    # ==========================
    # 4. TENANT LOGIN SECTION
    # ==========================

    def show_tenant_login(self):
        """Displays the Tenant Login Screen"""
        self.clear_window()
        self.root.configure(bg="#2c3e50") 

        # Back Button
        tk.Button(self.root, text="← Back", command=self.show_landing_page, 
                  bg="#2c3e50", fg="white", bd=0, font=("Arial", 12)).place(x=20, y=20)

        # Login Frame
        login_frame = tk.Frame(self.root, bg="white", width=400, height=450)
        login_frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER)
        login_frame.pack_propagate(False)

        tk.Label(login_frame, text="Tenant Login", font=("Arial", 22, "bold"), bg="white", fg="#333").pack(pady=(40, 30))

        # Tenant Name
        tk.Label(login_frame, text="Tenant Name", font=("Arial", 10, "bold"), bg="white", fg="#555").pack(anchor="w", padx=40)
        self.entry_tenant_user = ttk.Entry(login_frame, font=("Arial", 12))
        self.entry_tenant_user.pack(fill="x", padx=40, pady=5)

        # Password
        tk.Label(login_frame, text="Password (6-digit code)", font=("Arial", 10, "bold"), bg="white", fg="#555").pack(anchor="w", padx=40, pady=(15, 0))
        self.entry_tenant_pass = ttk.Entry(login_frame, font=("Arial", 12), show="*")
        self.entry_tenant_pass.pack(fill="x", padx=40, pady=5)

        # Login Button
        tk.Button(login_frame, text="LOGIN", font=("Arial", 12, "bold"), bg="#27ae60", fg="white", 
                  command=self.validate_tenant_login).pack(fill="x", padx=40, pady=30)

    def validate_tenant_login(self):
        """Validates tenant credentials from database"""
        name = self.entry_tenant_user.get()
        password = self.entry_tenant_pass.get()

        if not name or not password:
            messagebox.showerror("Error", "Please enter both Name and Password")
            return

        try:
            # Query DB for matching name and password
            self.cursor.execute("SELECT * FROM tenants WHERE name=? AND password=?", (name, password))
            tenant = self.cursor.fetchone()

            if tenant:
                # Store logged-in tenant info (id, name, etc.) for later use
                self.current_tenant = tenant 
                self.show_tenant_dashboard()
            else:
                messagebox.showerror("Login Failed", "Invalid Name or Password")

        except Exception as e:
            messagebox.showerror("Database Error", str(e))

    # ==========================
    # 5. TENANT DASHBOARD
    # ==========================

    
    def show_tenant_dashboard(self):
        """Displays the Tenant Dashboard"""
        self.clear_window()
        self.root.configure(bg="white")

        # --- Sidebar ---
        sidebar = tk.Frame(self.root, bg="#27ae60", width=220) # Green sidebar for tenants
        sidebar.pack(side=tk.LEFT, fill=tk.Y)
        sidebar.pack_propagate(False)
        
        # Title
        tk.Label(sidebar, text="Tenant Portal", font=("Arial", 18, "bold"), bg="#27ae60", fg="white").pack(pady=40)
        
        # Display Tenant Name
        tenant_name = self.current_tenant[1] # Index 1 is name
        tk.Label(sidebar, text=f"Hi, {tenant_name}", font=("Arial", 14), bg="#27ae60", fg="white").pack(pady=(0, 20))

        # Logout
        tk.Button(sidebar, text="Logout", bg="#c0392b", fg="white", bd=0, 
                  font=("Arial", 12, "bold"), command=self.show_landing_page).pack(side=tk.BOTTOM, fill=tk.X, pady=20)

        # --- Main Content Area (CORRECTED HERE) ---
        # Changed 'content' to 'self.content_frame'
        self.content_frame = tk.Frame(self.root, bg="#f0f2f5")
        self.content_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

        # Use self.content_frame as the parent for widgets below
        tk.Label(self.content_frame, text="Dashboard", font=("Arial", 24, "bold"), bg="#f0f2f5", fg="#333").pack(pady=40)

        # Button Container
        btn_frame = tk.Frame(self.content_frame, bg="#f0f2f5")
        btn_frame.pack(pady=20)

        # Button 1: Add Rent Payment
        self.create_dashboard_btn(btn_frame, "💳 Add Rent Payment Details", 
                                  self.load_add_rent_payment)

        # Button 2: Add Complaint
        self.create_dashboard_btn(btn_frame, "⚠️ Add Complaint", 
                                  self.load_add_complaint_form)
        
    def load_add_rent_payment(self):
        """Form for Tenant to add payment details (Dynamic Month/Year)"""
        # Clear main content
        for widget in self.content_frame.winfo_children(): widget.destroy()

        tk.Label(self.content_frame, text="Add Rent Payment", font=("Arial", 24), bg="#f0f2f5").pack(pady=30)
        
        form_frame = tk.Frame(self.content_frame, bg="white", padx=40, pady=40)
        form_frame.pack()

        # --- Dynamic Date Selection ---
        tk.Label(form_frame, text="Select Month & Year", bg="white").grid(row=0, column=0, sticky="w", pady=10)
        
        date_frame = tk.Frame(form_frame, bg="white")
        date_frame.grid(row=0, column=1, pady=10, sticky="w")

        # Month Dropdown
        months_list = ["January", "February", "March", "April", "May", "June", 
                       "July", "August", "September", "October", "November", "December"]
        month_combo = ttk.Combobox(date_frame, values=months_list, state="readonly", width=12)
        month_combo.pack(side=tk.LEFT, padx=(0, 5))
        month_combo.current(0) # Default to Jan

        # Year Spinbox (e.g., 2020 to 2030)
        year_spin = ttk.Spinbox(date_frame, from_=2020, to=2030, width=8)
        year_spin.pack(side=tk.LEFT)
        year_spin.set(2025) # Default year

        # Amount
        tk.Label(form_frame, text="Amount Paid", bg="white").grid(row=1, column=0, sticky="w", pady=10)
        amount_entry = ttk.Entry(form_frame, width=30)
        amount_entry.grid(row=1, column=1, pady=10)

        # Transaction Ref
        tk.Label(form_frame, text="Transaction ID / Ref No", bg="white").grid(row=2, column=0, sticky="w", pady=10)
        ref_entry = ttk.Entry(form_frame, width=30)
        ref_entry.grid(row=2, column=1, pady=10)

        def submit_payment():
            # Combine Month and Year into one string (e.g., "January 2025")
            selected_month_year = f"{month_combo.get()} {year_spin.get()}"
            amount = amount_entry.get()
            ref_no = ref_entry.get()
            
            if not amount or not ref_no:
                messagebox.showerror("Error", "All fields are required")
                return

            try:
                # Check if entry exists for this month/year
                self.cursor.execute("SELECT * FROM rent_payments WHERE tenant_id=? AND month_year=?", 
                                    (self.current_tenant[0], selected_month_year))
                existing = self.cursor.fetchone()

                if existing:
                    # Update existing record
                    self.cursor.execute('''
                        UPDATE rent_payments 
                        SET status='Paid', amount=?, transaction_ref=?
                        WHERE tenant_id=? AND month_year=?
                    ''', (amount, ref_no, self.current_tenant[0], selected_month_year))
                else:
                    # Insert new record
                    self.cursor.execute('''
                        INSERT INTO rent_payments (tenant_id, tenant_name, month_year, amount, status, transaction_ref)
                        VALUES (?, ?, ?, ?, 'Paid', ?)
                    ''', (self.current_tenant[0], self.current_tenant[1], selected_month_year, amount, ref_no))
                
                self.conn.commit()
                messagebox.showinfo("Success", f"Payment for {selected_month_year} Submitted!")
                self.show_tenant_dashboard()

            except Exception as e:
                messagebox.showerror("Error", str(e))

        tk.Button(form_frame, text="Submit Payment", bg="#27ae60", fg="white", 
                  font=("Arial", 11, "bold"), command=submit_payment).grid(row=3, column=0, columnspan=2, pady=30, sticky="we")

    def load_track_rent(self):
        """Owner View: Track payments with Dynamic Month/Year Filter"""
        
        for widget in self.content_frame.winfo_children(): widget.destroy()

        # --- Header ---
        tk.Label(self.content_frame, text="Monthly Rent Tracker", font=("Arial", 24), bg="#ecf0f1").pack(pady=20)

        # --- Filter Section ---
        filter_frame = tk.Frame(self.content_frame, bg="#ecf0f1")
        filter_frame.pack(fill=tk.X, padx=20)

        # 1. Date Filter (Month + Year)
        tk.Label(filter_frame, text="Select Date:", bg="#ecf0f1", font=("Arial", 12)).pack(side=tk.LEFT, padx=10)
        
        months_list = ["January", "February", "March", "April", "May", "June", 
                       "July", "August", "September", "October", "November", "December"]
        
        month_combo = ttk.Combobox(filter_frame, values=months_list, state="readonly", width=10)
        month_combo.pack(side=tk.LEFT, padx=5)
        month_combo.current(0) # Default Jan

        year_spin = ttk.Spinbox(filter_frame, from_=2020, to=2030, width=6)
        year_spin.pack(side=tk.LEFT, padx=5)
        year_spin.set(2025) # Default 2025

        # 2. Status Filter
        tk.Label(filter_frame, text="Status:", bg="#ecf0f1", font=("Arial", 12)).pack(side=tk.LEFT, padx=(30, 10))
        status_var = tk.StringVar(value="All")
        status_combo = ttk.Combobox(filter_frame, textvariable=status_var, values=["All", "Paid", "Pending"], state="readonly", width=12)
        status_combo.pack(side=tk.LEFT, padx=5)

        # Apply Button (Since we have two date inputs, a button is better than auto-trigger)
        

        # --- Treeview (Table) ---
        tree_frame = tk.Frame(self.content_frame)
        tree_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        cols = ("Name", "Room", "Status", "Amount", "Ref No", "Action")
        tree = ttk.Treeview(tree_frame, columns=cols, show="headings", height=15)
        
        tree.heading("Name", text="Tenant Name")
        tree.heading("Room", text="Room No")
        tree.heading("Status", text="Status")
        tree.heading("Amount", text="Amount")
        tree.heading("Ref No", text="Ref No")
        tree.heading("Action", text="Details")

        tree.column("Name", width=150)
        tree.column("Room", width=80, anchor=tk.CENTER)
        tree.column("Status", width=100, anchor=tk.CENTER)
        tree.column("Amount", width=100, anchor=tk.CENTER)
        tree.column("Ref No", width=120)
        tree.column("Action", width=80, anchor=tk.CENTER)

        scrollbar = ttk.Scrollbar(tree_frame, orient=tk.VERTICAL, command=tree.yview)
        tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        tree.tag_configure("paid", foreground="green")
        tree.tag_configure("pending", foreground="red")

        # --- Main Logic ---
        def load_data(event=None):
            for item in tree.get_children(): tree.delete(item)

            # Combine Inputs
            current_month_year = f"{month_combo.get()} {year_spin.get()}"
            selected_status = status_var.get()

            # A. Get All Tenants
            try:
                self.cursor.execute("SELECT id, name, room_no, rent_amount FROM tenants ORDER BY CAST(room_no as INTEGER) ASC")
                all_tenants = self.cursor.fetchall()
            except:
                all_tenants = []

            # B. Get Payments for specific Month/Year
            self.cursor.execute("SELECT tenant_id, amount, transaction_ref FROM rent_payments WHERE month_year=?", (current_month_year,))
            payment_map = {row[0]: (row[1], row[2]) for row in self.cursor.fetchall()}

            # C. Combine
            for tenant in all_tenants:
                t_id, t_name, t_room, t_rent = tenant
                
                if t_id in payment_map:
                    status = "Paid"
                    amount = payment_map[t_id][0]
                    ref = payment_map[t_id][1]
                    action = "🔍 View"
                    tag = "paid"
                else:
                    status = "Pending"
                    amount = t_rent if t_rent else "0"
                    ref = "-"
                    action = "-"
                    tag = "pending"

                if selected_status == "All" or selected_status == status:
                    tree.insert("", tk.END, values=(t_name, t_room, status, amount, ref, action), tags=(tag,))

        # Add Filter Button
        tk.Button(filter_frame, text="Apply Filter", command=load_data, bg="#3498db", fg="white").pack(side=tk.LEFT, padx=20)
        
        # Also bind dropdowns for convenience
        status_combo.bind("<<ComboboxSelected>>", load_data)

        # Initial Load
        load_data()

        # Click Event
        def on_click(event):
            item_id = tree.identify_row(event.y)
            if not item_id: return
            if tree.identify_column(event.x) == '#6':
                vals = tree.item(item_id)['values']
                if vals[2] == "Paid":
                    messagebox.showinfo("Transaction Details", 
                                      f"Tenant: {vals[0]}\nAmount: {vals[3]}\nRef No: {vals[4]}\nDate: {month_combo.get()} {year_spin.get()}")
                else:
                    messagebox.showinfo("Info", "Rent is Pending.")

        tree.bind("<Button-1>", on_click)

    
    def load_add_complaint_form(self):
        """Form for Tenant to raise a new complaint"""
        # Clear main content
        for widget in self.content_frame.winfo_children(): widget.destroy()

        tk.Label(self.content_frame, text="Raise a Complaint", font=("Arial", 24), bg="#f0f2f5").pack(pady=30)
        
        form_frame = tk.Frame(self.content_frame, bg="white", padx=40, pady=40)
        form_frame.pack()

        # Description Label
        tk.Label(form_frame, text="Describe your issue:", bg="white", font=("Arial", 12)).pack(anchor="w", pady=(0, 10))

        # Text Area for Description
        desc_text = tk.Text(form_frame, height=8, width=50, font=("Arial", 11))
        desc_text.pack(pady=5)

        def submit_complaint():
            description = desc_text.get("1.0", tk.END).strip()
            
            if not description:
                messagebox.showerror("Error", "Please enter a description.")
                return

            try:
                # Get current date
                current_date = datetime.date.today().strftime("%Y-%m-%d")

                # Insert into DB
                self.cursor.execute('''
                    INSERT INTO complaints (tenant_id, tenant_name, description, status, date_raised)
                    VALUES (?, ?, ?, 'Not Resolved', ?)
                ''', (self.current_tenant[0], self.current_tenant[1], description, current_date))
                
                self.conn.commit()
                messagebox.showinfo("Success", "Complaint Registered Successfully!\nID generated.")
                self.show_tenant_dashboard()

            except Exception as e:
                messagebox.showerror("Error", str(e))

        # Submit Button
        tk.Button(form_frame, text="Submit Complaint", bg="#c0392b", fg="white", 
                  font=("Arial", 11, "bold"), command=submit_complaint).pack(pady=20, fill=tk.X)
        
    def load_view_complaints(self):
        """Owner View: List of complaints with option to Resolve"""
        for widget in self.content_frame.winfo_children(): widget.destroy()

        # --- Header ---
        tk.Label(self.content_frame, text="Complaint Management", font=("Arial", 24), bg="#ecf0f1").pack(pady=20)

        # --- Filter ---
        filter_frame = tk.Frame(self.content_frame, bg="#ecf0f1")
        filter_frame.pack(fill=tk.X, padx=20)

        tk.Label(filter_frame, text="Filter Status:", bg="#ecf0f1", font=("Arial", 12)).pack(side=tk.LEFT)
        status_var = tk.StringVar(value="Not Resolved") # Default to showing open issues
        status_combo = ttk.Combobox(filter_frame, textvariable=status_var, values=["All", "Resolved", "Not Resolved"], state="readonly")
        status_combo.pack(side=tk.LEFT, padx=10)

        # --- Treeview Table ---
        tree_frame = tk.Frame(self.content_frame)
        tree_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)

        cols = ("ID", "Tenant", "Date", "Description", "Status", "Action")
        tree = ttk.Treeview(tree_frame, columns=cols, show="headings", height=15)

        tree.heading("ID", text="ID")
        tree.heading("Tenant", text="Tenant Name")
        tree.heading("Date", text="Date Raised")
        tree.heading("Description", text="Issue Description")
        tree.heading("Status", text="Status")
        tree.heading("Action", text="Action")

        tree.column("ID", width=50, anchor=tk.CENTER)
        tree.column("Tenant", width=150)
        tree.column("Date", width=100)
        tree.column("Description", width=300)
        tree.column("Status", width=100, anchor=tk.CENTER)
        tree.column("Action", width=120, anchor=tk.CENTER)

        scrollbar = ttk.Scrollbar(tree_frame, orient=tk.VERTICAL, command=tree.yview)
        tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        # Color Tags
        tree.tag_configure("resolved", foreground="green")
        tree.tag_configure("not_resolved", foreground="red")

        # --- Logic to Load Data ---
        def load_data(event=None):
            for item in tree.get_children(): tree.delete(item)
            
            filter_val = status_var.get()
            
            # Build Query
            query = "SELECT id, tenant_name, date_raised, description, status FROM complaints"
            params = []
            
            if filter_val != "All":
                query += " WHERE status=?"
                params.append(filter_val)
            
            self.cursor.execute(query, params)
            rows = self.cursor.fetchall()

            for row in rows:
                c_id, name, date, desc, status = row
                
                # Determine Action Button Text and Color Tag
                if status == "Not Resolved":
                    action_text = "✅ Mark Resolved"
                    tag = "not_resolved"
                else:
                    action_text = "-"
                    tag = "resolved"

                tree.insert("", tk.END, values=(c_id, name, date, desc, status, action_text), tags=(tag,))

        # Bind Filter
        status_combo.bind("<<ComboboxSelected>>", load_data)
        
        # Initial Load
        load_data()

        # --- Click Action (Resolve) ---
        def on_action_click(event):
            item_id = tree.identify_row(event.y)
            if not item_id: return
            
            column = tree.identify_column(event.x)
            
            # If clicked on "Action" column (#6)
            if column == '#6':
                values = tree.item(item_id)['values']
                complaint_id = values[0]
                current_status = values[4]

                if current_status == "Not Resolved":
                    confirm = messagebox.askyesno("Confirm", "Mark this complaint as Resolved?")
                    if confirm:
                        try:
                            self.cursor.execute("UPDATE complaints SET status='Resolved' WHERE id=?", (complaint_id,))
                            self.conn.commit()
                            load_data() # Refresh table
                            messagebox.showinfo("Success", "Complaint marked as Resolved.")
                        except Exception as e:
                            messagebox.showerror("Error", str(e))

        tree.bind("<Button-1>", on_action_click)

        
    def create_dashboard_btn(self, parent, text, command):
        """Helper to create large dashboard buttons"""
        btn = tk.Button(parent, text=text, font=("Arial", 14), bg="white", fg="#333", 
                        bd=1, relief=tk.RAISED, width=30, height=3, command=command)
        btn.pack(pady=15)


if __name__ == "__main__":
    root = tk.Tk()
    app = PGManagementSystem(root)
    root.mainloop()