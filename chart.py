import matplotlib.pyplot as plt
import pandas as pd
from datetime import datetime


def generate_k_line_chart(data):
    """
    Generate a K-line chart for stock price data.
    :param data: DataFrame containing 'Date', 'Open', 'High', 'Low', 'Close'
    """
    # Convert date strings into datetime objects
    data['Date'] = pd.to_datetime(data['Date'])
    
    plt.figure(figsize=(12, 6))
    plt.plot(data['Date'], data['Open'], label='Open', color='green')
    plt.plot(data['Date'], data['Close'], label='Close', color='red')
    plt.fill_between(data['Date'], data['Low'], data['High'], color='lightgrey', alpha=0.5)

    plt.title('K-line Chart')
    plt.xlabel('Date')
    plt.ylabel('Stock Price')
    plt.legend()
    plt.grid()
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()


def main():
    # Example usage with mock data
    data = pd.DataFrame({
        'Date': ['2026-04-01', '2026-04-02', '2026-04-03', '2026-04-04'],
        'Open': [10, 11, 12, 11],
        'High': [11, 12, 13, 12],
        'Low': [9, 10, 11, 10],
        'Close': [10.5, 11.5, 12.5, 11.5]
    })
    generate_k_line_chart(data)


if __name__ == '__main__':
    main()