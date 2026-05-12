import math
def getFloatInput(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value <= 0:
                print("Error: Value must be greater than zero. Please try again.")
            else:
                return value
        except ValueError:
            print("Error: Invalid input. Please enter a numeric value.")

def getGallonsOfPaint(fWallSquareFeet, fFeetPerGallon):
    return math.ceil(fWallSquareFeet / fFeetPerGallon)

def getLaborHours(fLaborHoursPerGallon, iTotalGallons):
    return fLaborHoursPerGallon * iTotalGallons

def getLaborCost(fLaborHoursPerGallon, iTotalGallons, fLaborChargePerHour):
    return getLaborHours(fLaborHoursPerGallon, iTotalGallons) * fLaborChargePerHour

def getPaintCost(iTotalGallons, fPaintPrice):
    return iTotalGallons * fPaintPrice

def getSalesTax(strState):
    tax_rates = {
        "CT": 0.06,
        "MA": 0.0625,
        "ME": 0.085,
        "NH": 0.0,
        "RI": 0.07,
        "VT": 0.06
    }
    return tax_rates.get(strState.upper(), 0.0)

def showCostEstimate(fWallSquareFeet, fPaintPrice, fFeetPerGallon, fLaborHoursPerGallon, fLaborChargePerHour, strState, strCustomerLastName):
    iTotalGallons = getGallonsOfPaint(fWallSquareFeet, fFeetPerGallon)
    fLaborHours = getLaborHours(fLaborHoursPerGallon, iTotalGallons)
    fLaborCost = getLaborCost(fLaborHoursPerGallon, iTotalGallons, fLaborChargePerHour)
    fPaintCost = getPaintCost(iTotalGallons, fPaintPrice)
    fTaxRate = getSalesTax(strState)
    fTaxAmount = (fPaintCost + fLaborCost) * fTaxRate
    fTotalCost = fPaintCost + fLaborCost + fTaxAmount

    output_lines = [
        f"Gallons of paint: {iTotalGallons}",
        f"Hours of labor: {fLaborHours:.1f}",
        f"Paint charges: ${fPaintCost:.2f}",
        f"Labor charges: ${fLaborCost:.2f}",
        f"Tax: ${fTaxAmount:.2f}",
        f"Total cost: ${fTotalCost:.2f}"
    ]

    print(f"State job is in: {strState.upper()}")
    print(f"Customer Last Name: {strCustomerLastName}")
    for line in output_lines:
        print(line)

    filename = f"{strCustomerLastName}_PaintJobOutput.txt"
    with open(filename, "w") as file:
        file.write(f"State job is in: {strState.upper()}\n")
        file.write(f"Customer Last Name: {strCustomerLastName}\n")
        for line in output_lines:
            file.write(line + "\n")

    print(f"File: {filename} was created.")

def main():
    fWallSquareFeet = getFloatInput("Enter wall space in square feet: ")
    fPaintPrice = getFloatInput("Enter paint price per gallon: ")
    fFeetPerGallon = getFloatInput("Enter feet per gallon: ")
    fLaborHoursPerGallon = getFloatInput("How many labor hours per gallon: ")
    fLaborChargePerHour = getFloatInput("Labor charge per hour: ")
    strState = input("State job is in (e.g., CT, MA): ").strip()
    strCustomerLastName = input("Customer Last Name: ").strip()

    showCostEstimate(fWallSquareFeet, fPaintPrice, fFeetPerGallon, fLaborHoursPerGallon, fLaborChargePerHour, strState, strCustomerLastName)

if __name__ == "__main__":
    main()
