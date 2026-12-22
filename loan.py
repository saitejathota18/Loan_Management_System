
from db import get_connection


def calculate_emi(principal, annual_rate, months):
    monthly_rate = annual_rate / 12 / 100

    if monthly_rate == 0:
        return principal / months

    emi = (
        principal * monthly_rate * (1 + monthly_rate) ** months
        / ((1 + monthly_rate) ** months - 1)
    )

    return emi


def create_loan():
    conn = get_connection()
    cursor = conn.cursor()

    try:
        customer_id = int(input("Enter Customer ID: "))

        cursor.execute(
            "SELECT name FROM customers WHERE customer_id = %s",
            (customer_id,)
        )

        customer = cursor.fetchone()

        if customer is None:
            print("Customer ID not found!")
            return

        print("Customer Name:", customer[0])

        
        print("\n====== SELECT LOAN TYPE ======")
        print("1. Personal Loan")
        print("2. Home Loan")
        print("3. Vehicle Loan")
        print("4. Education Loan")
        print("5. Business Loan")
        print("6. Gold Loan")
        print("7. Agriculture Loan")

        choice = input("Enter your choice (1-7): ")

        if choice == "1":
            loan_type = "Personal"
        elif choice == "2":
            loan_type = "Home"
        elif choice == "3":
            loan_type = "Vehicle"
        elif choice == "4":
            loan_type = "Education"
        elif choice == "5":
            loan_type = "Business"
        elif choice == "6":
            loan_type = "Gold"
        elif choice == "7":
            loan_type = "Agriculture"
        else:
            print("Invalid loan type. Please try again.")
            return

        principal = float(input("Enter Loan Amount: "))
        rate = float(input("Enter Annual Interest Rate (%): "))
        months = int(input("Enter Tenure in Months: "))
        loan_date = input("Enter Disbursement Date (YYYY-MM-DD): ")

        if principal <= 0 or rate < 0 or months <= 0:
            print("Invalid loan amount, interest rate, or tenure.")
            return

        emi = calculate_emi(principal, rate, months)

        cursor.execute(
            """
            INSERT INTO loans
            (customer_id, loan_type, principal_amount, interest_rate,
             tenure_months, disbursement_date, status)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
            """,
            (
                customer_id, loan_type, principal, rate,
                months, loan_date, "Approved"
            )
        )

        conn.commit()

        print("\nLoan created successfully!")
        print("Monthly EMI: Rs.", round(emi, 2))
        print("Total Repayment: Rs.", round(emi * months, 2))
        print("Total Interest: Rs.", round(emi * months - principal, 2))

    except ValueError:
        print("Invalid input. Enter valid numbers and date.")

    except Exception as e:
        conn.rollback()
        print("Error:", e)

    finally:
        cursor.close()
        conn.close()


def view_loans():
    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute(
            """
            SELECT l.loan_id, c.name, l.loan_type,
                   l.principal_amount, l.interest_rate,
                   l.tenure_months, l.disbursement_date, l.status
            FROM loans l
            JOIN customers c ON l.customer_id = c.customer_id
            ORDER BY l.loan_id
            """
        )

        loans = cursor.fetchall()

        if not loans:
            print("No loans found.")
        else:
            for loan in loans:
                print("\nLoan ID:", loan[0])
                print("Customer:", loan[1])
                print("Loan Type:", loan[2])
                print("Amount:", loan[3])
                print("Interest Rate:", str(loan[4]) + "%")
                print("Tenure:", loan[5], "months")
                print("Disbursement Date:", loan[6])
                print("Status:", loan[7])

    except Exception as e:
        print("Error:", e)

    finally:
        cursor.close()
        conn.close()



def loan_menu():
    while True:
        print("\n===== LOAN MANAGEMENT =====")
        print("1. Create Loan")
        print("2. View Loans")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            create_loan()
        elif choice == "2":
            view_loans()
        elif choice == "3":
            print("Returning to Main Menu...")
            break
        else:
            print("Invalid choice!")


if __name__ == "__main__":
    loan_menu()

