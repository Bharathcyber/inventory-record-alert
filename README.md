<<<<<<< HEAD
# 📦 Inventory Reorder Alert System

## Overview

The Inventory Reorder Alert System is a Python desktop application that automates inventory monitoring for warehouses and small businesses. It reads inventory data from a CSV file, compares current stock against reorder thresholds, identifies products that require restocking, and generates reports with priority levels and reorder suggestions.

The application includes a user-friendly Tkinter graphical interface, allowing users to manage inventory without manually editing the source code.

---

## Features

### Inventory Management
- Read inventory data from a CSV file.
- Add new products through the GUI.
- Automatically refresh inventory after adding products.
- Display inventory in a table.

### Stock Monitoring
- Compare current quantity with reorder threshold.
- Identify low-stock items automatically.
- Classify products as:
  - Healthy
  - Low
  - Critical
- Suggest reorder quantities.

### Reports
- Export restock report to `restock_report.csv`.
- Generate a simulated restock email.
- View email alert inside the application.
- Save email as `restock_email.txt`.

### Dashboard
- Display total inventory items.
- Display healthy items.
- Display low-stock items.
- Display critical items.
- Display total items requiring restocking.

### User Interface
- Tkinter desktop application.
- Dashboard cards.
- Scrollable inventory table.
- Color-coded inventory status.
- Professional footer and status bar.
- Auto-load inventory on startup.

### Error Handling
- Handles missing inventory files.
- Skips invalid or malformed CSV rows.
- Validates user input while adding products.

---

## Technologies Used

- Python 3
- Tkinter
- CSV Module
- Datetime Module

---

## Project Structure

```
inventory-record-alert/
│
├── inventory.csv
├── inventory_reorder.py
├── inventory_gui.py
├── restock_report.csv
├── restock_email.txt
├── README.md
└── .gitignore
```

---

## Input File

The application uses `inventory.csv`.

Example:

```csv
item_name,current_quantity,reorder_threshold
Laptop,8,15
Mouse,50,30
Keyboard,10,20
Monitor,2,10
USB Cable,100,40
Headset,5,20
```

---

## How to Run

### Backend

```bash
python inventory_reorder.py
```

### Desktop Application

```bash
python inventory_gui.py
```

---

## GUI Features

- 📦 Dashboard
- 📋 Inventory Table
- ➕ Add Product
- 🔄 Refresh Data
- 📤 Export Report
- 📧 View Email
- ❌ Exit

---

## Generated Files

### restock_report.csv

Contains:

- Item Name
- Current Quantity
- Reorder Threshold
- Stock Status
- Suggested Reorder Quantity

### restock_email.txt

Contains a formatted inventory restock notification that can be used as an email template.

---

## Workflow

1. Launch the application.
2. Inventory is loaded automatically.
3. Review inventory status.
4. Add new products if required.
5. Refresh inventory data.
6. Export the restock report.
7. View the generated email alert.

---

## Reflection

If I had more time, I would extend this project by integrating a database such as SQLite or MySQL instead of using CSV files. I would also implement automatic email notifications using SMTP, schedule daily inventory checks using Windows Task Scheduler or Cron, and integrate supplier APIs to automatically generate purchase orders. Additionally, I would add charts and analytics to visualize inventory trends and improve decision-making.

---

## Future Improvements

- Database integration
- Search products
- Edit existing products
- Delete products
- Supplier API integration
- Automatic email notifications
- Scheduled daily inventory checks
- Authentication system
- Inventory analytics dashboard
- Barcode and QR code support

---

## Author

**Bharath M**

B.Sc. Computer Science with Cyber Security
=======
# inventory-record-alert
>>>>>>> 2dcb01db6c411eecc64a4933aa411a1ec905f4c2
