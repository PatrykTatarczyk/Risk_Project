import pandas as pd
import numpy as np
from scipy.optimize import minimize, Bounds, LinearConstraint
from src.metrics import sharpe_ratio

def portfolio_variance(w, cov_matrix):
    return w @ cov_matrix @ w

def optimization(returns):
    cov_matrix = returns.cov() *252
    length = len(returns.columns)
    w = np.ones(length)/length
    bounds = tuple((0, 1) for _ in range(length))
    constraint = {'type': 'eq', 'fun': lambda w: np.sum(w) - 1}
    res = minimize(fun=portfolio_variance,x0=w,args=(cov_matrix,),method="SLSQP",bounds=bounds,constraints=constraint,options={'ftol': 1e-12})
    return pd.Series(res.x, index=returns.columns)

def optimized_returns(returns,weights):
    r =returns @ weights
    return  (1+r).prod() - 1


def monte_carlo_simulation(returns, risk_free_rate=0.04198, trading_days=252):
    mean_returns = returns.mean()
    cov_matrix = returns.cov()
    results = []
    for i in range(5000):
        rng = np.random.uniform(size=len(returns.columns))
        weights = rng / rng.sum()
        daily_return = weights @ mean_returns
        daily_std = np.sqrt(weights @ cov_matrix @ weights)
        ann_return = daily_return * trading_days
        ann_std = daily_std * np.sqrt(trading_days)
        results.append({"Return": ann_return,"Volatility": ann_std,"Sharpe": (ann_return - risk_free_rate) / ann_std})
    return pd.DataFrame(results)



