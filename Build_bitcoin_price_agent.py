#Step 1: Import request library to handle API calls
import requests 

#Step 2: Define a class to represent the AI agent
class BitcoinPriceAgent:
    def __init__(self, api_url):
        """
        Step 3: Initialize the agent with the API URL
        :param api_url: URL of the Bitcoin price API
        """
        self.api_url = api_url
    
    def fetch_bitcoin_price(self):
        """
        Step 4: Method to fetch the current Bitcoin price from the API and display it
        """
        try:
            #Step 4.1: Make a GET request to the API
            response = requests.get(self.api_url)

            #Step 4.2: Check if the request was successful
            if response.status_code == 200:
               #step 4.3: Parse the JSON response to extract the Bitcoin price
               data = response.json()
             
               #Step 4.4: Extract the price in USD
               bitcoin_price_usd = data['bpi']['USD']['rate']

               #Step 4.5: Print the price            
               print(f"Current Bitcoin Price (USD):", bitcoin_price_usd)

            else:
                #Step 4.6: Handle unsuccessful response
                return "Error fetching data. Please check API"

        except Exception as e:
            #Step 4.7: Handle exceptions
            print(f"An error occurred: {e}")

#Step 5: Instantiate the agent with the CoinDesk Bitcoin Price Index API URL
api_url = "https://api.coindesk.com/v1/bpi/currentprice/BTC.json"

#Step 6: Create an instance of the BitcoinPriceAgent
agent = BitcoinPriceAgent(api_url)

#Step 7: Call the method to fetch and display the Bitcoin price
agent.fetch_bitcoin_price()
