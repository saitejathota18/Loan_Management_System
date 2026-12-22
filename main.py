
import customer
import loan
import emi
import payment
import reports


def main_menu():
    while True:
        print("\n===================================")
        print("     LOAN MANAGEMENT SYSTEM")
        print("===================================")
        print("1. Customer Management")
        print("2. Loan Management")
        print("3. EMI Management")
        print("4. Payment Management")
        print("5. Reports")
        print("6. Exit")
        print("===================================")

        choice = input("Enter your choice (1-6): ")

        if choice == "1":
            customer.customer_menu()

        elif choice == "2":
            loan.loan_menu()

        elif choice == "3":
            emi.emi_menu()

        elif choice == "4":
            payment.payment_menu()

        elif choice == "5":
            reports.reports_menu()

        elif choice == "6":
            print("Thank you for using Loan Management System!")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main_menu()
