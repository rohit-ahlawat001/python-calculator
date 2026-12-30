import webbrowser   #For the open in Browser
from urllib.parse import quote_plus    #For the search Query
import os 
import time

def moduleImport():
    return "Python module file working fine"

# def openYoutube(search_query):
#     if search_query.strip().lower() in ("youtube", "open youtube"): #UserQuery lower and no extra space
#         url = "https://www.youtube.com/"
#     else:
#         # url = "https://www.youtube.com/results?search_query=" + quote_plus(search_query)
#         url = "https://www.youtube.com/"
#     return webbrowser.open(url)

def open_calculator(exp):
    os.startfile("calc.exe")
    result = eval(exp)
    time.sleep(1.5)
    os.system("taskkill /f /im CalculatorApp.exe >nul 2>&1")
    return result