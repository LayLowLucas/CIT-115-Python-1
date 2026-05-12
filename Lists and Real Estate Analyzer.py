# Name: Lucas Monska
# Assignment: Real Estate with Lists
# Reflection: 
# 1. I enjoyed how this assignment helped me understand the practical use of lists in organizing and managing data efficiently
# 2. I initially struggled with understanding how to manipulate lists, especially when it came to adding, removing, or updating elements.
# 3. A list is a collection of items that are ordered and changeable. Lists allow you to store multiple values in a single variable, and each item in the list can be accessed by its index.

def getFloatInput(strPromptBLC):
    """
    Prompts the user with strPromptBLC and returns a validated float > 0.
    Repeats until valid numeric input is entered.
    """
    while True:
        strInputBLC = input(strPromptBLC)
        try:
            fltValueBLC = float(strInputBLC)
            if fltValueBLC > 0:
                return fltValueBLC
            else:
                print("Input a number that is greater than 0.")
        except ValueError:
            print("Input a number that is greater than 0.")

def getMedian(lstValuesBLC):
    """
    Calculates and returns the median of the list lstValuesBLC.
    Does not use Python's built-in statistics module.
    """
    nBLC = len(lstValuesBLC)
    sortedListBLC = sorted(lstValuesBLC)
    midBLC = nBLC // 2

    if nBLC % 2 == 1:
        # Odd number of entries: median is middle value
        medianBLC = float(sortedListBLC[midBLC])
    else:
        # Even number of entries: average of two middle values
        medianBLC = (sortedListBLC[midBLC - 1] + sortedListBLC[midBLC]) / 2

    return medianBLC

def main():
    lstSalesBLC = []
    while True:
        # Input property sales value
        fltSaleBLC = getFloatInput("Enter property sales value: ")
        lstSalesBLC.append(fltSaleBLC)

        # Validation loop for Y/N input
        while True:
            strContinueBLC = input("Enter another value Y or N: ").strip().upper()
            if strContinueBLC in ('Y', 'N'):
                break
            print("Please enter Y or N only.")

        if strContinueBLC == 'N':
            break

    # Sort list from smallest to largest
    lstSalesBLC.sort()
    print()

    # Output sorted list formatted as currency
    for i, fltValBLC in enumerate(lstSalesBLC, start=1):
        print(f"Property {i} $ {fltValBLC:,.2f}")

    # Perform calculations
    fltMinBLC = min(lstSalesBLC)
    fltMaxBLC = max(lstSalesBLC)
    fltTotalBLC = sum(lstSalesBLC)
    fltAverageBLC = fltTotalBLC / len(lstSalesBLC)
    fltMedianBLC = getMedian(lstSalesBLC)
    fltCommissionBLC = fltTotalBLC * 0.03

    # Output analytics formatted as currency
    print(f"{'Minimum:':<12} $ {fltMinBLC:,.2f}")
    print(f"{'Maximum:':<12} $ {fltMaxBLC:,.2f}")
    print(f"{'Total:':<12} $ {fltTotalBLC:,.2f}")
    print(f"{'Average:':<12} $ {fltAverageBLC:,.2f}")
    print(f"{'Median:':<12} $ {fltMedianBLC:,.2f}")
    print(f"{'Commission:':<12} $ {fltCommissionBLC:,.2f}")

if __name__ == "__main__":
    main()
