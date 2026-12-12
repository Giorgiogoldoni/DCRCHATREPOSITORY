from pathlib import Path
import json, time, urllib.request
import numpy as np
import pandas as pd
import yfinance as yf

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"dcr"
COST_BPS=10
BATCH=40

def download_monthly(tickers):
    frames=[]; failed=[]
    for start in range(0,len(tickers),BATCH):
        batch=tickers[start:start+BATCH]
        try:
            raw=yf.download(batch,start="2005-01-01",auto_adjust=True,progress=False,
                            threads=True,group_by="column",timeout=45)
            if raw is None or raw.empty:
                failed.extend(batch); continue
            if isinstance(raw.columns,pd.MultiIndex):
                px=raw["Close"] if "Close" in raw.columns.get_level_values(0) else None
                if px is None: failed.extend(batch); continue
            else:
                px=raw[["Close"]].copy() if "Close" in raw else raw.to_frame()
                if len(batch)==1: px.columns=[batch[0]]
                else: failed.extend(batch); continue
            frames.append(px)
        except Exception as e:
            print(f"Download batch {start//BATCH+1}: {type(e).__name__}: {e}",flush=True)
            failed.extend(batch)
        time.sleep(1.5)
    if not frames: raise RuntimeError("Yahoo Finance non ha restituito prezzi in nessun batch")
    px=pd.concat(frames,axis=1)
    px=px.loc[:,~px.columns.duplicated()].sort_index().resample("ME").last().dropna(axis=1,how="all")
    px=px[px.index.to_period("M")<pd.Timestamp.today().to_period("M")]
    return px,sorted(set(failed))

def main():
    u=pd.read_csv(ROOT/"universe.csv").drop_duplicates("ticker").fillna("")
    tickers=u.ticker.tolist()
    px,failed=download_monthly(tickers)
    if "ACWI" not in px: raise RuntimeError("ACWI benchmark unavailable")
    ret=px.pct_change()
    mom=px.shift(1).pct_change(11)
    r1=px.pct_change(1); r3=px.pct_change(3); r6=px.pct_change(6); r12=px.pct_change(12)
    contr=(-.55*r6-.45*r12+.65*r1+.35*r3).where((r1>0)|(r3>0))
    vol=ret.rolling(3).std()*np.sqrt(12)
    trend=px/px.rolling(10).mean()-1
    meta=u.set_index("ticker")
    ter=meta.ter.to_dict(); cats=meta.category.to_dict()
    assets=[t for t in px.columns if t!="ACWI"]
    records=[]
    # One independent monthly signal cohort; baskets held static for each horizon.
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
          fam_weights={}
          for t,v in w.items():
            fam=cats.get(t,"unclassified")
            fam_weights[fam]=fam_weights.get(fam,0)+v
          family=max(fam_weights,key=fam_weights.get) if fam_weights and max(fam_weights.values())>=.6 else "mixed"
          for h in range(1,37):
            j=i+h
            if j>=len(px.index): break
            exit_date=px.index[j]
            valid=[(t,v) for t,v in w.items() if pd.notna(px.at[entry,t]) and pd.notna(px.at[exit_date,t]) and px.at[entry,t]>0]
            invested=sum(v for _,v in valid)
            if invested<=0 or pd.isna(px.at[exit_date,"ACWI"]): continue
            basket=sum(v*((px.at[exit_date,t]/px.at[entry,t])*(1-float(ter.get(t,.002) or .002))**(h/12)-1) for t,v in valid)/invested-COST_BPS/10000
            bench=px.at[exit_date,"ACWI"]/px.at[entry,"ACWI"]-1
            records.append({"strategy":strategy,"top_n":n,"weighting":weighting,"family":family,
              "holding_months":h,"signal_date":signal.date().isoformat(),"entry_date":entry.date().isoformat(),
              "exit_date":exit_date.date().isoformat(),"basket_return":basket,"acwi_return":bench,
              "excess_return":basket-bench})
    d=pd.DataFrame(records)
    if d.empty: raise RuntimeError("No valid decay cohorts")
    keys=["strategy","top_n","weighting","family","holding_months"]
    summary=d.groupby(keys).agg(observations=("excess_return","size"),mean_return=("basket_return","mean"),
      median_return=("basket_return","median"),mean_excess_vs_acwi=("excess_return","mean"),
      median_excess_vs_acwi=("excess_return","median"),
      positive_excess_rate=("excess_return",lambda x:(x>0).mean())).reset_index()
    # Event definition: a cohort first outperforms ACWI, then its cumulative excess falls back to <=0.
    # No event by month 36 is right-censored, not assigned an artificial decay time.
    cohort_keys=["strategy","top_n","weighting","family","signal_date","entry_date"]
    events=[]
    for key,g in d.groupby(cohort_keys):
        g=g.sort_values("holding_months")
        positive=g[g.excess_return>0]
        first_pos=int(positive.holding_months.min()) if len(positive) else None
        crossed=None
        if first_pos is not None:
            after=g[g.holding_months>first_pos]
            lost=after[after.excess_return<=0]
            if len(lost): crossed=int(lost.holding_months.min())
        max_h=int(g.holding_months.max())
        status=("decayed" if crossed is not None else "never_outperformed" if first_pos is None and max_h>=36
                else "still_outperforming_at_36m" if first_pos is not None and max_h>=36
                else "insufficient_followup")
        events.append(dict(zip(cohort_keys,key),first_positive_month=first_pos,decay_month=crossed,
                            observed_horizon=max_h,status=status))
    ev=pd.DataFrame(events)
    decayed=ev[ev.status=="decayed"]
    event_summary=decayed.groupby(["strategy","top_n","weighting","family"]).decay_month.agg(
      decayed_cohorts="count",minimum_decay_month="min",maximum_decay_month="max",
      mean_decay_month="mean",median_decay_month="median").reset_index()
    status=ev.groupby(["strategy","top_n","weighting","family","status"]).size().rename("cohorts").reset_index()
    OUT.mkdir(exist_ok=True)
    summary.to_csv(OUT/"decay.csv",index=False)
    d.to_csv(OUT/"decay_cohorts.csv",index=False)
    ev.to_csv(OUT/"decay_events.csv",index=False)
    event_summary.to_csv(OUT/"decay_event_summary.csv",index=False)
    status.to_csv(OUT/"decay_status.csv",index=False)
    coverage=[]
    for r in u.itertuples(index=False):
        t=r.ticker
        series=px[t].dropna() if t in px else pd.Series(dtype=float)
        coverage.append({"ticker":t,"name":r.name,"category":r.category,"product_type":r.product_type,
                         "first_price":str(series.index.min().date()) if len(series) else "",
                         "last_price":str(series.index.max().date()) if len(series) else "",
                         "monthly_observations":len(series),"eligible_36m":bool(len(series)>=49)})
    pd.DataFrame(coverage).to_csv(OUT/"coverage.csv",index=False)
    ucounts=u.groupby(["product_type","category"]).size().reset_index(name="instruments")
    report=["# DCR — signal decay vs ACWI","",
      f"Data through {px.index[-1].date()}. Instruments in source universe: {len(u)-1} plus ACWI.",
      f"Price columns returned: {len(px.columns)-1}; failed/empty batches included tickers: {len(failed)} (see coverage.csv for actual symbol-level coverage).",
      "## Meaning of decay",
      "A monthly signal cohort is bought at the next monthly close. Its basket is held static and compared with ACWI over cumulative horizons 1–36 months.",
      "Decay month = first month AFTER the cohort has achieved positive cumulative excess return vs ACWI when that excess returns to zero or below.",
      "The event is only counted when a positive phase and a subsequent crossing are both observed. Cohorts with no crossing are right-censored; never-outperforming and insufficient-follow-up cases are reported separately.",
      "Returns include estimated TER and 10 bps entry cost. Cohorts overlap, so observations are dependent; these are descriptive historical statistics, not independent trials.",
      "Current constituents introduce survivorship/selection bias; Yahoo history start dates vary. Read coverage.csv before interpreting the sample.",
      "## Universe by product and family","","| Product | Family | Instruments |","|---|---|---:|"]
    for r in ucounts.itertuples(index=False): report.append(f"| {r.product_type} | {r.category} | {r.instruments} |")
    report += ["","## Decay time (only cohorts with an observed decay event)","","| Strategy | Top N | Weight | Family | Events | Min months | Max months | Mean months | Median months |",
      "|---|---:|---|---|---:|---:|---:|---:|---:|"]
    for r in event_summary.itertuples(index=False):
        report.append(f"| {r.strategy} | {r.top_n} | {r.weighting} | {r.family} | {r.decayed_cohorts} | {r.minimum_decay_month} | {r.maximum_decay_month} | {r.mean_decay_month:.1f} | {r.median_decay_month:.1f} |")
    report += ["","## Cohort status counts","","| Strategy | Top N | Weight | Family | Status | Cohorts |","|---|---:|---|---|---|---:|"]
    for r in status.itertuples(index=False): report.append(f"| {r.strategy} | {r.top_n} | {r.weighting} | {r.family} | {r.status} | {r.cohorts} |")
    report += ["","## Mean excess return by holding horizon","","| Strategy | Top N | Weight | Family | Months | Cohorts | Mean excess vs ACWI | Positive excess rate |","|---|---:|---|---|---:|---:|---:|---:|"]
    for r in summary.itertuples(index=False):
        report.append(f"| {r.strategy} | {r.top_n} | {r.weighting} | {r.family} | {r.holding_months} | {r.observations} | {r.mean_excess_vs_acwi:.1%} | {r.positive_excess_rate:.1%} |")
    (OUT/"decay_report.md").write_text("\n".join(report)+"\n",encoding="utf-8")
    print(f"Decay complete: {len(u)-1} instruments in universe; {len(d)} cohort-horizon observations; {len(ev)} cohorts; {len(decayed)} observed decay events; data through {px.index[-1].date()}")

if __name__=="__main__": main()
