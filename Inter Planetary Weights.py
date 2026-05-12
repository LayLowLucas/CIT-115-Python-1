# Name: Lucas Monska
# Assignment: Planetary Weights
# Reflection:
# - What I liked about this assignment: Practicing constants and formatting output.
# - What I struggled with: Aligning output exactly as required.
# - How I used Python formatting: Used format specifiers to align and set decimal places.
# - Three things learned:
#   1. Using named constants for fixed values.
#   2. Converting input strings to floats for calculations.
#   3. Formatting output for neat alignment.

# Named constants for surface gravity factors
fMERCURY_GRAVITY = 0.38
fVENUS_GRAVITY = 0.91
fMOON_GRAVITY = 0.165
fMARS_GRAVITY = 0.38
fJUPITER_GRAVITY = 2.34
fSATURN_GRAVITY = 0.93
fURANUS_GRAVITY = 0.92
fNEPTUNE_GRAVITY = 1.12
fPLUTO_GRAVITY = 0.066

# Prompt user for name and Earth weight
sName = input("What is your name? ")
fEarthWeight = float(input("What is your weight? "))

# Calculate weights on each planet
fMercuryWeight = fEarthWeight * fMERCURY_GRAVITY
fVenusWeight = fEarthWeight * fVENUS_GRAVITY
fMoonWeight = fEarthWeight * fMOON_GRAVITY
fMarsWeight = fEarthWeight * fMARS_GRAVITY
fJupiterWeight = fEarthWeight * fJUPITER_GRAVITY
fSaturnWeight = fEarthWeight * fSATURN_GRAVITY
fUranusWeight = fEarthWeight * fURANUS_GRAVITY
fNeptuneWeight = fEarthWeight * fNEPTUNE_GRAVITY
fPlutoWeight = fEarthWeight * fPLUTO_GRAVITY

# Display formatted output
print(f"\nHello {sName}")
print("Here are your weights on our Solar System's planets:")
print(f"{'Mercury:':<12}{fMercuryWeight:10.2f}")
print(f"{'Venus:':<12}{fVenusWeight:10.2f}")
print(f"{'Moon:':<12}{fMoonWeight:10.2f}")
print(f"{'Mars:':<12}{fMarsWeight:10.2f}")
print(f"{'Jupiter:':<12}{fJupiterWeight:10.2f}")
print(f"{'Saturn:':<12}{fSaturnWeight:10.2f}")
print(f"{'Uranus:':<12}{fUranusWeight:10.2f}")
print(f"{'Neptune:':<12}{fNeptuneWeight:10.2f}")
print(f"{'Pluto:':<12}{fPlutoWeight:10.2f}")
