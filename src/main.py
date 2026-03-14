import amazon
import os

def main():
    while True:
        amazon.create_menu()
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
            print("-------------------------------")
            print("format: (item, high-price limit)")
            print("-------------------------------")
            query = input("what are you looking for?\n")

            # Open the first search result in the web browser
            print("\nsearching...\n")

            first_result_url = amazon.get_first_amazon_result(query)
            amazon.check_price(first_result_url)
        elif user_option == "3":
            query = input("what are you looking for?\n")
            # Open the first five search results in the web browser
            print("\nsearching...\n")
            five_results = amazon.get_first_five_amazon_results(query)
            for url in five_results:
             amazon.check_price(url)
        elif user_option == "5":
            print("-------------------------------")
            print("format: (item, high-price limit)")
            print("-------------------------------")
            query = input("what are you looking for?\n")
            print("\nsearching...\n")
            result_url = amazon.get_first_amazon_result(query)
            print("DEBUG")
            print(amazon.check_price(result_url))
            amazon.export_data_csv(amazon.check_price(result_url))
        # close program
        elif user_option == "q":
            os.system('cls||clear')
            print("closing program...")
            break
# Call main function
main()