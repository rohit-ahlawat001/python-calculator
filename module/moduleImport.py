import webbrowser   #For the open in Browser
from urllib.parse import quote_plus    #For the search Query
import os 
import time

def moduleImport():
    return "Python module file working fine"

def openYoutube(search_query):
    if search_query.strip().lower() in ("youtube", "open youtube"): #UserQuery lower and no extra space
        url = "https://www.youtube.com/"
    else:
        # url = "https://www.youtube.com/results?search_query=" + quote_plus(search_query)
        url = "https://www.youtube.com/"
    return webbrowser.open(url)

def openYoutune(exp):
    os.startfile("calc.exe")