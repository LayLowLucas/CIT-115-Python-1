def calculate_compound_interest(principal, rate, comp_per_year, years):
    """
    Calculate compound interest.
    principal: initial amount (float)
    rate: annual interest rate in percentage (float)
    comp_per_year: compounding times per year (int)
    years: term in years (float)
    """
    # Convert rate from percentage to decimal
    rate_decimal = rate / 100.0
    
    # Compound interest formula
    amount = principal * (1 + rate_decimal / comp_per_year) ** (comp_per_year * years)
    
    return amount

try:
    # Get user input with validation
    principal = float(input("Enter the principal amount: "))
    rate = float(input("Enter the annual interest rate): "))
    comp_per_year = int(input("Enter the number of times interest is compounded per year: "))
    years = float(input("Enter the term in years: "))

    # Calculate final amount
    final_amount = calculate_compound_interest(principal, rate, comp_per_year, years)
    interest_earned = final_amount - principal

    # Display results
    print(f"\nFinal Amount after {years} years: ${final_amount:,.2f}")
    print(f"Total Interest Earned: ${interest_earned:,.2f}")

except ValueError as e:
    print(f"Input Error: {e}")
except Exception as e:
    print(f"An unexpected error occurred: {e}")
