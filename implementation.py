import numpy as np
import torch
import matplotlib.pyplot as plt

class TradingAlgorithm:
    def __init__(self, params):
        """
        Initialize the trading algorithm with given parameters.
        :param params: Dictionary of parameters for the trading algorithm.
        """
        self.params = params

    def simulate(self, market_data):
        """
        Simulate the trading algorithm on the given market data.
        :param market_data: A numpy array of market prices.
        :return: A numpy array of portfolio values over time.
        """
        portfolio_value = 1000  # Initial portfolio value
        portfolio_values = [portfolio_value]
        for price in market_data:
            # Simple trading logic: Buy if price is below threshold, sell if above
            if price < self.params['buy_threshold']:
                portfolio_value += self.params['buy_amount']
            elif price > self.params['sell_threshold']:
                portfolio_value -= self.params['sell_amount']
            portfolio_values.append(portfolio_value)
        return np.array(portfolio_values)

def evaluate_algorithm(algorithm, market_data):
    """
    Evaluate the performance of a trading algorithm.
    :param algorithm: An instance of TradingAlgorithm.
    :param market_data: A numpy array of market prices.
    :return: Final portfolio value.
    """
    portfolio_values = algorithm.simulate(market_data)
    return portfolio_values[-1]

def visualize_results(results):
    """
    Visualize the performance of different trading algorithms.
    :param results: Dictionary where keys are parameter sets and values are portfolio values over time.
    """
    plt.figure(figsize=(10, 6))
    for params, portfolio_values in results.items():
        plt.plot(portfolio_values, label=f"Params: {params}")
    plt.xlabel('Time')
    plt.ylabel('Portfolio Value')
    plt.title('Trading Algorithm Performance')
    plt.legend()
    plt.show()

if __name__ == '__main__':
    # Generate dummy market data
    np.random.seed(42)
    market_data = np.cumsum(np.random.randn(100)) + 100  # Simulated price data

    # Define different parameter sets for the trading algorithm
    parameter_sets = [
        {'buy_threshold': 98, 'sell_threshold': 102, 'buy_amount': 10, 'sell_amount': 10},
        {'buy_threshold': 97, 'sell_threshold': 103, 'buy_amount': 15, 'sell_amount': 15},
        {'buy_threshold': 96, 'sell_threshold': 104, 'buy_amount': 20, 'sell_amount': 20},
    ]

    # Evaluate each parameter set
    results = {}
    for params in parameter_sets:
        algo = TradingAlgorithm(params)
        portfolio_values = algo.simulate(market_data)
        results[str(params)] = portfolio_values

    # Visualize the results
    visualize_results(results)