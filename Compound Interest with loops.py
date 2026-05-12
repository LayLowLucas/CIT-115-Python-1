# Compound Interest Calculator with Loops and Input Validation
# Author: Lucas Monska
# Date: 4/2/2026
# This program calculates compound interest monthly and predicts months to reach a goal.

def get_positive_float(prompt, allow_zero=False):
    """
    Prompt user for a float input.
    If allow_zero is False, input must be > 0.
    If allow_zero is True, input must be >= 0.
    Repeats until valid input is entered.
    """
    while True:
        try:
            strInput = input(prompt)
            dblValue = float(strInput)
            if allow_zero:
                if dblValue < 0:
                    print("Input must be 0 or greater. Please try again.")
                else:
                    return dblValue
            else:
                if dblValue <= 0:
                    print("Input must be a positive number greater than zero. Please try again.")
                else:
                    return dblValue
        except ValueError:
            print("Input must be a numeric value. Please try again.")

def get_positive_int(prompt):
    """
    Prompt user for a positive integer input.
    Repeats until valid input is entered.
    """
    while True:
        try:
            strInput = input(prompt)
            intValue = int(strInput)
            if intValue <= 0:
                print("Input must be a positive integer greater than zero. Please try again.")
            else:
                return intValue
        except ValueError:
            print("Input must be an integer. Please try again.")

def main():
    # Prompt user for inputs with validation
    dblDeposit = get_positive_float("What is the Original Deposit (positive value): ")
    dblInterestRatePercent = get_positive_float("What is the Interest Rate (positive value): ")
    intNumMonths = get_positive_int("What is the Number of Months (positive value): ")
    dblGoal = get_positive_float("What is the Goal Amount (can enter 0 but not negative): ", allow_zero=True)

    # Convert annual interest rate percentage to monthly decimal rate
    dblMonthlyInterestRate = (dblInterestRatePercent / 100) / 12

    # Initialize account balance for monthly compounding
    dblAccountBalance = dblDeposit

    print()  # Blank line for readability

    # Loop to calculate compound interest for each month and output balance
    for intMonth in range(1, intNumMonths + 1):
        dblInterestForMonth = dblAccountBalance * dblMonthlyInterestRate
        dblAccountBalance += dblInterestForMonth
        print(f"Month: {intMonth:<3} Account Balance is: ${dblAccountBalance:,.2f}")

    # Loop to predict how many months to reach the goal amount
    if dblGoal > 0:
        dblCompoundedBalance = dblDeposit
        intMonthsToGoal = 0
        while dblCompoundedBalance < dblGoal:
            dblCompoundedBalance += dblCompoundedBalance * dblMonthlyInterestRate
            intMonthsToGoal += 1
        print()
        print(f"It will take: {intMonthsToGoal:,} months to reach the goal of ${dblGoal:,.2f}")

if __name__ == "__main__":
    main()
