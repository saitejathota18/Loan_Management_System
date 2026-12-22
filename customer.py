

from db import get_connection


# 1. Add a new customer
def add_customer():
    name = input("Enter customer name: ")
    phone = input("Enter phone number: ")
    email = input("Enter email: ")
    address = input("Enter address: ")
    dob = input("Enter date of birth (YYYY-MM-DD): ")

    connection = get_connection()

    if connection is None:
        print("Database connection failed.")
        return

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
        INSERT INTO customers
        (name, phone, email, address, date_of_birth)
        VALUES (%s, %s, %s, %s, %s)
        """

        values = (name, phone, email, address, dob or None)

        cursor.execute(query, values)
        connection.commit()

        print("Customer added successfully!")
        print("Customer ID:", cursor.lastrowid)

    except Exception as e:
        connection.rollback()
        print("Error adding customer:", e)

    finally:
        if cursor:
            cursor.close()
        connection.close()


# 2. View all customers
def view_customers():
    connection = get_connection()

    if connection is None:
        print("Database connection failed.")
        return

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
        SELECT customer_id, name, phone, email,
               address, date_of_birth
        FROM customers
        ORDER BY customer_id
        """

        cursor.execute(query)
        customers = cursor.fetchall()

        if not customers:
            print("No customers found.")
        else:
            for customer in customers:
                print(customer)

    except Exception as e:
        print("Error:", e)

    finally:
        if cursor:
            cursor.close()
        connection.close()


# 3. Search customer by ID
def search_customer():
    customer_id = input("Enter customer ID to search: ")

    if not customer_id.isdigit():
        print("Please enter a valid customer ID.")
        return

    connection = get_connection()

    if connection is None:
        print("Database connection failed.")
        return

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
        SELECT customer_id, name, phone, email,
               address, date_of_birth
        FROM customers
        WHERE customer_id = %s
        """

        cursor.execute(query, (int(customer_id),))
        customer = cursor.fetchone()

        if customer:
            print("\nCustomer Details")
            print("Customer ID:", customer[0])
            print("Name:", customer[1])
            print("Phone:", customer[2])
            print("Email:", customer[3])
            print("Address:", customer[4])
            print("Date of Birth:", customer[5])
        else:
            print("Customer not found.")

    except Exception as e:
        print("Error searching customer:", e)

    finally:
        if cursor:
            cursor.close()
        connection.close()


# 4. Update customer details
def update_customer():
    customer_id = input("Enter customer ID to update: ")

    if not customer_id.isdigit():
        print("Please enter a valid customer ID.")
        return

    connection = get_connection()

    if connection is None:
        print("Database connection failed.")
        return

    cursor = None

    try:
        cursor = connection.cursor()

        cursor.execute(
            """
            SELECT name, phone, email, address, date_of_birth
            FROM customers
            WHERE customer_id = %s
            """,
            (int(customer_id),)
        )

        customer = cursor.fetchone()

        if not customer:
            print("Customer not found.")
            return

        print("\nCurrent details:", customer)
        print("Press Enter to keep an existing value.")

        name = input(f"Name [{customer[0]}]: ").strip()
        phone = input(f"Phone [{customer[1]}]: ").strip()
        email = input(f"Email [{customer[2] or ''}]: ").strip()
        address = input(f"Address [{customer[3] or ''}]: ").strip()
        dob = input(
            f"Date of birth [{customer[4] or ''}] (YYYY-MM-DD): "
        ).strip()

        # Keep old values when input is blank
        name = name or customer[0]
        phone = phone or customer[1]
        email = email or customer[2]
        address = address or customer[3]
        dob = dob or customer[4]

        if dob:
            from datetime import date
            try:
                date.fromisoformat(str(dob))
            except ValueError:
                print("Invalid date. Use YYYY-MM-DD.")
                return

        query = """
        UPDATE customers
        SET name = %s,
            phone = %s,
            email = %s,
            address = %s,
            date_of_birth = %s
        WHERE customer_id = %s
        """

        values = (
            name, phone, email, address, dob, int(customer_id)
        )

        cursor.execute(query, values)
        connection.commit()

        print("Customer updated successfully!")

    except Exception as e:
        connection.rollback()
        print("Error updating customer:", e)

    finally:
        if cursor:
            cursor.close()
        connection.close()



# Customer menu
def customer_menu():
    while True:
        print("\n===== CUSTOMER MANAGEMENT SYSTEM =====")
        print("1. Add Customer")
        print("2. View Customers")
        print("3. Search Customer")
        print("4. Update Customer")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_customer()
        elif choice == "2":
            view_customers()
        elif choice == "3":
            search_customer()
        elif choice == "4":
            update_customer()
        elif choice == "5":
            print("Returning to Main Menu...")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    customer_menu()
