from pathlib import Path
from datetime import datetime, timezone
import argparse, json, time
import numpy as np
import pandas as pd
import yfinance as yf

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"dcr"
COST_BPS=10


BATCH=40

def download_monthly(tickers,start):
    frames=[]; failed=[]
    # Fetch the required benchmark alone so Yahoo's timezone SQLite cache is not
    # contended by the multithreaded ETF batches.
    tickers=list(tickers)
    if "ACWI" in tickers:
        try:
            br=yf.download("ACWI",start=start,auto_adjust=True,progress=False,threads=False,timeout=45)
            if br is not None and not br.empty:
                if isinstance(br.columns,pd.MultiIndex):
                    bc=br["Close"] if "Close" in br.columns.get_level_values(0) else None
                    if isinstance(bc,pd.DataFrame): bc=bc.iloc[:,0]
                else:
                    bc=br["Close"] if "Close" in br.columns else None
                if bc is not None: frames.append(pd.DataFrame({"ACWI":bc}))
        except Exception as e:
            print(f"Dedicated ACWI download failed: {type(e).__name__}: {e}",flush=True)
        tickers=[t for t in tickers if t!="ACWI"]
    for offset in range(0,len(tickers),BATCH):
        batch=tickers[offset:offset+BATCH]
        try:
            raw=yf.download(batch,start=start,auto_adjust=True,progress=False,threads=True,group_by="column",timeout=45)
            if raw is None or raw.empty: failed.extend(batch); continue
            if isinstance(raw.columns,pd.MultiIndex):
                px=raw["Close"] if "Close" in raw.columns.get_level_values(0) else None
                if px is None: failed.extend(batch); continue
            else:
                px=raw[["Close"]].copy() if "Close" in raw else raw.to_frame()
                if len(batch)==1: px.columns=[batch[0]]
                else: failed.extend(batch); continue
            frames.append(px)
        except Exception as e:
            print(f"Download batch {offset//BATCH+1}: {type(e).__name__}: {e}",flush=True); failed.extend(batch)
        time.sleep(1.5)
    if not frames: raise RuntimeError("Yahoo Finance non ha restituito prezzi in nessun batch")
    px=pd.concat(frames,axis=1); px=px.loc[:,~px.columns.duplicated()].sort_index()
    px=px.resample("ME").last().dropna(axis=1,how="all")
    px=px[px.index.to_period("M")<pd.Timestamp.today().to_period("M")]
    if "ACWI" not in px.columns:
        try:
            bench=yf.download("ACWI",start=start,auto_adjust=True,progress=False,threads=False,timeout=45)
            if bench is not None and not bench.empty:
                if isinstance(bench.columns,pd.MultiIndex):
                    b=bench["Close"] if "Close" in bench.columns.get_level_values(0) else None
                    if isinstance(b,pd.DataFrame): b=b.iloc[:,0]
                else:
                    b=bench["Close"] if "Close" in bench.columns else None
                if b is not None:
                    b=b.resample("ME").last()
                    px["ACWI"]=b.reindex(px.index)
                    print("ACWI benchmark recovered with a dedicated single-symbol download.",flush=True)
        except Exception as e:
            print(f"Dedicated ACWI retry failed: {type(e).__name__}: {e}",flush=True)
    return px,sorted(set(failed))

def metrics(r):
    r=r.dropna()
    if len(r)<2: return {}
    wealth=(1+r).cumprod()
    years=len(r)/12
    vol=float(r.std()*np.sqrt(12))
    return {"months":int(len(r)),"cagr":float(wealth.iloc[-1]**(1/years)-1),
            "volatility":vol,"max_drawdown":float((wealth/wealth.cummax()-1).min()),
            "sharpe_rf0":float(r.mean()*12/vol) if vol else None,
            "total_return":float(wealth.iloc[-1]-1)}

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--period",choices=["quick","standard","full","history"],default="quick")
    args=p.parse_args()
    years={"quick":1,"standard":3,"full":5,"history":20}[args.period]
    u=pd.read_csv(ROOT/"universe.csv").drop_duplicates("ticker")
    tickers=u.ticker.tolist()
    start=(pd.Timestamp.today()-pd.DateOffset(years=years+2)).strftime("%Y-%m-%d") if args.period!="history" else "2005-01-01"
    px,download_failed=download_monthly(tickers,start)

    if "ACWI" not in px: raise RuntimeError("Benchmark ACWI non disponibile.")
    rets=px.pct_change()
    mom=px.shift(1).pct_change(11)
    r1=px.pct_change(1); r3=px.pct_change(3); r6=px.pct_change(6); r12=px.pct_change(12)
    contr=(-.55*r6-.45*r12+.65*r1+.35*r3).where((r1>0)|(r3>0))
    vol=rets.rolling(3).std()*np.sqrt(12)
    trend=px/px.rolling(10).mean()-1
    ter=u.set_index("ticker").ter.to_dict()
    available=[t for t in px.columns if t!="ACWI"]
    last=px.index[-1]
    result={}
    for n in (5,10,15):
      for weighting in ("equal","inverse_vol"):
       for strategy in ("MOMENTUM","CONTRARIAN","DYNAMIC","DYNAMIC PLUS"):
        equity=1.0; prev={}; path=[]
        for i in range(13,len(px.index)):
          d=px.index[i-1]; execd=px.index[i]
          if execd < last-pd.DateOffset(years=years): continue
          risk_on=bool(trend.at[d,"ACWI"]>=0) if pd.notna(trend.at[d,"ACWI"]) else True
          score=(mom if strategy=="MOMENTUM" or (strategy in ("DYNAMIC","DYNAMIC PLUS") and risk_on) else contr)
          s=score.loc[d].dropna().reindex(available).dropna()
          s=s[s.index.map(lambda t: px[t].loc[:d].count()>=13)]
          if s.empty: continue
          chosen=s.nlargest(n).index.tolist()
          if weighting=="inverse_vol" or strategy=="DYNAMIC PLUS":
            v=vol.loc[d].reindex(chosen).replace(0,np.nan)
            inv=(1/v).replace([np.inf,-np.inf],np.nan).dropna()
            w=(inv/inv.sum()).to_dict() if len(inv) else {t:1/len(chosen) for t in chosen}
          else: w={t:1/len(chosen) for t in chosen}
          if strategy=="DYNAMIC PLUS" and not risk_on:
            cash=[t for t in chosen if u.set_index("ticker").category.get(t)=="monetary"]
            if cash:
              w={t:v*.5 for t,v in w.items()}
              w[cash[0]]=w.get(cash[0],0)+.5
          turnover=sum(abs(w.get(t,0)-prev.get(t,0)) for t in set(w)|set(prev))
          gross=sum(weight*rets.at[execd,t] for t,weight in w.items() if pd.notna(rets.at[execd,t]))
          ter_drag=sum(weight*ter.get(t,.002)/12 for t,weight in w.items())
          net=gross-turnover*COST_BPS/10000-ter_drag
          equity*=1+net
          path.append((execd,net,";".join(w)))
          prev=w
        if not path: continue
        ser=pd.Series({d:r for d,r,_ in path})
        result[f"{strategy}|top{n}|{weighting}"]={"metrics":metrics(ser),
           "latest_holdings":path[-1][2].split(";")}
    bench=rets["ACWI"].dropna()
    bench=bench[bench.index>=last-pd.DateOffset(years=years)]
    result["ACWI|buy_hold"]={"metrics":metrics(bench),"latest_holdings":["ACWI"]}
    report={"model":"DCR v1.1","mode":args.period,"generated_at":datetime.now(timezone.utc).isoformat(),
      "requested_years":years,"data_start":str(px.index.min().date()),"data_end":str(last.date()),
      "downloaded_tickers":list(px.columns),"missing_tickers":sorted(set(tickers)-set(px.columns)),"download_failed_batches":download_failed,
      "assumptions":{"price":"Yahoo adjusted prices via auto_adjust","rebalance":"monthly",
      "execution":"next monthly close proxy, not next-session fill","transaction_cost_bps":COST_BPS,
      "TER":"annual TER from universe.csv, deducted monthly",
      "bias":"Current ETF universe; survivorship/selection bias present."},"results":result}
    OUT.mkdir(exist_ok=True)
    (OUT/"results.json").write_text(json.dumps(report,indent=2,allow_nan=False),encoding="utf-8")
    lines=["# DCR — quick backtest",f"Mode: {args.period} ({years} years)",f"Data: {report['data_start']} to {report['data_end']}","","| Model | CAGR | Volatility | Max drawdown | Sharpe |","|---|---:|---:|---:|---:|"]
    for k,v in result.items():
      m=v["metrics"]
      lines.append(f"| {k} | {m.get('cagr',0):.1%} | {m.get('volatility',0):.1%} | {m.get('max_drawdown',0):.1%} | {m.get('sharpe_rf0',0):.2f} |")
    lines += ["","**Preliminary results.** Current ETF list causes survivorship/selection bias. Monthly close is an execution proxy. Results are not forecasts."]
    (OUT/"report.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
    print(f"DCR {args.period}: {len(result)} portfolios, {len(px.columns)} tickers, data through {last.date()}")

if __name__=="__main__": main()
