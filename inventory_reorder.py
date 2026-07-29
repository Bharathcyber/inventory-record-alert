import csv
from datetime import datetime
INPUT_FILE = "inventory.csv"
OUTPUT_FILE = "restock_report.csv"
EMAIL_FILE = "restock_email.txt"

restock_items = []

total_items = 0
healthy_items = 0
low_items = 0
critical_items = 0

print("\n========== INVENTORY REORDER ALERT ==========\n")
print("Report Generated:",
      datetime.now().strftime("%d-%m-%Y %I:%M:%S %p"))
print()

try:
    with open(INPUT_FILE, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        print("Current Inventory Status")
        print("-" * 60)

        for row in reader:
            try:
                item = row["item_name"].strip()
                quantity = int(row["current_quantity"])
                threshold = int(row["reorder_threshold"])

                total_items += 1

                if quantity < threshold:

                    if quantity <= threshold * 0.25:
                        priority = "Critical"
                        critical_items += 1
                    else:
                        priority = "Low"
                        low_items += 1

                    reorder_quantity = (threshold * 2) - quantity

                    print(
                        f"{item:<15} "
                        f"Status: {priority:<8} "
                        f"Current: {quantity:<4} "
                        f"Threshold: {threshold:<4}"
                    )

                    restock_items.append({
                        "Item": item,
                        "Current Quantity": quantity,
                        "Threshold": threshold,
                        "Priority": priority,
                        "Suggested Reorder": reorder_quantity
                    })

                else:
                    healthy_items += 1
                    print(
                        f"{item:<15} "
                        f"Status: Healthy  "
                        f"Current: {quantity:<4} "
                        f"Threshold: {threshold:<4}"
                    )

            except (ValueError, KeyError):
                print(f"Skipping invalid row: {row}")

except FileNotFoundError:
    print("Error: inventory.csv not found.")
    exit()
with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as report:
    fieldnames = [
        "Item",
        "Current Quantity",
        "Threshold",
        "Priority",
        "Suggested Reorder"
    ]

    writer = csv.DictWriter(report, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(restock_items)
email_message = []
email_message.append("Subject: Daily Inventory Restock Alert\n")

if restock_items:
    email_message.append("Dear Warehouse Manager,\n")
    email_message.append("The following items require restocking:\n")

    for item in restock_items:
        email_message.append(
            f"- {item['Item']} "
            f"({item['Priority']}) | "
            f"Current Stock: {item['Current Quantity']} | "
            f"Suggested Reorder: {item['Suggested Reorder']}"
        )

    email_message.append("\nPlease arrange replenishment at the earliest.")
    email_message.append("\nRegards,\nInventory Monitoring System")

else:
    email_message.append(
        "All inventory levels are healthy.\n"
        "No restocking is required today."
    )

print("\n========== EMAIL ALERT ==========\n")

for line in email_message:
    print(line)

with open(EMAIL_FILE, "w", encoding="utf-8") as email:
    email.write("\n".join(email_message))
print("\n========== INVENTORY SUMMARY ==========\n")

print(f"Total Items Checked     : {total_items}")
print(f"Healthy Items           : {healthy_items}")
print(f"Low Priority Items      : {low_items}")
print(f"Critical Items          : {critical_items}")
print(f"Items Needing Restock   : {len(restock_items)}")

print("\nFiles Generated Successfully")
print("----------------------------")
print(f"✔ {OUTPUT_FILE}")
print(f"✔ {EMAIL_FILE}")

print("\nInventory Reorder Alert completed successfully.")