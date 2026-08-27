from playwright.sync_api import sync_playwright

from scraper import (
    open_browser, 
    get_search_bar, 
    input_search_bar, 
    get_first_5_results
)


def print_results(results, user_input) :
    print(f"\nThe first 5 results for {user_input} are: ")

    for number, result in enumerate(results, start=1) :
        print(f"{number}. {result}")


def get_user_input() :
    return input("Enter what you want to search: ")


def main() :
    user_input = get_user_input()

    with sync_playwright() as pw :
        browser, page = open_browser(pw)
        search_bar = get_search_bar(page)

        input_search_bar(search_bar, user_input)

        results = get_first_5_results(page)
        print_results(results, user_input)

        browser.close()


if __name__ == "__main__" :
    main()