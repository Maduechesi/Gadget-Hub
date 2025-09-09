import customtkinter as ctk
from tkinter import messagebox
from PIL import Image
import os
import json
import pandas as pd
from datetime import datetime

# Set appearance
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class GadgetHubApp:
    def __init__(self):
        self.root = ctk.CTk()
        self.root.title("GadgetHub")
        self.root.geometry("1200x700")

        # Create data directory if not exists
        if not os.path.exists("data"):
            os.makedirs("data")
            os.makedirs("data/orders")

        # Initialize data
        self.initialize_data()

        # Current user and cart
        self.current_user = None
        self.cart = []

        # Load images
        self.load_images()

        # Start with login screen
        self.show_login_screen()

    def initialize_data(self):
        """Initialize sample data if not exists"""
        data_path = "data/gadgethub_data.json"
        if not os.path.exists(data_path):
            data = {
                "users": [
                    {"username": "admin", "password": "admin123", "fullname": "Admin User", "role": "admin"},
                    {"username": "Goodness", "password": "1234", "fullname": "Goodness Emmanuel", "role": "user"},
                    {"username": "Grace", "password": "1234", "fullname": "Grace Adedayo", "role": "user"},
                    {"username": "Happy", "password": "1234", "fullname": "Happy Simon", "role": "user"}
                ],
                "products": [
                    {"id": 1, "name": "MacBook Pro M2", "category": "Laptop", "price": 1499.99,
                     "description": "13-inch, 8GB RAM, 256GB SSD", "stock": 15},
                    {"id": 2, "name": "iPhone 15 Pro", "category": "Phone", "price": 999.99,
                     "description": "6.1-inch Super Retina XDR display", "stock": 30},
                    {"id": 3, "name": "Samsung Galaxy Tab S8", "category": "Tablet", "price": 699.99,
                     "description": "11-inch, 8GB RAM, 128GB storage", "stock": 12},
                    {"id": 4, "name": "AirPods Pro", "category": "Accessory", "price": 249.99,
                     "description": "Active Noise Cancellation", "stock": 45},
                    {"id": 5, "name": "Dell XPS 15", "category": "Laptop", "price": 1599.99,
                     "description": "15.6-inch, 16GB RAM, 512GB SSD", "stock": 8},
                    {"id": 6, "name": "Samsung Galaxy S23", "category": "Phone", "price": 799.99,
                     "description": "6.1-inch Dynamic AMOLED 2X", "stock": 22},
                    {"id": 7, "name": "iPad Air", "category": "Tablet", "price": 599.99,
                     "description": "10.9-inch Liquid Retina display", "stock": 18},
                    {"id": 8, "name": "Sony WH-1000XM5", "category": "Accessory", "price": 399.99,
                     "description": "Industry-leading noise cancellation", "stock": 25}
                ],
                "orders": []
            }
            with open(data_path, "w") as f:
                json.dump(data, f)

    def load_images(self):
        """Load sample product images (in a real app, these would be actual image files)"""
        # Placeholder for actual image loading
        self.product_images = {
            1: ctk.CTkImage(light_image=Image.new("RGB", (200, 200), "#3498db"), size=(200, 200)),
            2: ctk.CTkImage(light_image=Image.new("RGB", (200, 200), "#e74c3c"), size=(200, 200)),
            3: ctk.CTkImage(light_image=Image.new("RGB", (200, 200), "#2ecc71"), size=(200, 200)),
            4: ctk.CTkImage(light_image=Image.new("RGB", (200, 200), "#f1c40f"), size=(200, 200)),
            5: ctk.CTkImage(light_image=Image.new("RGB", (200, 200), "#9b59b6"), size=(200, 200)),
            6: ctk.CTkImage(light_image=Image.new("RGB", (200, 200), "#1abc9c"), size=(200, 200)),
            7: ctk.CTkImage(light_image=Image.new("RGB", (200, 200), "#e67e22"), size=(200, 200)),
            8: ctk.CTkImage(light_image=Image.new("RGB", (200, 200), "#34495e"), size=(200, 200))
        }

    def show_login_screen(self):
        """Display the login screen"""
        # Clear existing widgets
        for widget in self.root.winfo_children():
            widget.destroy()

        # Main frame
        main_frame = ctk.CTkFrame(self.root)
        main_frame.pack(expand=True, fill="both", padx=50, pady=50)

        # Title
        title_label = ctk.CTkLabel(main_frame, text="GadgetHub", font=("Arial", 32, "bold"))
        title_label.pack(pady=(20, 40))

        # User selection
        user_frame = ctk.CTkFrame(main_frame)
        user_frame.pack(pady=10)

        ctk.CTkLabel(user_frame, text="Select User", font=("Arial", 14)).pack(pady=5)

        # Load users
        with open("data/gadgethub_data.json", "r") as f:
            data = json.load(f)
            users = [user["fullname"] for user in data["users"]]

        self.user_var = ctk.StringVar(value=users[0])
        user_dropdown = ctk.CTkComboBox(user_frame, values=users, variable=self.user_var)
        user_dropdown.pack(pady=5, padx=20)

        # Password entry
        password_frame = ctk.CTkFrame(main_frame)
        password_frame.pack(pady=10)

        ctk.CTkLabel(password_frame, text="Enter Password", font=("Arial", 14)).pack(pady=5)

        self.password_entry = ctk.CTkEntry(password_frame, show="*", width=200)
        self.password_entry.pack(pady=5)

        # Buttons
        button_frame = ctk.CTkFrame(main_frame)
        button_frame.pack(pady=20)

        login_btn = ctk.CTkButton(button_frame, text="Login", command=self.login)
        login_btn.pack(side="left", padx=10)

        cancel_btn = ctk.CTkButton(button_frame, text="Cancel", command=self.root.quit)
        cancel_btn.pack(side="left", padx=10)

    def login(self):
        """Handle login process"""
        selected_user = self.user_var.get()
        password = self.password_entry.get()

        with open("data/gadgethub_data.json", "r") as f:
            data = json.load(f)
            user = next((u for u in data["users"] if u["fullname"] == selected_user), None)

            if user and user["password"] == password:
                self.current_user = user
                if user["role"] == "admin":
                    self.show_admin_dashboard()
                else:
                    self.show_main_app()
            else:
                messagebox.showerror("Login Failed", "Incorrect password")

    def show_admin_dashboard(self):
        """Show the admin dashboard"""
        # Clear existing widgets
        for widget in self.root.winfo_children():
            widget.destroy()

        # Create main container
        self.main_container = ctk.CTkFrame(self.root)
        self.main_container.pack(expand=True, fill="both", padx=10, pady=10)

        # Header
        header_frame = ctk.CTkFrame(self.main_container, height=60)
        header_frame.pack(fill="x", pady=5)

        # Logo and title
        logo_label = ctk.CTkLabel(header_frame, text="GadgetHub Admin", font=("Arial", 24, "bold"))
        logo_label.pack(side="left", padx=20)

        # User info and navigation
        user_frame = ctk.CTkFrame(header_frame)
        user_frame.pack(side="right", padx=20)

        ctk.CTkLabel(user_frame, text=f"Welcome, {self.current_user['fullname']}").pack(side="left", padx=10)

        # Theme toggle
        theme_btn = ctk.CTkButton(user_frame, text="☀️/🌙", width=40, command=self.toggle_theme)
        theme_btn.pack(side="left", padx=5)

        dashboard_btn = ctk.CTkButton(user_frame, text="Dashboard", command=self.show_admin_dashboard)
        dashboard_btn.pack(side="left", padx=5)

        inventory_btn = ctk.CTkButton(user_frame, text="Inventory", command=self.show_inventory_management)
        inventory_btn.pack(side="left", padx=5)

        orders_btn = ctk.CTkButton(user_frame, text="Order History", command=self.show_order_history)
        orders_btn.pack(side="left", padx=5)

        logout_btn = ctk.CTkButton(user_frame, text="Logout", command=self.show_login_screen,
                                   width=80, fg_color="red", hover_color="dark red")
        logout_btn.pack(side="left", padx=5)

        # Main content area - Admin Dashboard
        content_frame = ctk.CTkFrame(self.main_container)
        content_frame.pack(expand=True, fill="both", pady=10)

        # Dashboard widgets
        ctk.CTkLabel(content_frame, text="Admin Dashboard", font=("Arial", 20, "bold")).pack(pady=20)

        # Stats frame
        stats_frame = ctk.CTkFrame(content_frame)
        stats_frame.pack(pady=10, padx=20, fill="x")

        # Load stats
        with open("data/gadgethub_data.json", "r") as f:
            data = json.load(f)
            product_count = len(data["products"])
            user_count = len([u for u in data["users"] if u["role"] == "user"])
            order_count = len(data["orders"])

            # Calculate total sales
            total_sales = sum(order["total"] for order in data["orders"])

        # Stats cards
        stats_card1 = ctk.CTkFrame(stats_frame)
        stats_card1.pack(side="left", expand=True, padx=10, pady=10)
        ctk.CTkLabel(stats_card1, text="Products", font=("Arial", 14)).pack(pady=5)
        ctk.CTkLabel(stats_card1, text=str(product_count), font=("Arial", 24, "bold")).pack(pady=5)

        stats_card2 = ctk.CTkFrame(stats_frame)
        stats_card2.pack(side="left", expand=True, padx=10, pady=10)
        ctk.CTkLabel(stats_card2, text="Customers", font=("Arial", 14)).pack(pady=5)
        ctk.CTkLabel(stats_card2, text=str(user_count), font=("Arial", 24, "bold")).pack(pady=5)

        stats_card3 = ctk.CTkFrame(stats_frame)
        stats_card3.pack(side="left", expand=True, padx=10, pady=10)
        ctk.CTkLabel(stats_card3, text="Total Orders", font=("Arial", 14)).pack(pady=5)
        ctk.CTkLabel(stats_card3, text=str(order_count), font=("Arial", 24, "bold")).pack(pady=5)

        stats_card4 = ctk.CTkFrame(stats_frame)
        stats_card4.pack(side="left", expand=True, padx=10, pady=10)
        ctk.CTkLabel(stats_card4, text="Total Sales", font=("Arial", 14)).pack(pady=5)
        ctk.CTkLabel(stats_card4, text=f"₦{total_sales:,.2f}", font=("Arial", 24, "bold")).pack(pady=5)

        # Recent orders
        recent_orders_frame = ctk.CTkFrame(content_frame)
        recent_orders_frame.pack(pady=20, padx=20, fill="both", expand=True)

        ctk.CTkLabel(recent_orders_frame, text="Recent Orders", font=("Arial", 16, "bold")).pack(pady=10)

        # Create a scrollable frame for orders
        orders_scroll = ctk.CTkScrollableFrame(recent_orders_frame)
        orders_scroll.pack(fill="both", expand=True, padx=10, pady=10)

        # Display recent orders (last 5)
        recent_orders = sorted(data["orders"], key=lambda x: x["date"], reverse=True)[:5]

        if not recent_orders:
            ctk.CTkLabel(orders_scroll, text="No recent orders").pack(pady=20)
        else:
            for order in recent_orders:
                order_frame = ctk.CTkFrame(orders_scroll)
                order_frame.pack(fill="x", pady=5, padx=5)

                ctk.CTkLabel(order_frame, text=f"Order #{order['id']}", width=100, anchor="w").pack(side="left", padx=5)
                ctk.CTkLabel(order_frame, text=order["date"], width=150, anchor="w").pack(side="left", padx=5)
                ctk.CTkLabel(order_frame, text=f"₦{order['total']:.2f}", width=100, anchor="w").pack(side="left",
                                                                                                     padx=5)
                ctk.CTkLabel(order_frame, text=f"{len(order['items'])} items", width=100, anchor="w").pack(side="left",
                                                                                                           padx=5)

                view_btn = ctk.CTkButton(order_frame, text="View", width=80,
                                         command=lambda o=order: self.view_order_details(o))
                view_btn.pack(side="right", padx=5)

    def toggle_theme(self):
        """Toggle between light and dark mode"""
        current_mode = ctk.get_appearance_mode()
        new_mode = "light" if current_mode == "dark" else "dark"
        ctk.set_appearance_mode(new_mode)

    def show_inventory_management(self):
        """Show inventory management screen"""
        # Clear existing widgets
        for widget in self.root.winfo_children():
            widget.destroy()

        # Create main container
        self.main_container = ctk.CTkFrame(self.root)
        self.main_container.pack(expand=True, fill="both", padx=10, pady=10)

        # Header
        header_frame = ctk.CTkFrame(self.main_container, height=60)
        header_frame.pack(fill="x", pady=5)

        # Logo and title
        logo_label = ctk.CTkLabel(header_frame, text="Inventory Management", font=("Arial", 24, "bold"))
        logo_label.pack(side="left", padx=20)

        # Navigation buttons
        nav_frame = ctk.CTkFrame(header_frame)
        nav_frame.pack(side="right", padx=20)

        # Theme toggle
        theme_btn = ctk.CTkButton(nav_frame, text="☀️/🌙", width=40, command=self.toggle_theme)
        theme_btn.pack(side="left", padx=5)

        dashboard_btn = ctk.CTkButton(nav_frame, text="Dashboard", command=self.show_admin_dashboard)
        dashboard_btn.pack(side="left", padx=5)

        inventory_btn = ctk.CTkButton(nav_frame, text="Inventory", command=self.show_inventory_management,
                                      fg_color="green", hover_color="dark green")
        inventory_btn.pack(side="left", padx=5)

        orders_btn = ctk.CTkButton(nav_frame, text="Order History", command=self.show_order_history)
        orders_btn.pack(side="left", padx=5)

        add_product_btn = ctk.CTkButton(nav_frame, text="+ Add Product", command=self.show_add_product_form)
        add_product_btn.pack(side="left", padx=5)

        logout_btn = ctk.CTkButton(nav_frame, text="Logout", command=self.show_login_screen,
                                   width=80, fg_color="red", hover_color="dark red")
        logout_btn.pack(side="left", padx=5)

        # Main content area
        content_frame = ctk.CTkFrame(self.main_container)
        content_frame.pack(expand=True, fill="both", pady=10)

        # Search and filter
        search_frame = ctk.CTkFrame(content_frame)
        search_frame.pack(fill="x", padx=10, pady=10)

        self.inventory_search_entry = ctk.CTkEntry(search_frame, placeholder_text="Search products...")
        self.inventory_search_entry.pack(side="left", fill="x", expand=True, padx=5)

        search_btn = ctk.CTkButton(search_frame, text="Search", command=self.filter_inventory)
        search_btn.pack(side="left", padx=5)

        # Inventory table
        inventory_scroll = ctk.CTkScrollableFrame(content_frame)
        inventory_scroll.pack(fill="both", expand=True, padx=10, pady=10)

        # Table headers
        headers_frame = ctk.CTkFrame(inventory_scroll)
        headers_frame.pack(fill="x", pady=5)

        ctk.CTkLabel(headers_frame, text="ID", width=50, font=("Arial", 12, "bold")).pack(side="left")
        ctk.CTkLabel(headers_frame, text="Product Name", width=200, font=("Arial", 12, "bold")).pack(side="left")
        ctk.CTkLabel(headers_frame, text="Category", width=120, font=("Arial", 12, "bold")).pack(side="left")
        ctk.CTkLabel(headers_frame, text="Price", width=100, font=("Arial", 12, "bold")).pack(side="left")
        ctk.CTkLabel(headers_frame, text="Stock", width=80, font=("Arial", 12, "bold")).pack(side="left")
        ctk.CTkLabel(headers_frame, text="Actions", width=200, font=("Arial", 12, "bold")).pack(side="left")

        # Load inventory data
        self.load_inventory_items(inventory_scroll)

    def load_inventory_items(self, parent_frame):
        """Load inventory items into the table"""
        # Clear existing items (except headers)
        for widget in parent_frame.winfo_children()[1:]:
            widget.destroy()

        with open("data/gadgethub_data.json", "r") as f:
            data = json.load(f)
            products = data["products"]

            # Apply search filter if any
            search_term = self.inventory_search_entry.get().lower()
            if search_term:
                products = [p for p in products if search_term in p["name"].lower() or
                            search_term in p["description"].lower() or
                            search_term in p["category"].lower()]

            for product in products:
                item_frame = ctk.CTkFrame(parent_frame)
                item_frame.pack(fill="x", pady=2)

                # Product ID
                ctk.CTkLabel(item_frame, text=str(product["id"]), width=50).pack(side="left")

                # Product Name
                ctk.CTkLabel(item_frame, text=product["name"], width=200).pack(side="left")

                # Category
                ctk.CTkLabel(item_frame, text=product["category"], width=120).pack(side="left")

                # Price
                ctk.CTkLabel(item_frame, text=f"₦{product['price']:.2f}", width=100).pack(side="left")

                # Stock
                stock_color = "green" if product["stock"] > 5 else "orange" if product["stock"] > 0 else "red"
                ctk.CTkLabel(item_frame, text=str(product["stock"]), width=80, text_color=stock_color).pack(side="left")

                # Actions
                actions_frame = ctk.CTkFrame(item_frame, fg_color="transparent")
                actions_frame.pack(side="left", padx=5)

                edit_btn = ctk.CTkButton(actions_frame, text="Edit", width=60,
                                         command=lambda p=product: self.show_edit_product_form(p))
                edit_btn.pack(side="left", padx=2)

                restock_btn = ctk.CTkButton(actions_frame, text="Restock", width=80, fg_color="green",
                                            command=lambda p=product: self.show_restock_form(p))
                restock_btn.pack(side="left", padx=2)

                delete_btn = ctk.CTkButton(actions_frame, text="Delete", width=80, fg_color="red",
                                           command=lambda p=product: self.delete_product(p))
                delete_btn.pack(side="left", padx=2)

    def filter_inventory(self):
        """Filter inventory based on search term"""
        # Find the inventory scroll frame in the children
        for widget in self.main_container.winfo_children():
            if isinstance(widget, ctk.CTkFrame) and len(widget.winfo_children()) > 0:
                for child in widget.winfo_children():
                    if isinstance(child, ctk.CTkScrollableFrame):
                        self.load_inventory_items(child)
                        return

    def show_add_product_form(self):
        """Show form to add new product"""
        form_window = ctk.CTkToplevel(self.root)
        form_window.title("Add New Product")
        form_window.geometry("500x600")
        form_window.grab_set()  # Make modal
        form_window.lift()  # Bring to top

        # Form frame
        form_frame = ctk.CTkFrame(form_window)
        form_frame.pack(expand=True, fill="both", padx=20, pady=20)

        ctk.CTkLabel(form_frame, text="Add New Product", font=("Arial", 20, "bold")).pack(pady=20)

        # Form fields
        fields = [
            ("Name", "entry"),
            ("Category", "combo", ["Laptop", "Phone", "Tablet", "Accessory"]),
            ("Price", "entry"),
            ("Stock", "entry"),
            ("Description", "text")
        ]

        self.new_product_data = {}

        for field in fields:
            field_frame = ctk.CTkFrame(form_frame, fg_color="transparent")
            field_frame.pack(fill="x", pady=5)

            ctk.CTkLabel(field_frame, text=field[0] + ":").pack(side="left", padx=5)

            if field[1] == "entry":
                entry = ctk.CTkEntry(field_frame)
                entry.pack(side="right", fill="x", expand=True)
                self.new_product_data[field[0].lower()] = entry
            elif field[1] == "combo":
                combo = ctk.CTkComboBox(field_frame, values=field[2])
                combo.pack(side="right", fill="x", expand=True)
                self.new_product_data[field[0].lower()] = combo
            elif field[1] == "text":
                text = ctk.CTkTextbox(field_frame, height=100)
                text.pack(side="right", fill="x", expand=True)
                self.new_product_data[field[0].lower()] = text

        # Buttons
        button_frame = ctk.CTkFrame(form_frame, fg_color="transparent")
        button_frame.pack(pady=20)

        submit_btn = ctk.CTkButton(button_frame, text="Add Product", command=self.add_new_product)
        submit_btn.pack(side="left", padx=10)

        cancel_btn = ctk.CTkButton(button_frame, text="Cancel", command=form_window.destroy)
        cancel_btn.pack(side="left", padx=10)

    def add_new_product(self):
        """Add new product to inventory"""
        try:
            # Get next available ID
            with open("data/gadgethub_data.json", "r") as f:
                data = json.load(f)
                new_id = max(p["id"] for p in data["products"]) + 1 if data["products"] else 1

            # Get form data
            new_product = {
                "id": new_id,
                "name": self.new_product_data["name"].get(),
                "category": self.new_product_data["category"].get(),
                "price": float(self.new_product_data["price"].get()),
                "stock": int(self.new_product_data["stock"].get()),
                "description": self.new_product_data["description"].get("1.0", "end").strip()
            }

            # Add to products
            data["products"].append(new_product)

            # Save data
            with open("data/gadgethub_data.json", "w") as f:
                json.dump(data, f)

            messagebox.showinfo("Success", "Product added successfully")

            # Refresh inventory
            self.show_inventory_management()

            # Close form
            for widget in self.root.winfo_children():
                if isinstance(widget, ctk.CTkToplevel) and widget.title() == "Add New Product":
                    widget.destroy()
                    break
        except ValueError:
            messagebox.showerror("Error", "Please enter valid values for price and stock")

    def show_edit_product_form(self, product):
        """Show form to edit existing product"""
        form_window = ctk.CTkToplevel(self.root)
        form_window.title("Edit Product")
        form_window.geometry("500x600")
        form_window.grab_set()  # Make modal
        form_window.lift()  # Bring to top

        # Form frame
        form_frame = ctk.CTkFrame(form_window)
        form_frame.pack(expand=True, fill="both", padx=20, pady=20)

        ctk.CTkLabel(form_frame, text="Edit Product", font=("Arial", 20, "bold")).pack(pady=20)

        # Form fields
        fields = [
            ("Name", "entry", product["name"]),
            ("Category", "combo", ["Laptop", "Phone", "Tablet", "Accessory"], product["category"]),
            ("Price", "entry", str(product["price"])),
            ("Stock", "entry", str(product["stock"])),
            ("Description", "text", product["description"])
        ]

        self.edit_product_data = {"id": product["id"]}

        for field in fields:
            field_frame = ctk.CTkFrame(form_frame, fg_color="transparent")
            field_frame.pack(fill="x", pady=5)

            ctk.CTkLabel(field_frame, text=field[0] + ":").pack(side="left", padx=5)

            if field[1] == "entry":
                entry = ctk.CTkEntry(field_frame)
                entry.insert(0, field[2])
                entry.pack(side="right", fill="x", expand=True)
                self.edit_product_data[field[0].lower()] = entry
            elif field[1] == "combo":
                combo = ctk.CTkComboBox(field_frame, values=field[2])
                combo.set(field[3])
                combo.pack(side="right", fill="x", expand=True)
                self.edit_product_data[field[0].lower()] = combo
            elif field[1] == "text":
                text = ctk.CTkTextbox(field_frame, height=100)
                text.insert("1.0", field[2])
                text.pack(side="right", fill="x", expand=True)
                self.edit_product_data[field[0].lower()] = text

        # Buttons
        button_frame = ctk.CTkFrame(form_frame, fg_color="transparent")
        button_frame.pack(pady=20)

        submit_btn = ctk.CTkButton(button_frame, text="Save Changes", command=self.save_product_edits)
        submit_btn.pack(side="left", padx=10)

        cancel_btn = ctk.CTkButton(button_frame, text="Cancel", command=form_window.destroy)
        cancel_btn.pack(side="left", padx=10)

    def save_product_edits(self):
        """Save edited product information"""
        try:
            with open("data/gadgethub_data.json", "r") as f:
                data = json.load(f)

                # Find the product to edit
                for i, product in enumerate(data["products"]):
                    if product["id"] == self.edit_product_data["id"]:
                        # Update product data
                        data["products"][i] = {
                            "id": self.edit_product_data["id"],
                            "name": self.edit_product_data["name"].get(),
                            "category": self.edit_product_data["category"].get(),
                            "price": float(self.edit_product_data["price"].get()),
                            "stock": int(self.edit_product_data["stock"].get()),
                            "description": self.edit_product_data["description"].get("1.0", "end").strip()
                        }
                        break

                # Save data
                with open("data/gadgethub_data.json", "w") as f:
                    json.dump(data, f)

                messagebox.showinfo("Success", "Product updated successfully")

                # Refresh inventory
                self.show_inventory_management()

                # Close form
                for widget in self.root.winfo_children():
                    if isinstance(widget, ctk.CTkToplevel) and widget.title() == "Edit Product":
                        widget.destroy()
                        break
        except ValueError:
            messagebox.showerror("Error", "Please enter valid values for price and stock")

    def show_restock_form(self, product):
        """Show form to restock product"""
        form_window = ctk.CTkToplevel(self.root)
        form_window.title("Restock Product")
        form_window.geometry("300x200")
        form_window.grab_set()  # Make modal
        form_window.lift()  # Bring to top

        # Form frame
        form_frame = ctk.CTkFrame(form_window)
        form_frame.pack(expand=True, fill="both", padx=20, pady=20)

        ctk.CTkLabel(form_frame, text=f"Restock {product['name']}", font=("Arial", 16, "bold")).pack(pady=10)

        # Current stock
        ctk.CTkLabel(form_frame, text=f"Current stock: {product['stock']}").pack()

        # Quantity to add
        qty_frame = ctk.CTkFrame(form_frame, fg_color="transparent")
        qty_frame.pack(pady=10)

        ctk.CTkLabel(qty_frame, text="Quantity to add:").pack(side="left", padx=5)

        self.restock_qty = ctk.CTkEntry(qty_frame, width=80)
        self.restock_qty.pack(side="left")

        # Buttons
        button_frame = ctk.CTkFrame(form_frame, fg_color="transparent")
        button_frame.pack(pady=10)

        submit_btn = ctk.CTkButton(button_frame, text="Restock", command=lambda: self.restock_product(product))
        submit_btn.pack(side="left", padx=10)

        cancel_btn = ctk.CTkButton(button_frame, text="Cancel", command=form_window.destroy)
        cancel_btn.pack(side="left", padx=10)

    def restock_product(self, product):
        """Add stock to product inventory"""
        try:
            qty = int(self.restock_qty.get())
            if qty <= 0:
                raise ValueError

            with open("data/gadgethub_data.json", "r") as f:
                data = json.load(f)

                # Find the product to restock
                for i, p in enumerate(data["products"]):
                    if p["id"] == product["id"]:
                        data["products"][i]["stock"] += qty
                        break

                # Save data
                with open("data/gadgethub_data.json", "w") as f:
                    json.dump(data, f)

                messagebox.showinfo("Success", f"Added {qty} units to {product['name']}")

                # Refresh inventory
                self.show_inventory_management()

                # Close form
                for widget in self.root.winfo_children():
                    if isinstance(widget, ctk.CTkToplevel) and widget.title() == "Restock Product":
                        widget.destroy()
                        break
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid positive number")

    def delete_product(self, product):
        """Delete a product from inventory"""
        if not messagebox.askyesno("Confirm Delete", f"Are you sure you want to delete {product['name']}?"):
            return

        with open("data/gadgethub_data.json", "r") as f:
            data = json.load(f)

            # Remove the product
            data["products"] = [p for p in data["products"] if p["id"] != product["id"]]

            # Save data
            with open("data/gadgethub_data.json", "w") as f:
                json.dump(data, f)

            messagebox.showinfo("Success", "Product deleted successfully")

            # Refresh inventory
            self.show_inventory_management()

    def show_order_history(self):
        """Show order history screen"""
        # Clear existing widgets
        for widget in self.root.winfo_children():
            widget.destroy()

        # Create main container
        self.main_container = ctk.CTkFrame(self.root)
        self.main_container.pack(expand=True, fill="both", padx=10, pady=10)

        # Header
        header_frame = ctk.CTkFrame(self.main_container, height=60)
        header_frame.pack(fill="x", pady=5)

        # Logo and title
        logo_label = ctk.CTkLabel(header_frame, text="Order History", font=("Arial", 24, "bold"))
        logo_label.pack(side="left", padx=20)

        # Navigation buttons
        nav_frame = ctk.CTkFrame(header_frame)
        nav_frame.pack(side="right", padx=20)

        # Theme toggle
        theme_btn = ctk.CTkButton(nav_frame, text="☀️/🌙", width=40, command=self.toggle_theme)
        theme_btn.pack(side="left", padx=5)

        dashboard_btn = ctk.CTkButton(nav_frame, text="Dashboard", command=self.show_admin_dashboard)
        dashboard_btn.pack(side="left", padx=5)

        inventory_btn = ctk.CTkButton(nav_frame, text="Inventory", command=self.show_inventory_management)
        inventory_btn.pack(side="left", padx=5)

        orders_btn = ctk.CTkButton(nav_frame, text="Order History", command=self.show_order_history,
                                   fg_color="green", hover_color="dark green")
        orders_btn.pack(side="left", padx=5)

        export_btn = ctk.CTkButton(nav_frame, text="Export to Excel", command=self.export_orders_to_excel)
        export_btn.pack(side="left", padx=5)

        logout_btn = ctk.CTkButton(nav_frame, text="Logout", command=self.show_login_screen,
                                   width=80, fg_color="red", hover_color="dark red")
        logout_btn.pack(side="left", padx=5)

        # Main content area
        content_frame = ctk.CTkFrame(self.main_container)
        content_frame.pack(expand=True, fill="both", pady=10)

        # Date filter
        filter_frame = ctk.CTkFrame(content_frame)
        filter_frame.pack(fill="x", padx=10, pady=10)

        ctk.CTkLabel(filter_frame, text="Filter by Date:").pack(side="left", padx=5)

        self.date_from = ctk.CTkEntry(filter_frame, placeholder_text="YYYY-MM-DD", width=100)
        self.date_from.pack(side="left", padx=5)

        ctk.CTkLabel(filter_frame, text="to").pack(side="left", padx=5)

        self.date_to = ctk.CTkEntry(filter_frame, placeholder_text="YYYY-MM-DD", width=100)
        self.date_to.pack(side="left", padx=5)

        filter_btn = ctk.CTkButton(filter_frame, text="Apply Filter", command=self.filter_orders)
        filter_btn.pack(side="left", padx=10)

        clear_btn = ctk.CTkButton(filter_frame, text="Clear Filter", command=self.clear_order_filter)
        clear_btn.pack(side="left", padx=5)

        # Orders table
        orders_scroll = ctk.CTkScrollableFrame(content_frame)
        orders_scroll.pack(fill="both", expand=True, padx=10, pady=10)

        # Table headers
        headers_frame = ctk.CTkFrame(orders_scroll)
        headers_frame.pack(fill="x", pady=5)

        ctk.CTkLabel(headers_frame, text="Order ID", width=100, font=("Arial", 12, "bold")).pack(side="left")
        ctk.CTkLabel(headers_frame, text="Date", width=120, font=("Arial", 12, "bold")).pack(side="left")
        ctk.CTkLabel(headers_frame, text="Customer", width=200, font=("Arial", 12, "bold")).pack(side="left")
        ctk.CTkLabel(headers_frame, text="Items", width=80, font=("Arial", 12, "bold")).pack(side="left")
        ctk.CTkLabel(headers_frame, text="Total", width=100, font=("Arial", 12, "bold")).pack(side="left")
        ctk.CTkLabel(headers_frame, text="Actions", width=120, font=("Arial", 12, "bold")).pack(side="left")

        # Load orders
        self.load_order_history(orders_scroll)

    def load_order_history(self, parent_frame):
        """Load order history into the table"""
        # Clear existing items (except headers)
        for widget in parent_frame.winfo_children()[1:]:
            widget.destroy()

        with open("data/gadgethub_data.json", "r") as f:
            data = json.load(f)
            orders = data["orders"]

            # Apply date filter if any
            date_from = self.date_from.get()
            date_to = self.date_to.get()

            if date_from or date_to:
                filtered_orders = []
                for order in orders:
                    order_date = datetime.strptime(order["date"], "%Y-%m-%d").date()

                    if date_from:
                        from_date = datetime.strptime(date_from, "%Y-%m-%d").date()
                        if order_date < from_date:
                            continue

                    if date_to:
                        to_date = datetime.strptime(date_to, "%Y-%m-%d").date()
                        if order_date > to_date:
                            continue

                    filtered_orders.append(order)
                orders = filtered_orders

            if not orders:
                empty_frame = ctk.CTkFrame(parent_frame)
                empty_frame.pack(fill="x", pady=20)
                ctk.CTkLabel(empty_frame, text="No orders found").pack()
                return

            for order in sorted(orders, key=lambda x: x["date"], reverse=True):
                order_frame = ctk.CTkFrame(parent_frame)
                order_frame.pack(fill="x", pady=2)

                # Order ID
                ctk.CTkLabel(order_frame, text=str(order["id"]), width=100).pack(side="left")

                # Date
                ctk.CTkLabel(order_frame, text=order["date"], width=120).pack(side="left")

                # Customer
                ctk.CTkLabel(order_frame, text=order["customer"], width=200).pack(side="left")

                # Items
                ctk.CTkLabel(order_frame, text=str(len(order["items"])), width=80).pack(side="left")

                # Total
                ctk.CTkLabel(order_frame, text=f"₦{order['total']:.2f}", width=100).pack(side="left")

                # Actions
                actions_frame = ctk.CTkFrame(order_frame, fg_color="transparent")
                actions_frame.pack(side="left", padx=5)

                view_btn = ctk.CTkButton(actions_frame, text="View", width=60,
                                         command=lambda o=order: self.view_order_details(o))
                view_btn.pack(side="left", padx=2)

                export_btn = ctk.CTkButton(actions_frame, text="Export", width=60,
                                           command=lambda o=order: self.export_single_order(o))
                export_btn.pack(side="left", padx=2)

    def filter_orders(self):
        """Filter orders based on date range"""
        # Validate dates
        date_from = self.date_from.get()
        date_to = self.date_to.get()

        try:
            if date_from:
                datetime.strptime(date_from, "%Y-%m-%d")
            if date_to:
                datetime.strptime(date_to, "%Y-%m-%d")

            # Find the orders scroll frame in the children
            for widget in self.main_container.winfo_children():
                if isinstance(widget, ctk.CTkFrame) and len(widget.winfo_children()) > 0:
                    for child in widget.winfo_children():
                        if isinstance(child, ctk.CTkScrollableFrame):
                            self.load_order_history(child)
                            return
        except ValueError:
            messagebox.showerror("Error", "Please enter dates in YYYY-MM-DD format")

    def clear_order_filter(self):
        """Clear the order date filter"""
        self.date_from.delete(0, "end")
        self.date_to.delete(0, "end")

        # Find the orders scroll frame in the children
        for widget in self.main_container.winfo_children():
            if isinstance(widget, ctk.CTkFrame) and len(widget.winfo_children()) > 0:
                for child in widget.winfo_children():
                    if isinstance(child, ctk.CTkScrollableFrame):
                        self.load_order_history(child)
                        return

    def view_order_details(self, order):
        """Show details of a specific order"""
        details_window = ctk.CTkToplevel(self.root)
        details_window.title(f"Order #{order['id']} Details")
        details_window.geometry("600x500")
        details_window.lift()  # Bring to top

        # Main frame
        main_frame = ctk.CTkFrame(details_window)
        main_frame.pack(expand=True, fill="both", padx=20, pady=20)

        # Order info
        ctk.CTkLabel(main_frame, text=f"Order #{order['id']}", font=("Arial", 20, "bold")).pack(pady=10)
        ctk.CTkLabel(main_frame, text=f"Date: {order['date']}").pack()
        ctk.CTkLabel(main_frame, text=f"Customer: {order['customer']}").pack()
        ctk.CTkLabel(main_frame, text=f"Total: ₦{order['total']:.2f}", font=("Arial", 16, "bold")).pack(pady=10)

        # Items frame
        items_frame = ctk.CTkScrollableFrame(main_frame)
        items_frame.pack(expand=True, fill="both", pady=10)

        # Items headers
        headers_frame = ctk.CTkFrame(items_frame)
        headers_frame.pack(fill="x", pady=5)

        ctk.CTkLabel(headers_frame, text="Product", width=250, font=("Arial", 12, "bold")).pack(side="left")
        ctk.CTkLabel(headers_frame, text="Qty", width=50, font=("Arial", 12, "bold")).pack(side="left")
        ctk.CTkLabel(headers_frame, text="Price", width=100, font=("Arial", 12, "bold")).pack(side="left")
        ctk.CTkLabel(headers_frame, text="Subtotal", width=100, font=("Arial", 12, "bold")).pack(side="left")

        # Order items
        for item in order["items"]:
            item_frame = ctk.CTkFrame(items_frame)
            item_frame.pack(fill="x", pady=2)

            ctk.CTkLabel(item_frame, text=item["name"], width=250).pack(side="left")
            ctk.CTkLabel(item_frame, text=str(item["quantity"]), width=50).pack(side="left")
            ctk.CTkLabel(item_frame, text=f"₦{item['price']:.2f}", width=100).pack(side="left")
            ctk.CTkLabel(item_frame, text=f"₦{item['price'] * item['quantity']:.2f}", width=100).pack(side="left")

    def export_single_order(self, order):
        """Export a single order to Excel"""
        try:
            # Create DataFrame from order data
            order_data = {
                "Product": [item["name"] for item in order["items"]],
                "Quantity": [item["quantity"] for item in order["items"]],
                "Unit Price": [item["price"] for item in order["items"]],
                "Subtotal": [item["price"] * item["quantity"] for item in order["items"]]
            }

            df = pd.DataFrame(order_data)

            # Add total row
            df.loc["Total"] = ["", "", "", df["Subtotal"].sum()]

            # Create filename with date and order ID
            filename = f"data/orders/Order_{order['date']}_{order['id']}.xlsx"

            # Export to Excel
            df.to_excel(filename, index=False)

            messagebox.showinfo("Export Successful", f"Order exported to:\n{filename}")
        except Exception as e:
            messagebox.showerror("Export Failed", f"Error exporting order:\n{str(e)}")

    def export_orders_to_excel(self):
        """Export all filtered orders to Excel"""
        try:
            # Get filtered orders
            with open("data/gadgethub_data.json", "r") as f:
                data = json.load(f)
                orders = data["orders"]

                # Apply date filter if any
                date_from = self.date_from.get()
                date_to = self.date_to.get()

                if date_from or date_to:
                    filtered_orders = []
                    for order in orders:
                        order_date = datetime.strptime(order["date"], "%Y-%m-%d").date()

                        if date_from:
                            from_date = datetime.strptime(date_from, "%Y-%m-%d").date()
                            if order_date < from_date:
                                continue

                        if date_to:
                            to_date = datetime.strptime(date_to, "%Y-%m-%d").date()
                            if order_date > to_date:
                                continue

                        filtered_orders.append(order)
                    orders = filtered_orders

            if not orders:
                messagebox.showwarning("No Orders", "No orders to export")
                return

            # Create DataFrame with all orders
            all_orders_data = []

            for order in orders:
                for item in order["items"]:
                    all_orders_data.append({
                        "Order ID": order["id"],
                        "Date": order["date"],
                        "Customer": order["customer"],
                        "Product": item["name"],
                        "Quantity": item["quantity"],
                        "Unit Price": item["price"],
                        "Subtotal": item["price"] * item["quantity"]
                    })

            df = pd.DataFrame(all_orders_data)

            # Add summary by date
            summary_df = df.groupby("Date").agg({
                "Order ID": "nunique",
                "Subtotal": "sum"
            }).rename(columns={"Order ID": "Order Count", "Subtotal": "Daily Total"})

            # Create filename with date range
            date_range = ""
            if date_from and date_to:
                date_range = f"{date_from}_to_{date_to}"
            elif date_from:
                date_range = f"from_{date_from}"
            elif date_to:
                date_range = f"to_{date_to}"
            else:
                date_range = "all_orders"

            filename = f"data/orders/Orders_{date_range}.xlsx"

            # Export to Excel with multiple sheets
            with pd.ExcelWriter(filename) as writer:
                df.to_excel(writer, sheet_name="Order Details", index=False)
                summary_df.to_excel(writer, sheet_name="Daily Summary")

            messagebox.showinfo("Export Successful", f"Orders exported to:\n{filename}")
        except Exception as e:
            messagebox.showerror("Export Failed", f"Error exporting orders:\n{str(e)}")

    def show_main_app(self):
        """Show the main application screen for regular users"""
        # Clear existing widgets
        for widget in self.root.winfo_children():
            widget.destroy()

        # Create main container
        self.main_container = ctk.CTkFrame(self.root)
        self.main_container.pack(expand=True, fill="both", padx=10, pady=10)

        # Header
        header_frame = ctk.CTkFrame(self.main_container, height=60)
        header_frame.pack(fill="x", pady=5)

        # Logo and title
        logo_label = ctk.CTkLabel(header_frame, text="GadgetHub", font=("Arial", 24, "bold"))
        logo_label.pack(side="left", padx=20)

        # User info and cart
        user_frame = ctk.CTkFrame(header_frame)
        user_frame.pack(side="right", padx=20)

        ctk.CTkLabel(user_frame, text=f"Welcome, {self.current_user['fullname']}").pack(side="left", padx=10)

        # Theme toggle
        theme_btn = ctk.CTkButton(user_frame, text="☀️/🌙", width=40, command=self.toggle_theme)
        theme_btn.pack(side="left", padx=5)

        checkout_btn = ctk.CTkButton(user_frame, text=f"Checkout ({len(self.cart)})", command=self.show_checkout,
                                     width=100, fg_color="green", hover_color="dark green")
        checkout_btn.pack(side="left", padx=10)

        logout_btn = ctk.CTkButton(user_frame, text="Logout", command=self.show_login_screen,
                                   width=80, fg_color="red", hover_color="dark red")
        logout_btn.pack(side="left", padx=10)

        # Main content area
        content_frame = ctk.CTkFrame(self.main_container)
        content_frame.pack(expand=True, fill="both", pady=10)

        # Categories sidebar
        sidebar_frame = ctk.CTkFrame(content_frame, width=200)
        sidebar_frame.pack(side="left", fill="y", padx=5)

        ctk.CTkLabel(sidebar_frame, text="Categories", font=("Arial", 16, "bold")).pack(pady=10)

        self.category_var = ctk.StringVar(value="All")
        categories = ["All", "Laptop", "Phone", "Tablet", "Accessory"]

        for category in categories:
            rb = ctk.CTkRadioButton(sidebar_frame, text=category, variable=self.category_var,
                                    value=category, command=self.filter_products)
            rb.pack(anchor="w", padx=20, pady=5)

        # Search bar
        search_frame = ctk.CTkFrame(sidebar_frame)
        search_frame.pack(pady=20, padx=10, fill="x")

        self.search_entry = ctk.CTkEntry(search_frame, placeholder_text="Search products...")
        self.search_entry.pack(side="left", fill="x", expand=True)

        search_btn = ctk.CTkButton(search_frame, text="🔍", width=30, command=self.filter_products)
        search_btn.pack(side="left", padx=5)

        # Product display area
        self.products_frame = ctk.CTkScrollableFrame(content_frame)
        self.products_frame.pack(side="right", expand=True, fill="both", padx=5)

        # Configure grid layout to fill space
        self.products_frame.grid_columnconfigure(0, weight=1)
        self.products_frame.grid_columnconfigure(1, weight=1)
        self.products_frame.grid_columnconfigure(2, weight=1)

        # Load products
        self.filter_products()

    def filter_products(self):
        """Filter and display products based on category and search"""
        selected_category = self.category_var.get()
        search_term = self.search_entry.get().lower()

        # Clear existing products
        for widget in self.products_frame.winfo_children():
            widget.destroy()

        # Load products from data
        with open("data/gadgethub_data.json", "r") as f:
            data = json.load(f)
            products = data["products"]

            # Apply filters
            if selected_category != "All":
                products = [p for p in products if p["category"] == selected_category]

            if search_term:
                products = [p for p in products if search_term in p["name"].lower() or
                            search_term in p["description"].lower()]

        # Display products in a grid that fills the space
        row = 0
        col = 0
        max_cols = 3  # Number of columns in the grid

        for product in products:
            product_frame = ctk.CTkFrame(self.products_frame, width=300, height=400)
            product_frame.grid(row=row, column=col, padx=10, pady=10, sticky="nsew")
            product_frame.grid_propagate(False)

            # Configure grid weights to fill space
            product_frame.grid_columnconfigure(0, weight=1)
            product_frame.grid_rowconfigure(0, weight=1)

            # Product image
            image_label = ctk.CTkLabel(product_frame, image=self.product_images[product["id"]], text="")
            image_label.grid(row=0, column=0, pady=10, sticky="n")

            # Product info frame
            info_frame = ctk.CTkFrame(product_frame)
            info_frame.grid(row=1, column=0, sticky="ew", padx=10, pady=5)

            # Product info
            ctk.CTkLabel(info_frame, text=product["name"], font=("Arial", 16, "bold")).pack()
            ctk.CTkLabel(info_frame, text=f"₦{product['price']:.2f}", font=("Arial", 14)).pack()

            # Stock info
            stock_color = "green" if product["stock"] > 5 else "orange" if product["stock"] > 0 else "red"
            ctk.CTkLabel(info_frame, text=f"Stock: {product['stock']}",
                         text_color=stock_color).pack()

            # Add to cart button
            add_btn = ctk.CTkButton(product_frame, text="Add to Cart",
                                    command=lambda p=product: self.add_to_cart(p),
                                    state="normal" if product["stock"] > 0 else "disabled")
            add_btn.grid(row=2, column=0, pady=10, sticky="s")

            # Update row and column for next product
            col += 1
            if col >= max_cols:
                col = 0
                row += 1

    def add_to_cart(self, product):
        """Add a product to the shopping cart"""
        # Check if product already in cart
        for item in self.cart:
            if item["id"] == product["id"]:
                # Check if we have enough stock
                if item["quantity"] + 1 > product["stock"]:
                    messagebox.showwarning("Stock Limit",
                                           f"Cannot add more {product['name']} to cart.\nOnly {product['stock']} available in stock.")
                    return
                item["quantity"] += 1
                break
        else:
            # For new item, just check if at least 1 is available
            if product["stock"] < 1:
                messagebox.showwarning("Out of Stock",
                                       f"{product['name']} is out of stock.")
                return
            self.cart.append({
                "id": product["id"],
                "name": product["name"],
                "price": product["price"],
                "quantity": 1
            })

        # Update checkout button
        for widget in self.main_container.winfo_children():
            if isinstance(widget, ctk.CTkFrame) and widget.winfo_children()[0].cget("text") == "GadgetHub":
                for sub_widget in widget.winfo_children():
                    if isinstance(sub_widget, ctk.CTkFrame):
                        for btn in sub_widget.winfo_children():
                            if "Checkout" in btn.cget("text"):
                                btn.configure(text=f"Checkout ({len(self.cart)})")
                                break

        messagebox.showinfo("Added to Checkout", f"{product['name']} added to your checkout")

    def show_checkout(self):
        """Display the checkout screen"""
        # Create a top-level window for the checkout
        checkout_window = ctk.CTkToplevel(self.root)
        checkout_window.title("Checkout")
        checkout_window.geometry("800x600")
        checkout_window.lift()  # Bring to top of other windows
        checkout_window.focus_force()  # Force focus

        # Title
        ctk.CTkLabel(checkout_window, text="Checkout", font=("Arial", 20, "bold")).pack(pady=20)

        if not self.cart:
            ctk.CTkLabel(checkout_window, text="Your checkout is empty").pack(pady=20)
            return

        # Checkout items frame
        checkout_frame = ctk.CTkScrollableFrame(checkout_window)
        checkout_frame.pack(expand=True, fill="both", padx=20, pady=10)

        # Display each item in checkout
        for item in self.cart:
            item_frame = ctk.CTkFrame(checkout_frame)
            item_frame.pack(fill="x", pady=5)

            # Item info
            ctk.CTkLabel(item_frame, text=item["name"], width=300, anchor="w").pack(side="left", padx=10)
            ctk.CTkLabel(item_frame, text=f"₦{item['price']:.2f}", width=100).pack(side="left")

            # Quantity controls
            quantity_frame = ctk.CTkFrame(item_frame)
            quantity_frame.pack(side="left", padx=10)

            minus_btn = ctk.CTkButton(quantity_frame, text="-", width=30,
                                      command=lambda i=item: self.update_quantity(i, -1))
            minus_btn.pack(side="left")

            ctk.CTkLabel(quantity_frame, text=str(item["quantity"]), width=30).pack(side="left")

            plus_btn = ctk.CTkButton(quantity_frame, text="+", width=30,
                                     command=lambda i=item: self.update_quantity(i, 1))
            plus_btn.pack(side="left")

            # Remove button
            remove_btn = ctk.CTkButton(item_frame, text="Remove", width=80, fg_color="red",
                                       hover_color="dark red", command=lambda i=item: self.remove_from_cart(i))
            remove_btn.pack(side="right", padx=10)

        # Total and checkout
        total = sum(item["price"] * item["quantity"] for item in self.cart)

        total_frame = ctk.CTkFrame(checkout_window)
        total_frame.pack(fill="x", pady=20, padx=20)

        ctk.CTkLabel(total_frame, text="Total:", font=("Arial", 16)).pack(side="left", padx=10)
        ctk.CTkLabel(total_frame, text=f"₦{total:.2f}", font=("Arial", 16, "bold")).pack(side="left")

        checkout_btn = ctk.CTkButton(checkout_window, text="Proceed to Payment", fg_color="green",
                                     hover_color="dark green", command=lambda: self.process_payment(checkout_window))
        checkout_btn.pack(pady=20)

    def update_quantity(self, item, change):
        """Update quantity of an item in the cart"""
        # Get current stock for this item
        with open("data/gadgethub_data.json", "r") as f:
            data = json.load(f)
            product = next((p for p in data["products"] if p["id"] == item["id"]), None)

        if not product:
            return

        new_quantity = item["quantity"] + change

        # Validate new quantity
        if new_quantity <= 0:
            self.cart.remove(item)
        elif new_quantity > product["stock"]:
            messagebox.showwarning("Stock Limit",
                                   f"Cannot add more {item['name']} to checkout.\nOnly {product['stock']} available in stock.")
            return
        else:
            item["quantity"] = new_quantity

        # Refresh checkout view
        for widget in self.root.winfo_children():
            if isinstance(widget, ctk.CTkToplevel) and widget.title() == "Checkout":
                widget.destroy()
                self.show_checkout()
                break

        # Update checkout button in main window
        for widget in self.main_container.winfo_children():
            if isinstance(widget, ctk.CTkFrame) and widget.winfo_children()[0].cget("text") == "GadgetHub":
                for sub_widget in widget.winfo_children():
                    if isinstance(sub_widget, ctk.CTkFrame):
                        for btn in sub_widget.winfo_children():
                            if "Checkout" in btn.cget("text"):
                                btn.configure(text=f"Checkout ({len(self.cart)})")
                                break

    def remove_from_cart(self, item):
        """Remove an item from the cart"""
        self.cart.remove(item)

        # Refresh checkout view
        for widget in self.root.winfo_children():
            if isinstance(widget, ctk.CTkToplevel) and widget.title() == "Checkout":
                widget.destroy()
                self.show_checkout()
                break

        # Update checkout button in main window
        for widget in self.main_container.winfo_children():
            if isinstance(widget, ctk.CTkFrame) and widget.winfo_children()[0].cget("text") == "GadgetHub":
                for sub_widget in widget.winfo_children():
                    if isinstance(sub_widget, ctk.CTkFrame):
                        for btn in sub_widget.winfo_children():
                            if "Checkout" in btn.cget("text"):
                                btn.configure(text=f"Checkout ({len(self.cart)})")
                                break

    def process_payment(self, checkout_window):
        """Handle the payment process"""
        # First validate stock levels
        with open("data/gadgethub_data.json", "r") as f:
            data = json.load(f)

            # Check if any items in cart exceed current stock
            for item in self.cart:
                product = next((p for p in data["products"] if p["id"] == item["id"]), None)
                if not product:
                    messagebox.showerror("Error", f"Product {item['name']} no longer exists")
                    return

                if item["quantity"] > product["stock"]:
                    messagebox.showerror("Stock Error",
                                         f"Cannot proceed with checkout.\n"
                                         f"Only {product['stock']} {item['name']} available in stock.\n"
                                         f"You have {item['quantity']} in your checkout.")
                    return

        # Calculate total
        total = sum(item["price"] * item["quantity"] for item in self.cart)

        # Create order
        with open("data/gadgethub_data.json", "r") as f:
            data = json.load(f)

            # Get next order ID
            order_id = max(o["id"] for o in data["orders"]) + 1 if data["orders"] else 1

            # Create order object
            order = {
                "id": order_id,
                "date": datetime.now().strftime("%Y-%m-%d"),
                "customer": self.current_user["fullname"],
                "items": self.cart.copy(),
                "total": total
            }

            # Add to orders
            data["orders"].append(order)

            # Update product stock
            for item in self.cart:
                for product in data["products"]:
                    if product["id"] == item["id"]:
                        product["stock"] -= item["quantity"]
                        break

            # Save data
            with open("data/gadgethub_data.json", "w") as f:
                json.dump(data, f)

            # Export order to Excel
            self.export_order_to_excel(order)

            # Clear cart
            self.cart = []

            # Update checkout button in main window
            for widget in self.main_container.winfo_children():
                if isinstance(widget, ctk.CTkFrame) and widget.winfo_children()[0].cget("text") == "GadgetHub":
                    for sub_widget in widget.winfo_children():
                        if isinstance(sub_widget, ctk.CTkFrame):
                            for btn in sub_widget.winfo_children():
                                if "Checkout" in btn.cget("text"):
                                    btn.configure(text=f"Checkout ({len(self.cart)})")
                                    break

            # Close checkout window
            checkout_window.destroy()

            messagebox.showinfo("Order Placed",
                                f"Your order #{order_id} for ₦{total:.2f} has been placed!\nThank you for shopping with GadgetHub.")

    def export_order_to_excel(self, order):
        """Export an order to Excel with date-based organization"""
        try:
            # Create DataFrame from order data
            order_data = {
                "Product": [item["name"] for item in order["items"]],
                "Quantity": [item["quantity"] for item in order["items"]],
                "Unit Price": [item["price"] for item in order["items"]],
                "Subtotal": [item["price"] * item["quantity"] for item in order["items"]]
            }

            df = pd.DataFrame(order_data)

            # Add total row
            df.loc["Total"] = ["", "", "", df["Subtotal"].sum()]

            # Create directory for the date if it doesn't exist
            date_dir = f"data/orders/{order['date']}"
            if not os.path.exists(date_dir):
                os.makedirs(date_dir)

            # Create filename with order ID
            filename = f"{date_dir}/Order_{order['id']}.xlsx"

            # Export to Excel
            df.to_excel(filename, index=False)
        except Exception as e:
            print(f"Error exporting order: {str(e)}")

    def run(self):
        """Run the application"""
        self.root.mainloop()


# Create and run the app
if __name__ == "__main__":
    app = GadgetHubApp()
    app.run()
