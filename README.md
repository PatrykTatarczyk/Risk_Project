# Market Risk Analysis & Analytics Engine

A modular Python framework and interactive dashboard for computing asset-level and portfolio-level market risk metrics, portfolio optimization, and tail risk visualization.

## 🚀 Live Demo
You can check the app here: [Risk Analytics Dashboard](https://riskproject-ewjyufmpw9jfvsbguugvxj.streamlit.app)

## 🚀 Interactive Streamlit Dashboard
Run the dashboard locally to analyze custom stock tickers, adjust confidence intervals, and configure portfolio weights in real-time:

```bash
pip install -r requirements.txt
streamlit run src/app.py
```

## 🖼️ Visualizations

### 🌊 Underwater Plot (Max Drawdown)
![Underwater Plot](assets/underwater_plot.png)

### 📉 Return Density & Tail Risk (KDE Plot + VaR & CVaR)
![Portfolio Return Distribution](assets/kde_plot.png)

### 🎯 Simulated Efficient Frontier (Monte Carlo)
![Efficient Frontier](assets/effective_frontier.png)

## Methodology and limitations

**Sample.** Daily adjusted close prices for AAPL, MSFT, GOOGL, AMZN and NVDA from January 2023 to the end of 2025, which gives 751 daily returns. All risk numbers use simple returns, so that portfolio returns can be computed as a weighted sum of asset returns. Log returns are only used for the descriptive statistics.

**VaR and expected shortfall.** I compute historical VaR from the empirical quantile and parametric VaR from a normal distribution fitted to each stock. Expected shortfall is the average loss on days worse than the historical VaR, so it is always larger than VaR by construction.

**What the backtest shows.** The Jarque-Bera test rejects normality for every stock, and excess kurtosis ranges from about 4.2 (AMZN, GOOGL) to 11.3 (AAPL). Still, at 95% the parametric VaR holds up reasonably well. The observed breach rate is between 3.6% and 5.1%, against 5% expected, and the Kupiec test does not reject any of the five stocks. For four of them the parametric VaR is a bit conservative. I would not conclude from this that the normal model is fine, because fat tails matter mostly further out, and I have only looked closely at 95%. Both tests are also in-sample, since VaR is estimated and tested on the same data. The Kupiec test only checks how often breaches happen, not whether they cluster.

**Portfolio optimisation.** The optimiser finds the minimum variance portfolio under long-only and fully invested constraints. It is not a full Markowitz setup with a return target. The weights come out as roughly 35% AAPL, 52% MSFT and 13% GOOGL, with AMZN and NVDA at zero. Weights are estimated and evaluated on the same period, and the return calculation assumes daily rebalancing with no transaction costs. The minimum variance portfolio returned less than the equal weight one over the sample (134% against 283%), which is expected because it targets low volatility and not return.

**Monte Carlo and efficient frontier.** Random weights are drawn from a uniform distribution and normalised. This does not sample the space of portfolios evenly, and the frontier line is a binned approximation of the cloud of simulated portfolios, not an analytical solution.

**Other simplifications.**
- The risk-free rate is fixed at 4.198% (a point-in-time snapshot of the 10-year US Treasury yield) for the whole period rather than using a time-varying rate.
- Maximum drawdown is calculated per stock, not for the portfolio.
- There are no unit tests yet.



