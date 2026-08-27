def open_browser(pw) :
    browser = pw.chromium.launch(headless=True)

    page = browser.new_page()

    page.goto("https://www.wikipedia.org/")

    return browser, page


def get_search_bar(page) :
    return page.locator('div[role="search"]')


def input_search_bar(search_bar, user_input) :
    #type the user input sequentially
    search_bar.press_sequentially(user_input, delay=50)


def get_first_5_results(page) :
    results = []

    #find the first 5 results and put it in a list
    for i in range(5) :
        results.append(page.locator('.suggestion-title').nth(i).text_content())

    return results