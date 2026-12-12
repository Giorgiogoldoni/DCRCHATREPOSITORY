from pathlib import Path
import time
import numpy as np
import pandas as pd
import yfinance as yf

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"dcr"
COST_BPS=10
BATCH=40
MAX_HORIZON=36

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

def recovery_event(path):
    # Wealth path after entry; reference price at entry is 1.0.
    items=sorted((int(h),float(v)) for h,v in path.items() if pd.notna(v))
    if not items: return {"status":"insufficient_followup","observed_horizon":0}
    hs=np.array([x[0] for x in items]); vals=np.array([x[1] for x in items])
    ti=int(np.argmin(vals)); trough=float(vals[ti]); th=int(hs[ti])
    out={"observed_horizon":int(hs[-1]),"trough_month":th,"trough_value":trough,
         "drawdown_pct":trough-1,"recovery50_level":None,"recovery50_month":None,
         "peak_month":None,"peak_value":None,"recovery_gain_pct":None,
         "decay50_level":None,"decay_month":None,
         "months_trough_to_recovery50":None,"months_trough_to_peak":None,
         "months_peak_to_decay":None,"months_trough_to_decay":None,
         "months_entry_to_recovery50":None,"months_entry_to_decay":None}
    if trough>=1:
        out["status"]="no_drawdown"; return out
    # 100 -> 40: recovery starts at 40; halfway-loss confirmation is 70.
    confirm=trough+(1-trough)*0.5
    out["recovery50_level"]=confirm
    ix=np.where((hs>th)&(vals>=confirm))[0]
    if not len(ix):
        out["status"]="not_recovered_50pct"; return out
    ch=int(hs[ix[0]])
    out["recovery50_month"]=ch
    out["months_trough_to_recovery50"]=ch-th
    out["months_entry_to_recovery50"]=ch
    pi=ti+int(np.argmax(vals[ti:]))
    peak=float(vals[pi]); ph=int(hs[pi])
    out["peak_month"]=ph; out["peak_value"]=peak
    out["recovery_gain_pct"]=peak/trough-1 if trough>0 else None
    out["months_trough_to_peak"]=ph-th
    # Decay is triggered after the peak when half of the rebound from trough is surrendered.
    decay=trough+(peak-trough)*0.5
    out["decay50_level"]=decay
    out["months_trough_to_decay"]=None
    dx=np.where((hs>ph)&(vals<=decay))[0]
    if len(dx):
        dh=int(hs[dx[0]])
        out["decay_month"]=dh
        out["months_peak_to_decay"]=dh-ph
        out["months_trough_to_decay"]=dh-th
        out["months_entry_to_decay"]=dh
        out["status"]="decayed_50pct"
    else:
        out["status"]="recovery_not_decayed"
    return out

def main():
    u=pd.read_csv(ROOT/"universe.csv").drop_duplicates("ticker").fillna("")
    px,failed=download_monthly(u.ticker.tolist())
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
    records=[]; portfolio_events=[]; asset_events=[]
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
            fam=cats.get(t,"unclassified"); fam_weights[fam]=fam_weights.get(fam,0)+v
          family=max(fam_weights,key=fam_weights.get) if fam_weights and max(fam_weights.values())>=.6 else "mixed"
          basket_path={}
          for h in range(1,MAX_HORIZON+1):
            j=i+h
            if j>=len(px.index): break
            date=px.index[j]
            valid=[(t,v) for t,v in w.items() if pd.notna(px.at[entry,t]) and pd.notna(px.at[date,t]) and px.at[entry,t]>0]
            invested=sum(v for _,v in valid)
            if invested<=0 or pd.isna(px.at[date,"ACWI"]): continue
            basket=sum(v*((px.at[date,t]/px.at[entry,t])*(1-float(ter.get(t,.002) or .002))**(h/12)-1) for t,v in valid)/invested-COST_BPS/10000
            bench=px.at[date,"ACWI"]/px.at[entry,"ACWI"]-1
            basket_path[h]=1+basket
            records.append({"strategy":strategy,"top_n":n,"weighting":weighting,"family":family,
              "holding_months":h,"signal_date":signal.date().isoformat(),"entry_date":entry.date().isoformat(),
              "exit_date":date.date().isoformat(),"basket_return":basket,"acwi_return":bench,
              "excess_return":basket-bench})
          portfolio_events.append({"strategy":strategy,"top_n":n,"weighting":weighting,"family":family,
             "signal_date":signal.date().isoformat(),"entry_date":entry.date().isoformat(),
             **recovery_event(basket_path)})
          for t,weight in w.items():
            if t not in px or pd.isna(px.at[entry,t]) or px.at[entry,t]<=0: continue
            path={}; annual_ter=float(ter.get(t,.002) or .002)
            for h in range(1,MAX_HORIZON+1):
              j=i+h
              if j>=len(px.index): break
              pval=px.at[px.index[j],t]
              if pd.notna(pval): path[h]=(pval/px.at[entry,t])*(1-annual_ter)**(h/12)
            asset_events.append({"strategy":strategy,"top_n":n,"weighting":weighting,
              "ticker":t,"name":meta.at[t,"name"] if "name" in meta.columns else t,
              "category":cats.get(t,"unclassified"),"weight_at_entry":weight,
              "signal_date":signal.date().isoformat(),"entry_date":entry.date().isoformat(),
              **recovery_event(path)})
    d=pd.DataFrame(records)
    if d.empty: raise RuntimeError("No valid decay cohorts")
    keys=["strategy","top_n","weighting","family","holding_months"]
    summary=d.groupby(keys).agg(observations=("basket_return","size"),
      mean_return=("basket_return","mean"),median_return=("basket_return","median"),
      positive_return_rate=("basket_return",lambda x:(x>0).mean()),
      mean_excess_vs_acwi=("excess_return","mean"),
      positive_excess_rate=("excess_return",lambda x:(x>0).mean())).reset_index()
    ev=pd.DataFrame(portfolio_events); aev=pd.DataFrame(asset_events)
    ekeys=["strategy","top_n","weighting","family"]
    decayed=ev[ev.status=="decayed_50pct"]
    es=decayed.groupby(ekeys).agg(events=("status","size"),
      min_months_from_trough=("months_trough_to_decay","min"),
      max_months_from_trough=("months_trough_to_decay","max"),
      mean_months_from_trough=("months_trough_to_decay","mean"),
      median_months_from_trough=("months_trough_to_decay","median"),
      mean_months_peak_to_decay=("months_peak_to_decay","mean")).reset_index()
    status=ev.groupby(ekeys+["status"]).size().rename("cohorts").reset_index()
    aset=aev.groupby(["strategy","category","status"]).agg(
      observations=("ticker","size"),unique_etfs=("ticker","nunique"),
      mean_drawdown=("drawdown_pct","mean"),
      mean_months_trough_to_recovery50=("months_trough_to_recovery50","mean"),
      mean_months_trough_to_decay=("months_trough_to_decay","mean"),
      median_months_trough_to_decay=("months_trough_to_decay","median")).reset_index()
    OUT.mkdir(exist_ok=True)
    summary.to_csv(OUT/"decay.csv",index=False); d.to_csv(OUT/"decay_cohorts.csv",index=False)
    ev.to_csv(OUT/"decay_events.csv",index=False); es.to_csv(OUT/"decay_event_summary.csv",index=False)
    status.to_csv(OUT/"decay_status.csv",index=False); aev.to_csv(OUT/"decay_asset_events.csv",index=False)
    aset.to_csv(OUT/"decay_asset_summary.csv",index=False)
    coverage=[]
    for r in u.itertuples(index=False):
      t=r.ticker; ser=px[t].dropna() if t in px else pd.Series(dtype=float)
      coverage.append({"ticker":t,"name":r.name,"category":r.category,"product_type":r.product_type,
        "first_price":str(ser.index.min().date()) if len(ser) else "",
        "last_price":str(ser.index.max().date()) if len(ser) else "",
        "monthly_observations":len(ser),"eligible_36m":bool(len(ser)>=49)})
    pd.DataFrame(coverage).to_csv(OUT/"coverage.csv",index=False)
    uc=u.groupby(["product_type","category"]).size().reset_index(name="instruments")
    report=["# DCR — recupero e decadimento assoluto degli ETF","",
      f"Prezzi fino al {px.index[-1].date()}; universo sorgente {len(u)-1} strumenti più ACWI.",
      f"Prezzi disponibili {len(px.columns)-1}; simboli in batch falliti/vuoti {len(failed)}. Copertura per simbolo in coverage.csv.",
      "## Regola primaria: prezzo adjusted, non confronto con ACWI",
      "Il riferimento è il prezzo adjusted all'ingresso (wealth=1). Il recupero parte dal minimo successivo.",
      "La conferma del recupero del 50% della perdita è il livello a metà tra ingresso e minimo: esempio 100 -> 40 -> 70. Il recupero parte da 40, 70 è solo la conferma.",
      "Dopo il minimo si misura il massimo raggiunto. Il decadimento scatta quando restituisce il 50% del guadagno tra minimo e massimo: minimo 40, massimo 120, soglia 80.",
      "Sono misurati separatamente minimo-conferma, minimo-massimo, massimo-decadimento e ingresso-decadimento. Stati senza conferma o senza decadimento sono censurati, non forzati.",
      "La regola è applicata ai singoli ETF selezionati e ai panieri statici delle coorti mensili. ACWI resta confronto secondario.",
      "Prezzi Yahoo auto_adjust=True; TER stimato dedotto nel tempo; costo di ingresso panieri 10 bps; dati mensili a fine mese.",
      "Le coorti si sovrappongono e non sono indipendenti. L'universo corrente comporta survivorship/selection bias; verificare coverage.csv.",
      "## Universo per prodotto e categoria","","| Prodotto | Categoria | Strumenti |","|---|---|---:|"]
    for r in uc.itertuples(index=False): report.append(f"| {r.product_type} | {r.category} | {r.instruments} |")
    report += ["","## Tempi di decadimento panieri","","| Strategia | Top N | Peso | Famiglia | Eventi | Min | Max | Media dal minimo | Mediana | Media picco-decadimento |","|---|---:|---|---|---:|---:|---:|---:|---:|---:|"]
    for r in es.itertuples(index=False):
      report.append(f"| {r.strategy} | {r.top_n} | {r.weighting} | {r.family} | {r.events} | {r.min_months_from_trough} | {r.max_months_from_trough} | {r.mean_months_from_trough:.1f} | {r.median_months_from_trough:.1f} | {r.mean_months_peak_to_decay:.1f} |")
    report += ["","## Stato panieri","","| Strategia | Top N | Peso | Famiglia | Stato | Coorti |","|---|---:|---|---|---|---:|"]
    for r in status.itertuples(index=False): report.append(f"| {r.strategy} | {r.top_n} | {r.weighting} | {r.family} | {r.status} | {r.cohorts} |")
    report += ["","## Rendimento assoluto per orizzonte","","| Strategia | Top N | Peso | Famiglia | Mesi | Coorti | Rendimento medio | Positivi | Extra vs ACWI |","|---|---:|---|---|---:|---:|---:|---:|---:|"]
    for r in summary.itertuples(index=False):
      report.append(f"| {r.strategy} | {r.top_n} | {r.weighting} | {r.family} | {r.holding_months} | {r.observations} | {r.mean_return:.1%} | {r.positive_return_rate:.1%} | {r.mean_excess_vs_acwi:.1%} |")
    report += ["","## Singoli ETF","Dettaglio: decay_asset_events.csv; sintesi per strategia/categoria/stato: decay_asset_summary.csv."]
    (OUT/"decay_report.md").write_text("\n".join(report)+"\n",encoding="utf-8")
    print(f"DCR decay: {len(u)-1} strumenti; {len(d)} osservazioni coorte-orizzonte; {len(ev)} coorti; {len(aev)} eventi ETF; {len(decayed)} decadimenti paniere. Dati fino al {px.index[-1].date()}")

if __name__=="__main__":
    main()
