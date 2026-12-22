# #  multithreaded program that scraps the stock prices from the Yahoo Finance website.

import threading

import requests
from lxml import html


class Stock(threading.Thread):
    def __init__(self, symbol: str) -> None:
        super().__init__()
        self.symbol = symbol
        self.url = f'https://finance.yahoo.com/quote/{symbol}'
        self.price = None 

    def run(self):
         headers = {
             "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/114.0.0.0 Safari/537.36"
         }
     
         try:
             response = requests.get(
                 self.url,
                 headers=headers,
                 timeout=10
             )
     
             response.raise_for_status()
     
             tree = html.fromstring(response.text)
     
             price_text = tree.xpath(
                 'normalize-space(//*[@data-testid="qsp-price"]//number-flow-svelte/span)'
             )
     
             if not price_text:
                 print(f"{self.symbol}: price not found")
                 return
     
             self.price = float(price_text.replace(",", ""))
     
         except requests.exceptions.RequestException as e:
             print(f"{self.symbol}: request failed: {e}")
     
         except ValueError as e:
             print(f"{self.symbol}: invalid price: {e}")

    def __str__(self):
        return f'{self.symbol}\t {self.price}'

def main() -> None:
    
    # companies symbols
    symbols = ['MSFT', 'GOOGL', 'AAPL', 'META']

    # threads list
    threads = [Stock(symbol) for symbol in symbols]

    # Start all threads
    for thread in threads:
            thread.start()
    
    # Wait for all threads
    for thread in threads:
            thread.join()
    
    #Display results
    for thread in threads:
            print(thread)

if __name__ == "__main__":
    main()
    