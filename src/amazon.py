import requests
import os
#import stmplib #enables to send emails
from bs4 import BeautifulSoup
import csv

# This program takes an amazon link and prints you the name of the item with its 
# current price.
# 
# 
# ===== Features to Add ====
# *Add ability to store this information into a file(json). Excel sheet and other data 
# structures.
# *[x]Enter a search and return for the 1st result from the amazon site itself. 
# 

# Debug Amazon link
# debug_link1 = 'https://www.amazon.com/Zeee-Batteries-Connector-Helicopter-Quadcopter/dp/B0972RKJDS/ref=sr_1_1_sspa?dib=eyJ2IjoiMSJ9.5hKdpgWW2pJIzFBYoEmgISa8YfivcQIkJiiYH7x2uDDVHLid7O8FMbysu-IiGrTV9hhRztodkGYm1v_c0SOzA7sBpslljoajW1kCj6avS_PDuNKYYzuJpKRyp4mPv0USdpLwJTpxNjcMO9gtva-c87XNwc4VDWOStPAnDmwZX23MhzEFXPQhh_fY6AiIyXZ52Zeqn_nuGLBpAmiUckFK2n0x80Z715O2l6dRF8lLfshUfvs0z8KWsREoD_7WpLEC7UOd5UkGRmehhRPqj68_d3R9ptdWKicIisOgPpxyFQA.zND7HOSj5xD-rF-xX42SjraeFo7oWVYG6zbs4B1enRM&dib_tag=se&keywords=3s+lipo+battery&qid=1727061514&sr=8-1-spons&sp_csd=d2lkZ2V0TmFtZT1zcF9hdGY&psc=1'python -m venv <env_name>   

# google 'my user agent'
# the 'accept-language' will prevent Amazon from blocking this request
# b/c they block when detecting a bot
headers = {
    'user-agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/127.0.0.0 Safari/537.36 Edg/127.0.0.0',
    'accept-language': 'en-US,en;q=0.9',
}

line1 = "=================================="
line2 = "----------------------------------"
# generate menu options
def create_menu():
    print(line1+"""
URL Search...............1
Product Search...........2
Product Search 5.........3
Export Data TXT..........4
Export Data CSV..........5
Close Program...........'q'
"""+line1)
def check_price(url):
    page = requests.get(url, headers=headers, timeout=10)
    soup = BeautifulSoup(page.content, 'html.parser')

    title = soup.find(id="productTitle").get_text().strip()
    whole = soup.find(attrs="a-price-whole").get_text()
    decimal = soup.find(attrs="a-price-fraction").get_text()
    price = whole + decimal
    # format item name and cost
    string1 = "\nThe item is: "
    string2 = "The current price is: "
    print(string1 + title+"\n"+ string2 +price + "\17")
    data = [(title, price)]
    return data
# Function to get the first search result URL
def get_first_amazon_result(query):
    parsed = query.split(",")
    print(parsed)#debug
    search_url = f"https://www.amazon.com/s?k={query}"
    if len(parsed) > 1:
        high_price = parsed[1]
        search_url = search_url+"&high-price="+high_price
    
    response = requests.get(search_url, headers=headers, timeout=10)
    soup = BeautifulSoup(response.content, "html.parser")
    first_result = soup.find("a", class_="a-link-normal s-no-outline")
    # print(first_result)
    if first_result:
        return "https://amazon.com"+first_result["href"]
    return None
# function to return five resluts
def get_first_five_amazon_results(query):
    search_url = f"https://www.amazon.com/s?k={query}"
    response = requests.get(search_url, headers=headers, timeout=10)
    soup = BeautifulSoup(response.content, "html.parser")
    
    # Find all product links
    result_links = soup.find_all("a", class_="a-link-normal s-no-outline")
    
    # Extract up to 5 links
    links = []
    for link in result_links[:5]:
        href = link.get("href")
        if href:
            links.append("https://amazon.com" + href)
    
    return links   
# Implementation to send an email when the prices is below a set threshold
def send_mail():
    server = stmplib.SMTP('smtp.gmail.com', 587)
    server.ehlo()#establishes connection 
    server.starttls()#encrypts connection
    server.ehlo()

    server.login('ENTER THE USER', 'ENTER THE PASSWORD')

    subject = "Lipo 3d Batteries are is lower!"
    body = "Check the link for the lower prices! https://www.amazon.com/Zeee-Batteries-Connector-Helicopter-Quadcopter/dp/B0972RKJDS/ref=sr_1_1_sspa?dib=eyJ2IjoiMSJ9.5hKdpgWW2pJIzFBYoEmgISa8YfivcQIkJiiYH7x2uDDVHLid7O8FMbysu-IiGrTV9hhRztodkGYm1v_c0SOzA7sBpslljoajW1kCj6avS_PDuNKYYzuJpKRyp4mPv0USdpLwJTpxNjcMO9gtva-c87XNwc4VDWOStPAnDmwZX23MhzEFXPQhh_fY6AiIyXZ52Zeqn_nuGLBpAmiUckFK2n0x80Z715O2l6dRF8lLfshUfvs0z8KWsREoD_7WpLEC7UOd5UkGRmehhRPqj68_d3R9ptdWKicIisOgPpxyFQA.zND7HOSj5xD-rF-xX42SjraeFo7oWVYG6zbs4B1enRM&dib_tag=se&keywords=3s+lipo+battery&qid=1727061514&sr=8-1-spons&sp_csd=d2lkZ2V0TmFtZT1zcF9hdGY&psc=1"

    msg = f"subject: {subject}\n\n{body}"

    server.sendmail(
        'frommal',
        'to',
        msg
    )

    print("EMAIL SENT")

    server.quit()
# Function to export data into a text file
def export_data_txt():
    with open("amazon_data.txt", "w") as file:
        file.write("This is where the data will be stored")
# Function to export data into a spreadsheet
def export_data_csv(data):
    with open("amazon_data.csv", "w") as csv_file:
        writer = csv.writer(csv_file)
        writer.writerow(["Item", "Price"])
        # Write data rows here using writer.writerow([item, price])
        for item, price in data:
            writer.writerow([item, price])
        #file.write("This is where the data will be stored")
# Function to export data into a json file
def export_data_json():    
    with open("amazon_data.json", "w") as file:
        pass
        #file.write("This is where the data will be stored")
# main function to run the program
