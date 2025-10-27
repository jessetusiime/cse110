"""
Author: Jesse Tusiime
Description: Temperature Converter
"""

temp_f = float(input("What is the temperature in Fahrenheit? "))
temp_c = (temp_f - 32) * 5 / 9
print(f"The temeperature in celsius is {temp_c:.1f} degrees.")