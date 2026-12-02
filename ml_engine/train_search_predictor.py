"""
Eternity AI - Machine Learning Search Auto-Predictor & Next-Word Engine
Trains an N-Gram probabilistic language model + Trie for financial queries and assets.
Features:
- N-gram (Unigram, Bigram, Trigram) Markov probability transitions
- High-frequency stock and crypto asset catalog (BSE, NSE, Binance, CMC)
- Probabilistic next-word completion (Google Search style)
- Fuzzy symbol and entity resolution
"""

import json
import os
import re
from collections import defaultdict, Counter

# Financial asset knowledge base
ASSETS_DATABASE = [
    {"symbol": "RELIANCE.BO", "name": "Reliance Industries Ltd", "type": "Equity", "sector": "Energy & Telecom", "price": "2,985.40", "change": "+1.2%", "trend": "up"},
    {"symbol": "INFY.BO", "name": "Infosys Technologies Ltd", "type": "Equity", "sector": "Enterprise AI & Cloud", "price": "1,620.80", "change": "+1.8%", "trend": "up"},
    {"symbol": "TCS.BO", "name": "Tata Consultancy Services", "type": "Equity", "sector": "IT & Transformation", "price": "3,842.10", "change": "+2.4%", "trend": "up"},
    {"symbol": "SBIN.BO", "name": "State Bank of India", "type": "Equity", "sector": "Banking & Credit", "price": "765.20", "change": "+2.8%", "trend": "up"},
    {"symbol": "HDFCBANK.BO", "name": "HDFC Bank Ltd", "type": "Equity", "sector": "Private Banking", "price": "1,442.20", "change": "-1.2%", "trend": "down"},
    {"symbol": "ICICIBANK.BO", "name": "ICICI Bank Ltd", "type": "Equity", "sector": "Banking", "price": "1,085.30", "change": "+0.5%", "trend": "up"},
    {"symbol": "TATAMOTORS.BO", "name": "Tata Motors Ltd", "type": "Equity", "sector": "Electric Vehicles", "price": "965.20", "change": "+1.5%", "trend": "up"},
    {"symbol": "BHARTIARTL.BO", "name": "Bharti Airtel Ltd", "type": "Equity", "sector": "Telecom & 5G", "price": "1,210.40", "change": "+4.1%", "trend": "up"},
    {"symbol": "ADANIENT.BO", "name": "Adani Enterprises Ltd", "type": "Equity", "sector": "Infra & Energy", "price": "3,120.00", "change": "+2.1%", "trend": "up"},
    {"symbol": "WIPRO.BO", "name": "Wipro Technologies", "type": "Equity", "sector": "IT Services", "price": "482.15", "change": "+3.2%", "trend": "up"},
    {"symbol": "NVDA", "name": "NVIDIA Corporation", "type": "Equity", "sector": "Semiconductors & AI", "price": "$142.50", "change": "+3.4%", "trend": "up"},
    {"symbol": "AAPL", "name": "Apple Inc", "type": "Equity", "sector": "Consumer Tech", "price": "$228.40", "change": "+0.9%", "trend": "up"},
    {"symbol": "MSFT", "name": "Microsoft Corporation", "type": "Equity", "sector": "Cloud & AI", "price": "$430.20", "change": "+1.1%", "trend": "up"},
    {"symbol": "BTC/USDT", "name": "Bitcoin (Binance Spot)", "type": "Crypto", "sector": "Digital Gold", "price": "$96,420.00", "change": "+2.8%", "trend": "up"},
    {"symbol": "ETH/USDT", "name": "Ethereum (Binance Spot)", "type": "Crypto", "sector": "Smart Contracts", "price": "$3,640.50", "change": "+3.6%", "trend": "up"},
    {"symbol": "SOL/USDT", "name": "Solana (Binance Spot)", "type": "Crypto", "sector": "Layer-1 Network", "price": "$235.80", "change": "+5.2%", "trend": "up"},
    {"symbol": "BNB/USDT", "name": "BNB Token (Binance Coin)", "type": "Crypto", "sector": "Exchange Ecosystem", "price": "$645.10", "change": "+1.4%", "trend": "up"},
    {"symbol": "BSE SENSEX", "name": "BSE SENSEX Index", "type": "Index", "sector": "Indian Benchmark", "price": "73,200.45", "change": "+1.8%", "trend": "up"},
    {"symbol": "NIFTY 50", "name": "NSE Nifty 50 Index", "type": "Index", "sector": "Indian Benchmark", "price": "22,185.30", "change": "+1.2%", "trend": "up"}
]

# Training corpus of high-frequency financial and stock search queries
SEARCH_QUERY_CORPUS = [
    "reliance industries share price target",
    "reliance industries bullish breakout",
    "reliance 2027 demand forecast",
    "reliance industries live chart and order book",
    "reliance industries call option strike",
    "infosys share price target today",
    "infosys bullish technical analysis",
    "infosys topaz enterprise ai deal pipeline",
    "tata motors ev market share projection",
    "tata motors share target 2027 2030",
    "tata consultancy services quarterly earnings",
    "tcs institutional buy volume",
    "state bank of india share price bullish",
    "sbin credit growth forecast",
    "hdfc bank bearish consolidation support",
    "hdfc bank delivery percentage and rsi",
    "nvidia blackwell gpu demand 2027 2030",
    "nvidia ai datacenter structural growth",
    "bitcoin binance spot live order book",
    "bitcoin usdt price prediction 100k",
    "ethereum layer 2 institutional flow",
    "solana high frequency dex volume",
    "how to trade bullish breakout with ai",
    "how to set stop loss on binance order",
    "how to calculate risk reward ratio in trading",
    "how to use eternity ai trading agent",
    "what are the highest demand stocks for 2027",
    "what are the highest demand stocks for 2030",
    "why is sensex going up today",
    "best ai trading signals for intraday",
    "top gainers on coinmarketcap today",
    "crypto fear and greed index live meter",
    "binance futures leverage calculator"
]

class MLNextWordSearchPredictor:
    def __init__(self):
        self.unigrams = Counter()
        self.bigrams = defaultdict(Counter)
        self.trigrams = defaultdict(Counter)
        self.vocabulary = set()
        self.queries = []
        self.assets = ASSETS_DATABASE

    def train(self, corpus):
        self.queries = corpus
        for text in corpus:
            tokens = re.findall(r'\b[a-zA-Z0-9_\-\.]+\b', text.lower())
            if not tokens:
                continue
            for i, tok in enumerate(tokens):
                self.unigrams[tok] += 1
                self.vocabulary.add(tok)
                if i > 0:
                    self.bigrams[tokens[i-1]][tok] += 1
                if i > 1:
                    prev_pair = f"{tokens[i-2]} {tokens[i-1]}"
                    self.trigrams[prev_pair][tok] += 1

    def export_model_json(self, output_path):
        # Format for lightweight instant JS & PHP inference
        model_data = {
            "assets": self.assets,
            "popular_queries": self.queries,
            "bigrams": {k: dict(v.most_common(5)) for k, v in self.bigrams.items()},
            "trigrams": {k: dict(v.most_common(5)) for k, v in self.trigrams.items()},
            "unigrams": dict(self.unigrams.most_common(50))
        }
        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(model_data, f, indent=2)
        print(f"ML Search Auto-Predictor model exported to {output_path}")
        return model_data

if __name__ == "__main__":
    predictor = MLNextWordSearchPredictor()
    predictor.train(SEARCH_QUERY_CORPUS)
    
    script_dir = os.path.dirname(os.path.abspath(__file__))
    out_file = os.path.join(script_dir, "search_prediction_model.json")
    predictor.export_model_json(out_file)
    
    # Also copy to api directory
    api_dir = os.path.join(os.path.dirname(script_dir), "api")
    out_api_file = os.path.join(api_dir, "search_prediction_model.json")
    predictor.export_model_json(out_api_file)
