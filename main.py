import argparse
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

from src.data import get_ohlcv
from src.strategy import sma_crossover_signals
from src.backtest import vector_backtest

def parse_args():
    p = argparse.ArgumentParser(description="Run a simple SMA crossover backtest.")
    p.add_argument("--symbol", type=str, required=True, help="Ticker symbol")
    p.add_argument("--start", type=str, required=True, help="Start date YYYY-MM-DD")
    p.add_argument("--end", type=str, required=True, help="End date YYYY-MM-DD")
    p.add_argument("--fast", type=int, default=20, help="Fast SMA window")
    p.add_argument("--slow", type=int, default=50, help="Slow SMA window")
    p.add_argument("--fee_bps", type=float, default=5.0, help="Transaction fee in bps (5 = 0.05%)")
    return p.parse_args()

def main():
    args = parse_args()
    df = get_ohlcv(args.symbol, args.start, args.end)
    close = df["Close"]
    signal = sma_crossover_signals(close, args.fast, args.slow)

    result = vector_backtest(close, signal, fee_bps=args.fee_bps, cash=10000)

    print("\n=== Backtest Metrics ===")
    for k, v in result.metrics.items():
        print(f"{k:>15}: {v:.4f}")

    out_dir = Path("data/backtests")
    out_dir.mkdir(parents=True, exist_ok=True)
    csv_path = out_dir / f"{args.symbol}_{args.start}_{args.end}.csv"

    pd.DataFrame({
        "Close": close,
        "Signal": signal,
        "Equity": result.equity,
        "Returns": result.returns,
    }).to_csv(csv_path)

    print(f"Saved CSV -> {csv_path}")

    result.equity.plot(title=f"Equity Curve {args.symbol} SMA({args.fast},{args.slow})")
    plt.show()

if __name__ == "__main__":
    main()
