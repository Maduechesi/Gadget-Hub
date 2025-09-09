import customtkinter as ctk
from tkinter import messagebox
from PIL import Image
import os
import json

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
                    {"username": "Goodness", "password": "1234", "fullname": "Goodness Emmanuel"},
                    {"username": "Grace", "password": "1234", "fullname": "Grace Adedayo"},
                    {"username": "Happy", "password": "1234", "fullname": "Happy Simon"}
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
                ]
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
                self.show_main_app()
            else:
                messagebox.showerror("Login Failed", "Incorrect password")

    def show_main_app(self):
        """Show the main application screen"""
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

        cart_btn = ctk.CTkButton(user_frame, text=f"Cart ({len(self.cart)})", command=self.show_cart,
                                 width=80, fg_color="green", hover_color="dark green")
        cart_btn.pack(side="left", padx=10)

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

        # Display products in a grid
        cols = 3
        for i, product in enumerate(products):
            row = i // cols
            col = i % cols

            product_frame = ctk.CTkFrame(self.products_frame, width=300, height=400)
            product_frame.grid(row=row, column=col, padx=10, pady=10, sticky="nsew")
            product_frame.grid_propagate(False)

            # Product image
            image_label = ctk.CTkLabel(product_frame, image=self.product_images[product["id"]], text="")
            image_label.pack(pady=10)

            # Product info
            ctk.CTkLabel(product_frame, text=product["name"], font=("Arial", 16, "bold")).pack()
            ctk.CTkLabel(product_frame, text=f"${product['price']:.2f}", font=("Arial", 14)).pack()

            # Stock info
            stock_color = "green" if product["stock"] > 5 else "orange" if product["stock"] > 0 else "red"
            ctk.CTkLabel(product_frame, text=f"Stock: {product['stock']}",
                         text_color=stock_color).pack()

            # Add to cart button
            add_btn = ctk.CTkButton(product_frame, text="Add to Cart",
                                    command=lambda p=product: self.add_to_cart(p),
                                    state="normal" if product["stock"] > 0 else "disabled")
            add_btn.pack(pady=10)

    def add_to_cart(self, product):
        """Add a product to the shopping cart"""
        # Check if product already in cart
        for item in self.cart:
            if item["id"] == product["id"]:
                item["quantity"] += 1
                break
        else:
            self.cart.append({
                "id": product["id"],
                "name": product["name"],
                "price": product["price"],
                "quantity": 1
            })

        # Update cart button
        for widget in self.main_container.winfo_children():
            if isinstance(widget, ctk.CTkFrame) and widget.winfo_children()[0].cget("text") == "GadgetHub":
                for sub_widget in widget.winfo_children():
                    if isinstance(sub_widget, ctk.CTkFrame):
                        for btn in sub_widget.winfo_children():
                            if "Cart" in btn.cget("text"):
                                btn.configure(text=f"Cart ({len(self.cart)})")
                                break

        messagebox.showinfo("Added to Cart", f"{product['name']} added to your cart")

    def show_cart(self):
        """Display the shopping cart"""
        # Create a top-level window for the cart
        cart_window = ctk.CTkToplevel(self.root)
        cart_window.title("Your Shopping Cart")
        cart_window.geometry("800x600")

        # Title
        ctk.CTkLabel(cart_window, text="Your Shopping Cart", font=("Arial", 20, "bold")).pack(pady=20)

        if not self.cart:
            ctk.CTkLabel(cart_window, text="Your cart is empty").pack()
            return

        # Cart items frame
        cart_frame = ctk.CTkScrollableFrame(cart_window)
        cart_frame.pack(expand=True, fill="both", padx=20, pady=10)

        # Display each item in cart
        for item in self.cart:
            item_frame = ctk.CTkFrame(cart_frame)
            item_frame.pack(fill="x", pady=5)

            # Item info
            ctk.CTkLabel(item_frame, text=item["name"], width=300, anchor="w").pack(side="left", padx=10)
            ctk.CTkLabel(item_frame, text=f"${item['price']:.2f}", width=100).pack(side="left")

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

        total_frame = ctk.CTkFrame(cart_window)
        total_frame.pack(fill="x", pady=20, padx=20)

        ctk.CTkLabel(total_frame, text="Total:", font=("Arial", 16)).pack(side="left", padx=10)
        ctk.CTkLabel(total_frame, text=f"${total:.2f}", font=("Arial", 16, "bold")).pack(side="left")

        checkout_btn = ctk.CTkButton(cart_window, text="Proceed to Checkout", fg_color="green",
                                     hover_color="dark green", command=self.checkout)
        checkout_btn.pack(pady=20)

    def update_quantity(self, item, change):
        """Update quantity of an item in the cart"""
        item["quantity"] += change

        if item["quantity"] <= 0:
            self.cart.remove(item)

        # Refresh cart view
        for widget in self.root.winfo_children():
            if isinstance(widget, ctk.CTkToplevel) and widget.title() == "Your Shopping Cart":
                widget.destroy()
                self.show_cart()
                break

        # Update cart button
        for widget in self.main_container.winfo_children():
            if isinstance(widget, ctk.CTkFrame) and widget.winfo_children()[0].cget("text") == "GadgetHub":
                for sub_widget in widget.winfo_children():
                    if isinstance(sub_widget, ctk.CTkFrame):
                        for btn in sub_widget.winfo_children():
                            if "Cart" in btn.cget("text"):
                                btn.configure(text=f"Cart ({len(self.cart)})")
                                break

    def remove_from_cart(self, item):
        """Remove an item from the cart"""
        self.cart.remove(item)

        # Refresh cart view
        for widget in self.root.winfo_children():
            if isinstance(widget, ctk.CTkToplevel) and widget.title() == "Your Shopping Cart":
                widget.destroy()
                self.show_cart()
                break

        # Update cart button
        for widget in self.main_container.winfo_children():
            if isinstance(widget, ctk.CTkFrame) and widget.winfo_children()[0].cget("text") == "GadgetHub":
                for sub_widget in widget.winfo_children():
                    if isinstance(sub_widget, ctk.CTkFrame):
                        for btn in sub_widget.winfo_children():
                            if "Cart" in btn.cget("text"):
                                btn.configure(text=f"Cart ({len(self.cart)})")
                                break

    def checkout(self):
        """Handle the checkout process"""
        if not self.cart:
            messagebox.showwarning("Empty Cart", "Your cart is empty")
            return

        total = sum(item["price"] * item["quantity"] for item in self.cart)

        # In a real app, this would process payment, etc.
        messagebox.showinfo("Order Placed",
                            f"Your order for ${total:.2f} has been placed!\nThank you for shopping with GadgetHub.")

        # Clear cart
        self.cart = []

        # Update cart button
        for widget in self.main_container.winfo_children():
            if isinstance(widget, ctk.CTkFrame) and widget.winfo_children()[0].cget("text") == "GadgetHub":
                for sub_widget in widget.winfo_children():
                    if isinstance(sub_widget, ctk.CTkFrame):
                        for btn in sub_widget.winfo_children():
                            if "Cart" in btn.cget("text"):
                                btn.configure(text=f"Cart ({len(self.cart)})")
                                break

        # Close cart window
        for widget in self.root.winfo_children():
            if isinstance(widget, ctk.CTkToplevel) and widget.title() == "Your Shopping Cart":
                widget.destroy()
                break

    def run(self):
        """Run the application"""
        self.root.mainloop()


# Create and run the app
if __name__ == "__main__":
    app = GadgetHubApp()
    app.run()
