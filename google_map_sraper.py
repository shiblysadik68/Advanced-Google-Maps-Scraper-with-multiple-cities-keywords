from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pandas as pd
import re
import time

def setup_driver():
    # Open Google Maps in Chrome
    driver = webdriver.Chrome ()
    driver.get("https://www.google.com/maps/?hl=en")
    return driver


def search_places(driver, query):
     # Search a query on Google Maps
    search_input = driver.find_element(By.XPATH, "//input[@name = 'q']")
    
    search_input.clear()

    search_input.send_keys(query)
    search_input.send_keys(Keys.ENTER)
    time.sleep(5)

def scroll_and_collect (driver, max_scroll = 30):
    # Scroll results and collect business cards
    wait = WebDriverWait(driver, 20)
    scrollable = wait.until(EC.presence_of_element_located((By.XPATH, "//div[@role='feed']")))
    scroll_cout = 0


    while True:
        driver.execute_script("arguments[0].scrollTop += 1000",scrollable)
        time.sleep(5)
        scroll_cout += 1
        business_cards = driver.find_elements(By.XPATH, "//div[@role = 'article']")
                            
        if scroll_cout >= max_scroll:
            print("Cant Scroll any more")
            break

    return business_cards



def save_to_excel(all_data, filename ="google_map_resullt.csv"):
    # Save scraped data to CSV
    df = pd.DataFrame(all_data)
    df.to_csv(filename, index=False)


def get_user_inputs():
    # Get cities and keywords from user
    cities_name = input("Enter you cities name: ")
    cities = []
    for city in cities_name.split(';'):
        cities.append(city.strip())
        
  

    search_keyword = input("Enter you search query: ")
    keyword = []
    for serach_query in search_keyword.split(','):
        keyword.append(serach_query.strip())

    return cities, keyword
        


def combina_inputs(cities, keyword, driver):
    # Loop through all city + keyword combinations and scrape
    for city in cities:
        for kw in keyword:
            query = f"{kw} in {city}"
            print(f"searching {query}:")
            search_places(driver, query)
            business_cards = scroll_and_collect(driver, max_scroll= 1)
            print(f"Result found: {len(business_cards)} businesses")


            all_links = []
            for card in business_cards:
                try:
                    card_text = card.text.split('\n')
                    name = card_text[0] if len(card_text) > 0 else "N/A"
                    rating = card_text[1].split('(')[0] if len(card_text) > 1 else "N/A"
                    address= "N/A"
                    for text in card_text:
                            if '·' in text:
                                address = text
                                break

                    
                    raw_address = re.sub(r'^.*·\s*', '', address).strip()
                    link = card.find_element(By.XPATH, ".//a[@href]").get_attribute("href")


                    all_links.append({
                        "Name" : name,
                        "Rating" : rating,
                        "Address" : raw_address,
                        "link": link
                    })

                except:
                    continue
        
            print(f"Collected {len(all_links)} links")


            all_data = []
            for item in all_links:
                try:
                    driver.get(item["link"])
                    time.sleep(4)

                    try:
                        phone = driver.find_element(By.XPATH, "//button[contains(@data-item-id, 'phone')]").get_attribute("aria-label").replace("Phone: ", "").strip()

                    except:
                        phone = "N/A"

                    try:
                        address = driver.find_element(By.XPATH, "//button[contains(@data-item-id, 'address')]").get_attribute("aria-label").replace("Address: ", "").strip()

                    except:
                        address = "N/A"


                    try:
                        websites = driver.find_element(By.XPATH, "//a[contains(@data-item-id, 'authority')]").get_attribute("href")

                    except:
                        websites = "N/A"

                    all_data.append({
                        "Name": item["Name"],
                        "Rating": item["Rating"],
                        "Address": address,
                        "Phone": phone,
                        "websites": websites,
                        "city" : city,
                        "keyword": kw
                    })

                except:
                    continue


            filename = f"{query.replace(' ', '_')}.csv"
            save_to_excel(all_data, filename=filename)
            print(f"scraping Done. save to : {filename}")

cities, keywords = get_user_inputs()
driver = setup_driver()
combina_inputs(cities, keywords, driver)
