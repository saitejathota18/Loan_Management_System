
from db import get_connection


def view_all_loans():
    conn = get_connection()
    cursor = conn.cursor()

    query = """
        SELECT loan_id, customer_id, loan_type,
               principal_amount, interest_rate,
               tenure_months, status
        FROM loans
        ORDER BY loan_id
    """

    cursor.execute(query)
    loans = cursor.fetchall()

    print("\n========== ALL LOANS ==========")

    if not loans:
        print("No loans found.")
    else:
        for loan in loans:
            print("-" * 45)
            print("Loan ID       :", loan[0])
            print("Customer ID   :", loan[1])
            print("Loan Type     :", loan[2])
            print("Principal     : Rs.", loan[3])
            print("Interest Rate :", loan[4], "%")
            print("Tenure        :", loan[5], "months")
            print("Status        :", loan[6])

    cursor.close()
    conn.close()


def view_all_payments():
    conn = get_connection()
    cursor = conn.cursor()

    query = """
        SELECT payment_id, transaction_id, loan_id,
               emi_id, amount_paid, payment_date, payment_mode
        FROM payments
        ORDER BY payment_id
    """

    cursor.execute(query)
    payments = cursor.fetchall()

    print("\n========== ALL PAYMENTS ==========")

    if not payments:
        print("No payment records found.")
    else:
        for payment in payments:
            print("-" * 45)
            print("Payment ID     :", payment[0])
            print("Transaction ID :", payment[1])
            print("Loan ID        :", payment[2])
            print("EMI ID         :", payment[3])
            print("Amount Paid    : Rs.", payment[4])
            print("Payment Date   :", payment[5])
            print("Payment Mode   :", payment[6])

    cursor.close()
    conn.close()


def reports_menu():
    while True:
        print("\n====== REPORTS MENU ======")
        print("1. View All Loans")
        print("2. View All Payments")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            view_all_loans()
        elif choice == "2":
            view_all_payments()
        elif choice == "3":
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    reports_menu()
