import yfinance as yf
import matplotlib.pyplot as plt

data = yf.download("AAPL", start="2024-01-01", end="2026-12-01", auto_adjust=True)
price = data["Close"].squeeze()

ma20 = price.rolling(20).mean()
ma50 = price.rolling(50).mean()

# 1 = holding the stock, 0 = holding cash
position = (ma20 > ma50).astype(int)
position = position.shift(1).fillna(0)   # act on the NEXT day

daily_return = price.pct_change().fillna(0)
fee = 0.001                              # 0.1% cost per trade
trades = position.diff().abs().fillna(0)
strategy_return = position * daily_return - trades * fee

# Skip the first 50 days (no 50-day average yet) so the comparison is fair
strategy_return = strategy_return.iloc[50:]
hold_return = daily_return.iloc[50:]

start = 10000
strategy_value = start * (1 + strategy_return).cumprod()
hold_value = start * (1 + hold_return).cumprod()

print(f"Strategy final:     {strategy_value.iloc[-1]:,.0f}")
print(f"Buy and hold final: {hold_value.iloc[-1]:,.0f}")
print(f"Number of trades:   {int(trades.sum())}")

def report(name, value):
    total = value.iloc[-1] / start - 1
    drawdown = (value / value.cummax() - 1).min()
    daily = value.pct_change().dropna()
    sharpe = daily.mean() / daily.std() * (252 ** 0.5)
    print(f"{name}: return {total:.1%}, worst drop {drawdown:.1%}, Sharpe {sharpe:.2f}")

report("Strategy   ", strategy_value)
report("Buy & hold ", hold_value)

plt.figure(figsize=(10, 5))
plt.plot(strategy_value, label="Moving average strategy")
plt.plot(hold_value, label="Buy and hold")
plt.title("AAPL: strategy vs buy and hold (start 10,000)")
plt.legend()
plt.savefig("results.png", dpi=150)
plt.show()