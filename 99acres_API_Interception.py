from playwright.sync_api import sync_playwright
from playwright_stealth import Stealth
import time
from colorama import Fore, Style, init
init(autoreset=True)
import json

#https://www.99acres.com/api-aggregator/srp/search?bedroom_num=2&budget_min=3&platform=DESKTOP&moduleName=GRAILS_SRP&workflow=GRAILS_SRP&page_size=25&page=1&reraType=RERA%20%7C%20HIRA&city=25&preference=S&res_com=R&rera_type=RERA%20%7C%20HIRA&seoUrlType=DEFAULT&recomGroupType=VSP&pageName=SRP&groupByConfigurations=true&lazy=true

#organise everything in a function
def main():
    #Now starts the real part
    with Stealth().use_sync(sync_playwright()) as p:
        #Create a browser instance
        browser = p.chromium.launch(headless=False)

        #Create a context and a new page
        context = browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
        )
        page = context.new_page()

        #Go to the desired URL
        print(Fore.GREEN + "Retrieving URL...")
        URL = "https://www.99acres.com/search/property/buy/2-bhk-kolkata?city=25&keyword=2%20BHK%20Kolkata&preference=S&area_unit=1&res_com=R"
        page.goto(url=URL)

        page.wait_for_selector('div#leftFilterChild')
        #We will set up the trap for the response
        print(Fore.GREEN + "Applying Filter...")
        with page.expect_response(lambda response: 'srp/search?' in response.url) as resp:
            page.locator('div.bdf__minValue.undefined.caption_subdued_large').filter(has_text='No min').click()
            page.wait_for_selector('li[name="budget_min"]')
            page.locator('ul#lf_budget_min_list li[data-val="2"]').filter(has_text='5 Lacs').click()

        #Save the json file
        print(Fore.GREEN + "Saving the JSON file")
        if resp != 404:
            with open('response_.json', 'w', encoding='utf-8') as f:
                json.dump(resp.value.json(), f, indent=4)
            print(Fore.GREEN + "JSON file saved!!")
        else:
            print(Fore.RED + "Error in retrieving data, response code: {resp.value}")

if __name__ == '__main__':
    main()


