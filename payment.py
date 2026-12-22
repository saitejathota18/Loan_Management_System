
from db import get_connection
from datetime import date


def view_pending_emis():
    conn = get_connection()
    cursor = conn.cursor()

    try:
        loan_id = int(input("Enter Loan ID: "))

        cursor.execute(
            """
            SELECT emi_id, emi_number, emi_date, emi_amount, status
            FROM loan_emis
            WHERE loan_id = %s AND status = 'Due'
            ORDER BY emi_number
            """,
            (loan_id,)
        )

        records = cursor.fetchall()

        if not records:
            print("No pending EMIs found.")
        else:
            print("\n--- Pending EMIs ---")
            for row in records:
                print(
                    "EMI ID:", row[0],
                    "| EMI Number:", row[1],
                    "| Due Date:", row[2],
                    "| Amount:", row[3]
                )

    except Exception as e:
        print("Error:", e)

    finally:
        cursor.close()
        conn.close()


def make_payment():
    conn = get_connection()
    cursor = conn.cursor()

    try:
        loan_id = int(input("Enter Loan ID: "))
        emi_id = int(input("Enter EMI ID: "))

        conn.start_transaction()

        cursor.execute(
            """
            SELECT emi_amount, status
            FROM loan_emis
            WHERE emi_id = %s AND loan_id = %s
            FOR UPDATE
            """,
            (emi_id, loan_id)
        )

        emi = cursor.fetchone()

        if emi is None:
            conn.rollback()
            print("EMI not found.")
            return

        if emi[1] != "Due":
            conn.rollback()
            print("This EMI is not pending.")
            return

        amount_paid = float(input("Enter Payment Amount: "))

        if amount_paid <= 0 or round(amount_paid, 2) != round(float(emi[0]), 2):
            conn.rollback()
            print("Enter the full EMI amount:", emi[0])
            return

        payment_mode = input("Enter Payment Mode (Cash/UPI/Bank Transfer): ").strip()

        if not payment_mode:
            conn.rollback()
            print("Payment mode cannot be empty.")
            return

        cursor.execute(
            """
            INSERT INTO payments
            (loan_id, emi_id, payment_date, amount_paid,
             payment_mode, transaction_id)
            VALUES (%s, %s, %s, %s, %s, NULL)
            """,
            (loan_id, emi_id, date.today(), amount_paid, payment_mode)
        )

        payment_id = cursor.lastrowid
        transaction_id = "TXN" + str(payment_id)

        cursor.execute(
            """
            UPDATE payments
            SET transaction_id = %s
            WHERE payment_id = %s
            """,
            (transaction_id, payment_id)
        )

        cursor.execute(
            """
            UPDATE loan_emis
            SET status = 'Paid'
            WHERE emi_id = %s AND loan_id = %s
            """,
            (emi_id, loan_id)
        )

        conn.commit()

        print("\nPayment recorded successfully!")
        print("Amount Paid: Rs.", round(amount_paid, 2))
        print("Transaction ID:", transaction_id)
        print("EMI Status: Paid")

    except ValueError:
        conn.rollback()
        print("Please enter valid numeric values.")

    except Exception as e:
        conn.rollback()
        print("Payment failed:", e)

    finally:
        cursor.close()
        conn.close()


def view_payment_history():
    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute(
            """
            SELECT payment_id, loan_id, emi_id, payment_date,
                   amount_paid, payment_mode, transaction_id
            FROM payments
            ORDER BY payment_id
            """
        )

        records = cursor.fetchall()

        if not records:
            print("No payments found.")
        else:
            print("\n--- Payment History ---")
            for row in records:
                print(
                    "\nPayment ID:", row[0],
                    "\nLoan ID:", row[1],
                    "\nEMI ID:", row[2],
                    "\nPayment Date:", row[3],
                    "\nAmount Paid:", row[4],
                    "\nPayment Mode:", row[5],
                    "\nTransaction ID:", row[6]
                )

    except Exception as e:
        print("Error:", e)

    finally:
        cursor.close()
        conn.close()



def payment_menu():
    while True:
        print("\n===== PAYMENT MANAGEMENT =====")
        print("1. View Pending EMIs")
        print("2. Make Payment")
        print("3. View Payment History")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            view_pending_emis()
        elif choice == "2":
            make_payment()
        elif choice == "3":
            view_payment_history()
        elif choice == "4":
            print("Returning to Main Menu...")
            break
        else:
            print("Invalid choice!")


if __name__ == "__main__":
    payment_menu()
