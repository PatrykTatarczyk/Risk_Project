import numpy as np
import pandas as pd
import datetime
from scipy.stats import skew
from scipy import stats

def mean_log_return(df):
    return df.groupby(df.index.year).mean()

def std_log_return(df):
    return df.groupby(df.index.year).std()

def skewness(df):
    return df.skew(numeric_only=True)

def kurtosis(df):
    return df.kurtosis()

def sharpe_ratio(df,risk_free_rate = 0.04198, trading_days = 252):
    daily_rf = risk_free_rate / trading_days
    return (((df.mean()) - daily_rf) / df.std()) * np.sqrt(trading_days)

def sortino_ratio(df,risk_free_rate = 0.04198, trading_days = 252):
    daily_rf = risk_free_rate / trading_days

    diff = df - daily_rf
    diff = diff.clip(upper=0)
    diff = diff**2
    dd = np.sqrt(diff.sum()/len(diff))
    return (((df.mean()) - daily_rf) / dd) * np.sqrt(trading_days)

def MDD(df):
    return ((df - df.cummax()) / df.cummax()).min()

def value_at_risk_historical(df,confidence_interval=0.95):
    sorted_returns = pd.DataFrame(np.sort(df.values,axis=0),columns=df.columns)
    return sorted_returns.quantile(1-confidence_interval) * -1

def value_at_risk_parametrical(df,confidence_interval=0.95):
    m = df.mean()
    sd = df.std()
    z = stats.norm.ppf(confidence_interval)
    return z * sd - m

def expected_shortfall(df,historical_var):
    tail_returns = df[df < -historical_var]
    return tail_returns.mean() * -1


def portfolio_var_parametrical(returns_df, confidence_interval, weights):
    w = np.array(weights)
    means = returns_df.mean()
    cov = returns_df.cov()
    weighted_means = w @ means
    weighted_variance = w.T @ cov @ w
    z = stats.norm.ppf(confidence_interval)
    return z * np.sqrt(weighted_variance) - weighted_means


def portfolio_var_historical(returns_df, confidence_interval, weights):
    w = np.array(weights)
    portfolio_returns = returns_df @ w
    return portfolio_returns.quantile(1 - confidence_interval) * -1

def var_backtest(returns_df: pd.DataFrame, var_series: pd.Series, confidence_interval: float = 0.95) -> pd.DataFrame:
    p = 1 - confidence_interval
    results = {}
    for col in returns_df.columns:
        r = returns_df[col].dropna()
        n = len(r)
        x = int(np.sum(r < -var_series[col]))
        p_hat = x / n
        if x == 0 or x == n:
            p_val_kupiec = np.nan
        else:
            num = (1 - p)**(n - x) * (p**x)
            den = (1 - p_hat)**(n - x) * (p_hat**x)
            lr_pof = -2 * np.log(num / den)
            p_val_kupiec = 1 - stats.chi2.cdf(lr_pof, df=1)
        _, jb_pval = stats.jarque_bera(r)
        results[col] = {"Expected Breach Rate": p,"Observed Breach Rate": p_hat,"Breaches": f"{x}/{n}","Kupiec p-value": p_val_kupiec,"Jarque-Bera p-value": jb_pval}
    return pd.DataFrame(results).T