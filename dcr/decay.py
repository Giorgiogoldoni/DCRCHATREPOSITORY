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
    # Fetch the required benchmark alone so Yahoo's timezone SQLite cache is not
    # contended by the multithreaded ETF batches.
    tickers=list(tickers)
    if "ACWI" in tickers:
        try:
            br=yf.download("ACWI",start="2005-01-01",auto_adjust=True,progress=False,threads=False,timeout=45)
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
    if "ACWI" not in px.columns:
        try:
            bench=yf.download("ACWI",start="2005-01-01",auto_adjust=True,progress=False,threads=False,timeout=45)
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

def recovery_event(path):
    """Single-price-path episode. Entry wealth=1; event times are months from entry."""
    items=sorted((int(h),float(v)) for h,v in path.items() if pd.notna(v))
    if not items: return {"status":"insufficient_followup","observed_horizon":0}
    hs=np.array([x[0] for x in items],dtype=int); vals=np.array([x[1] for x in items],dtype=float)
    ti=int(np.argmin(vals)); trough=float(vals[ti]); th=int(hs[ti]); horizon=int(hs[-1])
    out={"observed_horizon":horizon,"trough_month":th,"trough_value":trough,
      "drawdown_pct":trough-1,"recovery50_level":None,"recovery50_month":None,
      "peak_month":None,"peak_value":None,"recovery_gain_pct":None,"decay50_level":None,
      "decay_month":None,"months_trough_to_recovery50":None,"months_trough_to_peak":None,
      "months_peak_to_decay":None,"months_trough_to_decay":None,"months_entry_to_recovery50":None,
      "months_entry_to_decay":None,"months_after_recovery50_to_full_recovery":None,
      "months_after_recovery50_to_giveback50":None,"post_recovery_outcome":"not_recovered_50pct",
      "post_recovery_followup_months":0}
    if trough>=1:
        out["status"]="no_drawdown"; return out
    # 100 -> 40 -> 70: recovery starts at 40; 70 confirms half the loss recovered.
    confirm=trough+(1-trough)*0.5; out["recovery50_level"]=confirm
    ix=np.where((hs>th)&(vals>=confirm))[0]
    if not len(ix):
        out["status"]="not_recovered_50pct_censored" if horizon<MAX_HORIZON else "not_recovered_50pct_36m"
        return out
    ci=int(ix[0]); ch=int(hs[ci]); out["recovery50_month"]=ch
    out["months_trough_to_recovery50"]=ch-th; out["months_entry_to_recovery50"]=ch
    pi=ti+int(np.argmax(vals[ti:])); peak=float(vals[pi]); ph=int(hs[pi])
    out["peak_month"]=ph; out["peak_value"]=peak
    out["recovery_gain_pct"]=peak/trough-1 if trough>0 else None
    out["months_trough_to_peak"]=ph-th
    # Competing barriers after confirmation: return to entry vs surrender half of the rebound to confirmation.
    giveback=trough+(confirm-trough)*0.5
    out["post_recovery_followup_months"]=max(0,horizon-ch)
    post_h=hs[ci+1:]; post_v=vals[ci+1:]
    fi=np.where(post_v>=1.0)[0]; gi=np.where(post_v<=giveback)[0]
    fm=int(post_h[fi[0]]-ch) if len(fi) else None
    gm=int(post_h[gi[0]]-ch) if len(gi) else None
    out["months_after_recovery50_to_full_recovery"]=fm
    out["months_after_recovery50_to_giveback50"]=gm
    if fm is not None and (gm is None or fm<gm): out["post_recovery_outcome"]="full_recovery_first"
    elif gm is not None and (fm is None or gm<fm): out["post_recovery_outcome"]="giveback50_first"
    elif fm is not None and gm is not None: out["post_recovery_outcome"]="same_month_both"
    elif horizon-ch>=MAX_HORIZON: out["post_recovery_outcome"]="unresolved_36m"
    else: out["post_recovery_outcome"]="right_censored"
    decay=trough+(peak-trough)*0.5; out["decay50_level"]=decay
    dx=np.where((hs>ph)&(vals<=decay))[0]
    if len(dx):
        dh=int(hs[dx[0]]); out["decay_month"]=dh
        out["months_peak_to_decay"]=dh-ph; out["months_trough_to_decay"]=dh-th
        out["months_entry_to_decay"]=dh; out["status"]="decayed_50pct"
    else:
        out["status"]="recovery_not_decayed_censored" if horizon<MAX_HORIZON else "recovery_not_decayed_36m"
    return out


def dcr_group(category, name, asset_class=''):
    """Mutually exclusive groups; do not mix leveraged products or commodities with cash equities."""
    c=str(category or "").lower(); n=str(name or "").lower(); asset=str(asset_class or "").lower()
    if asset=="commodity" and ("lever" in c or "short" in c): return "commodities_leveraged"
    if asset=="commodity": return "commodities"
    if "commodity" in c and "lever" in c: return "commodities_leveraged"
    if "leveraged_short" in c or "short" in c or "inverse" in n or " bear " in n: return "leveraged_short"
    if "leveraged_long" in c or ("lever" in c and "short" not in c): return "leveraged_long"
    if "commodity" in c or any(x in n for x in ["gold","silver","copper","oil","crude","natural gas","uranium","wheat","commodity","platinum"]): return "commodities"
    if "bond" in c: return "bonds"
    if "monetary" in c: return "monetary"
    if "factor" in c or any(x in n for x in ["momentum","value","quality","minimum volatility","dividend","multifactor"]): return "factor"
    theme_terms=["artificial intelligence","robot","automation","semiconductor","chip","clean energy","solar","wind","hydrogen","renewable","cyber","biotech","biotechnology","genomic","defence","defense","aerospace","electric vehicle","battery","lithium","gaming","space","water"]
    if "thematic" in c or "theme" in c or any(x in n for x in theme_terms):
        if any(x in n for x in ["artificial intelligence","robot","automation"]): return "thematic_ai_robotics"
        if any(x in n for x in ["semiconductor","chip"]): return "thematic_semiconductors"
        if any(x in n for x in ["clean energy","solar","wind","hydrogen","renewable"]): return "thematic_clean_energy"
        if any(x in n for x in ["cyber","security"]): return "thematic_cybersecurity"
        if any(x in n for x in ["biotech","biotechnology","genomic"]): return "thematic_biotech"
        if any(x in n for x in ["health","medical"]): return "thematic_health"
        if any(x in n for x in ["defence","defense","aerospace"]): return "thematic_defence_aerospace"
        if any(x in n for x in ["electric vehicle","battery","lithium"]): return "thematic_electric_mobility"
        return "thematic_other"
    # Broad global equity must not be swept into geography because its name contains MSCI/FTSE.
    if any(x in n for x in ["msci world","ftse all-world","ftse all world","msci acwi","global equity","all country world"]):
        return "global_equity"
    # Sector exposure is separated from country/region classifications.
    if any(x in n for x in ["technology","financial","healthcare","health care","energy","industrial","consumer","utilities","real estate","materials","communication services"]):
        return "sector"
    if any(x in n for x in ["china","india","japan","nikkei","europe","euro stoxx","stoxx 600","s&p 500","nasdaq 100","russell 2000","msci usa","united states","emerging markets","msci em"]):
        if "china" in n: return "geographic_china"
        if "india" in n: return "geographic_india"
        if "japan" in n or "nikkei" in n: return "geographic_japan"
        if "europe" in n or "euro stoxx" in n or "stoxx 600" in n: return "geographic_europe"
        if any(x in n for x in ["usa","u.s.","s&p 500","nasdaq 100","russell 2000","msci usa","united states"]): return "geographic_usa"
        if any(x in n for x in ["emerging markets","msci em"]): return "geographic_emerging_markets"
        return "geographic_other"
    if c=="geographic": return "geographic_other"
    if c in ("global","equity_global_sector","benchmark"): return "global_equity"
    return "equity_other"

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
            basket=sum(v*(px.at[date,t]/px.at[entry,t]-1) for t,v in valid)/invested-COST_BPS/10000
            bench=px.at[date,"ACWI"]/px.at[entry,"ACWI"]-1
            basket_path[h]=1+basket
            records.append({"strategy":strategy,"top_n":n,"weighting":weighting,"family":family,
              "holding_months":h,"signal_date":signal.date().isoformat(),"entry_date":entry.date().isoformat(),
              "exit_date":date.date().isoformat(),"basket_return":basket,"acwi_return":bench,
              "excess_return":basket-bench})
          portfolio_events.append({"strategy":strategy,"top_n":n,"weighting":weighting,"family":family,
             "signal_date":signal.date().isoformat(),"entry_date":entry.date().isoformat(),
             **recovery_event(basket_path)})
    # Independent ETF episodes: one observation per ETF and monthly entry, never per portfolio.
    asset_events=[]
    for t in assets:
      if t not in meta.index: continue
      category=str(meta.at[t,"category"]) if "category" in meta.columns else "unclassified"
      name=str(meta.at[t,"name"]) if "name" in meta.columns else t
      asset_class=str(meta.at[t,"asset_class"]) if "asset_class" in meta.columns else ""
      group=dcr_group(category,name,asset_class)
      for i in range(13,len(px.index)-1):
        entry=px.index[i]
        if pd.isna(px.at[entry,t]) or px.at[entry,t]<=0: continue
        path={}
        for h in range(1,MAX_HORIZON+1):
          j=i+h
          if j>=len(px.index): break
          pval=px.at[px.index[j],t]
          if pd.notna(pval): path[h]=pval/px.at[entry,t]
        asset_events.append({"ticker":t,"name":name,"category":category,"asset_class":asset_class,"dcr_group":group,
          "entry_date":entry.date().isoformat(),**recovery_event(path)})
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
    # ETF-only statistics; no strategy/top-N/weighting duplicates.
    recovered=aev[aev.recovery50_month.notna()].copy()
    ranking=recovered.groupby("dcr_group").agg(
      episodes=("ticker","size"),unique_etfs=("ticker","nunique"),
      min_months_trough_to_recovery50=("months_trough_to_recovery50","min"),
      max_months_trough_to_recovery50=("months_trough_to_recovery50","max"),
      mean_months_trough_to_recovery50=("months_trough_to_recovery50","mean"),
      median_months_trough_to_recovery50=("months_trough_to_recovery50","median"),
      mean_drawdown=("drawdown_pct","mean")).reset_index()
    status_asset=aev.groupby(["dcr_group","status"]).agg(
      episodes=("ticker","size"),unique_etfs=("ticker","nunique")).reset_index()
    ticker_recovery=recovered.groupby(["dcr_group","ticker","name"]).agg(
      episodes=("ticker","size"),
      min_months=("months_trough_to_recovery50","min"),
      max_months=("months_trough_to_recovery50","max"),
      mean_months=("months_trough_to_recovery50","mean"),
      median_months=("months_trough_to_recovery50","median"),
      mean_drawdown=("drawdown_pct","mean")).reset_index()
    ticker_recovery=ticker_recovery.sort_values(["dcr_group","mean_months","ticker"])
    decayed_assets=aev[aev.status=="decayed_50pct"].copy()
    decay_group=decayed_assets.groupby("dcr_group").agg(
      episodes=("ticker","size"),unique_etfs=("ticker","nunique"),
      min_months=("months_trough_to_decay","min"),
      max_months=("months_trough_to_decay","max"),
      mean_months=("months_trough_to_decay","mean"),
      median_months=("months_trough_to_decay","median"),
      mean_peak_to_decay=("months_peak_to_decay","mean")).reset_index()
    ticker_decay=decayed_assets.groupby(["dcr_group","ticker","name"]).agg(
      episodes=("ticker","size"),
      min_months=("months_trough_to_decay","min"),
      max_months=("months_trough_to_decay","max"),
      mean_months=("months_trough_to_decay","mean"),
      median_months=("months_trough_to_decay","median"),
      mean_peak_to_decay=("months_peak_to_decay","mean")).reset_index()
    ticker_decay=ticker_decay.sort_values(["dcr_group","mean_months","ticker"])
    # Competing-risk probabilities from the recovery-50% confirmation.
    post=recovered[recovered.recovery50_month.notna()]
    def probability_table(frame, group_name=None):
      rows=[]
      for month in range(1,MAX_HORIZON+1):
        eligible=frame[(frame.post_recovery_followup_months>=month) |
          (frame.months_after_recovery50_to_full_recovery.notna() & (frame.months_after_recovery50_to_full_recovery<=month)) |
          (frame.months_after_recovery50_to_giveback50.notna() & (frame.months_after_recovery50_to_giveback50<=month))]
        full=((eligible.months_after_recovery50_to_full_recovery.notna()) &
          (eligible.months_after_recovery50_to_full_recovery<=month) &
          ((eligible.months_after_recovery50_to_giveback50.isna()) |
           (eligible.months_after_recovery50_to_full_recovery<eligible.months_after_recovery50_to_giveback50))).sum()
        give=((eligible.months_after_recovery50_to_giveback50.notna()) &
          (eligible.months_after_recovery50_to_giveback50<=month) &
          ((eligible.months_after_recovery50_to_full_recovery.isna()) |
           (eligible.months_after_recovery50_to_giveback50<eligible.months_after_recovery50_to_full_recovery))).sum()
        denom=len(eligible)
        row={"months_after_recovery50":month,"eligible_events":denom,
          "full_recovery_first":int(full),"giveback50_first":int(give),
          "prob_full_recovery_first":float(full/denom) if denom else np.nan,
          "prob_giveback50_first":float(give/denom) if denom else np.nan,
          "unresolved_share":float(max(0,denom-full-give)/denom) if denom else np.nan}
        if group_name is not None: row["dcr_group"]=group_name
        rows.append(row)
      return rows
    post_summary=pd.DataFrame(probability_table(post))
    post_group_rows=[]
    for group,gdf in post.groupby("dcr_group"):
      post_group_rows.extend(probability_table(gdf,group))
    post_group_summary=pd.DataFrame(post_group_rows)
    OUT.mkdir(exist_ok=True)
    summary.to_csv(OUT/"decay.csv",index=False); d.to_csv(OUT/"decay_cohorts.csv",index=False)
    ev.to_csv(OUT/"decay_events.csv",index=False); es.to_csv(OUT/"decay_event_summary.csv",index=False)
    status.to_csv(OUT/"decay_status.csv",index=False); aev.to_csv(OUT/"decay_asset_events.csv",index=False)
    ranking.to_csv(OUT/"decay_asset_recovery_ranking.csv",index=False)
    ticker_recovery.to_csv(OUT/"decay_asset_ticker_recovery_ranking.csv",index=False)
    decay_group.to_csv(OUT/"decay_asset_decay_group_summary.csv",index=False)
    ticker_decay.to_csv(OUT/"decay_asset_ticker_decay_ranking.csv",index=False)
    status_asset.to_csv(OUT/"decay_asset_status.csv",index=False)
    post_summary.to_csv(OUT/"decay_post_recovery_probability.csv",index=False)
    post_group_summary.to_csv(OUT/"decay_post_recovery_probability_by_group.csv",index=False)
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
      "Prezzi Yahoo auto_adjust=True: il TER non viene sottratto una seconda volta perché è già incorporato nel valore/prezzo dell'ETF. Costo di ingresso panieri 10 bps; dati mensili a fine mese.",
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
    report += ["","## ETF singoli — ranking dei tempi di recupero del 50%",
      "Una osservazione per ETF e data d'ingresso mensile; nessuna duplicazione per strategia, Top-N o peso. Le categorie leveraged/short, commodities, bond e monetary sono tenute separate.",
      "| Gruppo | Episodi recuperati | ETF unici | Min mesi | Max mesi | Media mesi | Mediana mesi | Drawdown medio |",
      "|---|---:|---:|---:|---:|---:|---:|---:|"]
    for r in ranking.itertuples(index=False):
      report.append(f"| {r.dcr_group} | {r.episodes} | {r.unique_etfs} | {r.min_months_trough_to_recovery50} | {r.max_months_trough_to_recovery50} | {r.mean_months_trough_to_recovery50:.1f} | {r.median_months_trough_to_recovery50:.1f} | {r.mean_drawdown:.1%} |")
    report += ["","## Tempi di decadimento — sintesi per gruppo",
      "| Gruppo | Episodi decaduti | ETF unici | Min mesi dal minimo | Max mesi dal minimo | Media | Mediana | Media picco-decadimento |",
      "|---|---:|---:|---:|---:|---:|---:|---:|"]
    for r in decay_group.itertuples(index=False):
      report.append(f"| {r.dcr_group} | {r.episodes} | {r.unique_etfs} | {r.min_months} | {r.max_months} | {r.mean_months:.1f} | {r.median_months:.1f} | {r.mean_peak_to_decay:.1f} |")
    report += ["","Classifiche per singolo ETF: decay_asset_ticker_recovery_ranking.csv (tempi di recupero) e decay_asset_ticker_decay_ranking.csv (tempi di decadimento)."]
    report += ["","## Dopo il recupero del 50% — probabilità cumulative",
      "Successo = ritorno al prezzo d'ingresso prima di restituire metà del recupero già effettuato. Insuccesso = restituzione di metà del recupero prima del ritorno al prezzo d'ingresso. Gli episodi senza follow-up sufficiente sono censurati.",
      "| Mesi dal recupero 50% | Episodi eleggibili | Ritorno a pari prima | Restituzione 50% prima | Non risolti |",
      "|---:|---:|---:|---:|---:|"]
    for r in post_summary.itertuples(index=False):
      report.append(f"| {r.months_after_recovery50} | {r.eligible_events} | {r.prob_full_recovery_first:.1%} | {r.prob_giveback50_first:.1%} | {r.unresolved_share:.1%} |")
    report += ["","## Stato episodi ETF singoli","","| Gruppo | Stato | Episodi | ETF unici |","|---|---|---:|---:|"]
    for r in status_asset.itertuples(index=False):
      report.append(f"| {r.dcr_group} | {r.status} | {r.episodes} | {r.unique_etfs} |")
    report += ["","Dettaglio ETF: decay_asset_events.csv; ranking per gruppo: decay_asset_recovery_ranking.csv; ranking ETF: decay_asset_ticker_recovery_ranking.csv e decay_asset_ticker_decay_ranking.csv; probabilità per gruppo: decay_post_recovery_probability_by_group.csv; copertura: coverage.csv."]

    (OUT/"decay_report.md").write_text("\n".join(report)+"\n",encoding="utf-8")
    print(f"DCR decay: {len(u)-1} strumenti; {len(d)} osservazioni coorte-orizzonte; {len(ev)} coorti; {len(aev)} eventi ETF; {len(decayed)} decadimenti paniere. Dati fino al {px.index[-1].date()}")

if __name__=="__main__":
    main()
