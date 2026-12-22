
from db import get_connection
from datetime import date
import calendar


def generate_emi_schedule():
    conn = get_connection()
    cursor = conn.cursor()

    try:
        loan_id = int(input("Enter Loan ID: "))

        cursor.execute(
            """
            SELECT principal_amount, interest_rate,
                   tenure_months, disbursement_date
            FROM loans
            WHERE loan_id = %s
            """,
            (loan_id,)
        )

        loan = cursor.fetchone()

        if loan is None:
            print("Loan ID not found!")
            return

        principal = float(loan[0])
        annual_rate = float(loan[1])
        months = int(loan[2])
        start_date = loan[3]

        monthly_rate = annual_rate / 12 / 100

        if monthly_rate == 0:
            emi = principal / months
        else:
            emi = (
                principal * monthly_rate * (1 + monthly_rate) ** months
                / ((1 + monthly_rate) ** months - 1)
            )

        # Prevent duplicate schedule generation
        cursor.execute(
            "SELECT COUNT(*) FROM loan_emis WHERE loan_id = %s",
            (loan_id,)
        )

        if cursor.fetchone()[0] > 0:
            print("EMI schedule already exists for this loan!")
            return

        balance = principal

        for number in range(1, months + 1):
            interest = round(balance * monthly_rate, 2)

            if number == months:
                principal_due = round(balance, 2)
                emi_amount = round(principal_due + interest, 2)
            else:
                emi_amount = round(emi, 2)
                principal_due = round(emi_amount - interest, 2)

            balance = round(balance - principal_due, 2)

            # Calculate monthly due date from disbursement date
            total_months = start_date.month - 1 + number
            year = start_date.year + total_months // 12
            month = total_months % 12 + 1

            day = min(
                start_date.day,
                calendar.monthrange(year, month)[1]
            )

            emi_date = date(year, month, day)

            cursor.execute(
                """
                INSERT INTO loan_emis
                (loan_id, emi_number, emi_date, principal_due,
                 interest_due, emi_amount, balance_amount, status)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
                """,
                (
                    loan_id, number, emi_date,
                    principal_due, interest, emi_amount,
                    max(balance, 0), "Due"
                )
            )

        conn.commit()
        print("EMI schedule generated successfully!")
        print("Loan ID:", loan_id)
        print("Number of EMIs:", months)
        print("Monthly EMI (approximately): Rs.", round(emi, 2))

    except ValueError:
        conn.rollback()
        print("Please enter a valid Loan ID.")

    except Exception as e:
        conn.rollback()
        print("Error:", e)

    finally:
        cursor.close()
        conn.close()


def view_emi_schedule():
    conn = get_connection()
    cursor = conn.cursor()

    try:
        loan_id = int(input("Enter Loan ID: "))

        cursor.execute(
            """
            SELECT emi_number, emi_date, principal_due,
                   interest_due, emi_amount, balance_amount, status
            FROM loan_emis
            WHERE loan_id = %s
            ORDER BY emi_number
            """,
            (loan_id,)
        )

        records = cursor.fetchall()

        if not records:
            print("No EMI schedule found for this loan.")
            return

        print("\n--- EMI Schedule ---")

        for row in records:
            print(
                "\nEMI Number:", row[0],
                "\nDue Date:", row[1],
                "\nPrincipal:", row[2],
                "\nInterest:", row[3],
                "\nEMI Amount:", row[4],
                "\nRemaining Balance:", row[5],
                "\nStatus:", row[6]
            )

    except ValueError:
        print("Please enter a valid Loan ID.")

    except Exception as e:
        print("Error:", e)

    finally:
        cursor.close()
        conn.close()



def emi_menu():
    while True:
        print("\n===== EMI MANAGEMENT =====")
        print("1. Generate EMI Schedule")
        print("2. View EMI Schedule")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            generate_emi_schedule()
        elif choice == "2":
            view_emi_schedule()
        elif choice == "3":
            print("Returning to Main Menu...")
            break
        else:
            print("Invalid choice!")


if __name__ == "__main__":
    emi_menu()

