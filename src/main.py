import amazon
import os

line1 = "=================================="
line2 = "----------------------------------"
# generate menu options
def create_menu():
    print(line1+"""
URL Search...............1
Product Search...........2
Export Data TXT..........3
Export Data CSV..........4
Close Program...........'q'
"""+line1)
def print_format(text):
    print(line2)
    print(text)
    print(line2)
def main():
    while True:
        create_menu()
        user_option = input("Choose an option: ")
        # Enter amazon URL  
        if user_option == "1":
            user_url = input("\nEnter the URL of the Amazon the item you'd like to scrape: \n")
            amazon_url = "www.amazon.com"
            if amazon_url in user_url:
                amazon.check_price(user_url)
            else:
                print("you must enter a existing product from the Amazon website\n")
        # search amazon for product
        elif user_option == "2":
            print_format("format: (item, high-price limit, number of results)")
            query = input("what are you looking for?\n")
            # Open the first search result in the web browser
            print("\nsearching...\n")
            products_url = amazon.get_products(query)
            results = amazon.check_price(products_url)
            amazon.print_items(results)
        # export data into a text file
        elif user_option == "3":
            print_format("format: (item, high-price limit, number of results)")
            query = input("what are you looking for?\n")
            print("\nsearching...\n")
            result_url = amazon.get_products(query)
            print(amazon.check_price(result_url))
            amazon.export_data_txt(amazon.check_price(result_url))
        # export data into a csv file
        elif user_option == "4":
            print_format("format: (item, high-price limit, number of results)")
            query = input("what are you looking for?\n")
            print("\nsearching...\n")
            result_url = amazon.get_products(query)
            print("DEBUG")
            print(amazon.check_price(result_url))
            amazon.export_data_csv(amazon.check_price(result_url))
        # close program
        elif user_option == "q":
            os.system('cls||clear')
            print("closing program...")
            break
# Call main function
if __name__ == "__main__":
    main()