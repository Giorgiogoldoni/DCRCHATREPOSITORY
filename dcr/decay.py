from pathlib import Path
import json
import numpy as np
import pandas as pd
import yfinance as yf

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"dcr"
COST_BPS=10

def main():
    u=pd.read_csv(ROOT/"universe.csv").drop_duplicates("ticker")
    tickers=u.ticker.tolist()
    raw=yf.download(tickers,start="2005-01-01",auto_adjust=True,progress=False,threads=True,group_by="column")
    if raw.empty: raise RuntimeError("Yahoo Finance returned no prices")
    if isinstance(raw.columns,pd.MultiIndex):
        px=raw["Close"] if "Close" in raw.columns.get_level_values(0) else raw.xs(raw.columns.levels[0][0],axis=1,level=0)
    else:
        px=raw[["Close"]] if "Close" in raw else raw.to_frame()
        px.columns=[tickers[0]]
    px=px.sort_index().resample("ME").last().dropna(axis=1,how="all")
    px=px[px.index.to_period("M")<pd.Timestamp.today().to_period("M")]
    if "ACWI" not in px: raise RuntimeError("ACWI benchmark unavailable")
    ret=px.pct_change()
    mom=px.shift(1).pct_change(11)
    r1=px.pct_change(1); r3=px.pct_change(3); r6=px.pct_change(6); r12=px.pct_change(12)
    contr=(-.55*r6-.45*r12+.65*r1+.35*r3).where((r1>0)|(r3>0))
    vol=ret.rolling(3).std()*np.sqrt(12)
    trend=px/px.rolling(10).mean()-1
    ter=u.set_index("ticker").ter.to_dict()
    cats=u.set_index("ticker").category.to_dict()
    assets=[t for t in px.columns if t!="ACWI"]
    records=[]
    # Every month creates a new cohort; each cohort is held static for 1..36 months.
    for strategy in ("MOMENTUM","CONTRARIAN","DYNAMIC","DYNAMIC PLUS"):
      for n in (5,10,15):
       for weighting in ("equal","inverse_vol"):
        for i in range(13,len(px.index)-1):
          signal=px.index[i-1]; entry=px.index[i]
          risk=bool(pd.notna(trend.at[signal,"ACWI"]) and trend.at[signal,"ACWI"]>=0)
          score=mom if strategy=="MOMENTUM" or (strategy in ("DYNAMIC","DYNAMIC PLUS") and risk) else contr
          s=score.loc[signal].dropna().reindex(assets).dropna()
          s=s[s.index.map(lambda t:px[t].loc[:signal].count()>=13)]
          if s.empty: continue
          chosen=s.nlargest(n).index.tolist()
          inv=weighting=="inverse_vol" or strategy=="DYNAMIC PLUS"
          if inv:
            iv=(1/vol.loc[signal].reindex(chosen).replace(0,np.nan)).replace([np.inf,-np.inf],np.nan).dropna()
            w=(iv/iv.sum()).to_dict() if len(iv) else {t:1/len(chosen) for t in chosen}
          else: w={t:1/len(chosen) for t in chosen}
          if strategy=="DYNAMIC PLUS" and not risk:
            cash=[t for t in chosen if cats.get(t)=="monetary"]
            if cash:
              w={t:v*.5 for t,v in w.items()}
              w[cash[0]]=w.get(cash[0],0)+.5
          for h in range(1,37):
            j=i+h
            if j>=len(px.index): break
            exit_date=px.index[j]
            valid=[(t,v) for t,v in w.items() if pd.notna(px.at[entry,t]) and pd.notna(px.at[exit_date,t]) and px.at[entry,t]>0]
            invested=sum(v for _,v in valid)
            if invested<=0: continue
            basket=sum(v*((px.at[exit_date,t]/px.at[entry,t])*(1-ter.get(t,.002))**(h/12)-1) for t,v in valid)/invested-COST_BPS/10000
            bench=px.at[exit_date,"ACWI"]/px.at[entry,"ACWI"]-1
            records.append({"strategy":strategy,"top_n":n,"weighting":weighting,"holding_months":h,
              "signal_date":signal.date().isoformat(),"entry_date":entry.date().isoformat(),
              "exit_date":exit_date.date().isoformat(),"basket_return":basket,
              "acwi_return":bench,"excess_return":basket-bench})
    d=pd.DataFrame(records)
    if d.empty: raise RuntimeError("No valid decay cohorts")
    summary=d.groupby(["strategy","top_n","weighting","holding_months"]).agg(
      observations=("excess_return","size"),mean_return=("basket_return","mean"),
      median_return=("basket_return","median"),mean_excess_vs_acwi=("excess_return","mean"),
      median_excess_vs_acwi=("excess_return","median"),
      positive_excess_rate=("excess_return",lambda x:(x>0).mean())).reset_index()
    OUT.mkdir(exist_ok=True)
    summary.to_csv(OUT/"decay.csv",index=False)
    d.to_csv(OUT/"decay_cohorts.csv",index=False)
    report=["# DCR — signal decay 1–36 months",
      f"Data through {px.index[-1].date()}",
      "Each monthly signal cohort is bought at the next monthly close and held without rebalancing for 1 to 36 months.",
      "Overlapping cohorts; returns are cumulative over the holding horizon, include estimated TER and 10 bps entry cost. Benchmark is ACWI.",
      "Current ETF universe has survivorship/selection bias; missing/delisted ETFs are not reconstructed.","",
      "| Strategy | Top N | Weight | Months held | Cohorts | Mean return | Mean excess vs ACWI | Positive excess |",
      "|---|---:|---|---:|---:|---:|---:|---:|"]
    for x in summary.itertuples(index=False):
      report.append(f"| {x.strategy} | {x.top_n} | {x.weighting} | {x.holding_months} | {x.observations} | {x.mean_return:.1%} | {x.mean_excess_vs_acwi:.1%} | {x.positive_excess_rate:.1%} |")
    (OUT/"decay_report.md").write_text("\n".join(report)+"\n",encoding="utf-8")
    print(f"Decay complete: {len(summary)} groups, {len(d)} cohort observations, horizons 1-36 months")

if __name__=="__main__": main()
