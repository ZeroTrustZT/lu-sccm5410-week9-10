from selenium import webdriver
from datetime import datetime
from random import randint
import csv

times = {
    "asda": [],
    "sainsburys": []
}

def currateCSV():
    with open(f"{randint(1000,9999)}.csv", 'a') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(["Task Number", "asda", "sainsburys"])
        for x in range(0,3):
            writer.writerow([f"Task {x+1}", times["asda"][x], times["sainsburys"][x]])

def newPage(supermarket: str):
    if supermarket == "asda":
        driver = webdriver.Firefox()
        driver.get("https://www.asda.com/")
    elif supermarket == "sainsburys":
        driver = webdriver.Firefox()
        driver.get("https://www.sainsburys.co.uk/gol-ui/groceries")
    return driver

def asda():
    asdaItems = [
        "https://www.asda.com/groceries/product/sharing-chocolate-bars/cadbury-dairy-milk-chocolate-bar-180-g/7272395",
        ["https://www.asda.com/groceries/product/frozen-thin-crust-pizza/just-essentials-by-asda-just-essentials-pepperoni-pizza-314g/6528609", "https://www.asda.com/groceries/product/frozen-thin-crust-pizza/just-essentials-by-asda-just-essentials-cheese-tomato-pizza-314g/6528607"],
        "https://www.asda.com/groceries/chilled-food/cheese/cheddar-regional-cheese",
    ]
    for x in range(len(asdaItems)):
        input("Waiting for confirmation")
        driver = newPage("asda")

        print("START")

        startTime = datetime.now()
        if x == 1:
            while True:
                if driver.current_url in asdaItems[1]:
                    endTime = datetime.now()
                    times["asda"].append({endTime - startTime})
                    driver.close()
                    break
        else:
            while True:
                if driver.current_url == asdaItems[x]:
                    endTime = datetime.now()
                    times["asda"].append({endTime - startTime})
                    driver.close()
                    break





def sainsburys():
    sainsburysItems = [
        "https://www.sainsburys.co.uk/groceries/product/cadbury-dairy-milk-180g-classic-chocolate-bar",
        ["https://www.sainsburys.co.uk/groceries/product/stamford-street-co-306g-cheese-tomato-pizza", "https://www.sainsburys.co.uk/groceries/product/stamford-street-co-305g-pepperoni-pizza"],
        "https://www.sainsburys.co.uk/groceries/browse/chilled-food/cheese/cheddar/"
    ]
    for x in range(len(sainsburysItems)):
        input("Waiting for confirmation")
        driver = newPage("sainsburys")

        startTime = datetime.now()
        if x == 1:
            while True:
                if driver.current_url in sainsburysItems[1]:
                    endTime = datetime.now()
                    times["sainsburys"].append({endTime - startTime})
                    driver.close()
                    break

        else:
            while True:
                if sainsburysItems[x] in driver.current_url:
                    endTime = datetime.now()
                    times["sainsburys"].append({endTime - startTime})
                    driver.close()
                    break

if __name__ == "__main__":
    startingNumber = int(input("Enter starting number 1 or 2:\n>>> "))
    if startingNumber == 1:
        asda()
        sainsburys()
    else:
        sainsburys()
        asda()
    currateCSV()