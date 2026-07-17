# 📦 Inventory Management System

A simple **Inventory Management System** built using **Python** and **JSON** for data storage. This console-based application allows users to manage product inventory by adding, viewing, updating, searching, and deleting products while automatically tracking inventory value and identifying low-stock items.

---

## 🚀 Features

* ➕ Add new products
* 📋 View all products
* 🔍 Search products by Product ID
* ✏️ Update product stock quantity
* ❌ Delete products
* 💰 Calculate total inventory value
* ⚠️ Display low-stock products
* 💾 Store data permanently using a JSON file
* 🛡️ Input validation and exception handling

---

## 🛠️ Technologies Used

* Python 3
* JSON
* File Handling
* Functions
* Lists & Dictionaries
* Exception Handling

---

## 📁 Project Structure

```text
inventory-management-system/
│
├── inventory_system.py      # Main Python program
├── inventory.json           # Stores product data
├── README.md                # Project documentation
├── .gitignore               # Git ignored files
└── screenshots/             # Project screenshots (optional)
```

---

## ▶️ How to Run

1. Clone the repository:

```bash
git clone https://github.com/hibafatima-ahsan/inventory-management-system.git
```

2. Navigate to the project folder:

```bash
cd inventory-management-system
```

3. Run the program:

```bash
python inventory_system.py
```

---

## 📌 Menu Options

```text
1. Add Product
2. View Products
3. Search Product
4. Update Stock
5. Delete Product
6. Inventory Value
7. Low Stock Alert
8. Exit
```

---

## 📂 Sample Product Data

```json
[
  {
    "id": "P101",
    "name": "Laptop",
    "category": "Electronics",
    "quantity": 10,
    "price": 850
  },
  {
    "id": "P102",
    "name": "Mouse",
    "category": "Accessories",
    "quantity": 3,
    "price": 15
  }
]
```

---

## 📚 Concepts Demonstrated

* Python Programming Fundamentals
* Functions and Modular Programming
* CRUD Operations (Create, Read, Update, Delete)
* JSON File Handling
* Data Persistence
* Loops and Conditional Statements
* Exception Handling
* Inventory Calculations

---

## 🎯 Future Improvements

* User Login and Authentication
* Barcode Scanner Integration
* Product Categories with Filtering
* Sales and Purchase History
* CSV/Excel Export
* Graphical User Interface (Tkinter or PyQt)
* Database Integration (SQLite/MySQL)
* Web Version using Flask or Django

---

## 👩‍💻 Author

**Hiba Fatima**

Computer Science Student | Python Learner | Aspiring AI & Machine Learning Engineer

---

## ⭐ Support

If you found this project useful, consider giving it a **⭐ Star** on GitHub.
