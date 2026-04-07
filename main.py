import requests

# Function to get stock price information

def get_stock_price(stock_code):
    url = f'https://www.goodinfo.com/stockinfo/{stock_code}.html'
    response = requests.get(url)
    data = response.json()  # Assume the response is in JSON format

    # Extract stock information
    opening_price = data['opening_price']
    closing_price = data['closing_price']
    highest_price = data['highest_price']
    lowest_price = data['lowest_price']

    return {
        'opening_price': opening_price,
        'closing_price': closing_price,
        'highest_price': highest_price,
        'lowest_price': lowest_price
    }

# Example usage
if __name__ == '__main__':
    stock_code = 'AAPL'  # Example stock code
    stock_prices = get_stock_price(stock_code)
    print(stock_prices)