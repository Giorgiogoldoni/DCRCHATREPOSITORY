#!/usr/bin/env python3
"""Build the DCR investable universe from BIGCHATGPT, SNIPERCHATGPT and Geografia sources.
Only Yahoo symbols explicitly present in source masters are accepted; no exchange suffix is guessed.
"""
from pathlib import Path
import csv, io, json, re, time, urllib.request
import pandas as pd

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"universe.csv"
URLS={
 "core":"https://raw.githubusercontent.com/Giorgiogoldoni/core/main/data/tickers_universe.json",
 "sniper":"https://raw.githubusercontent.com/Giorgiogoldoni/sniperchatgpt/main/data/instrument_universe.json",
 "geo_country":"https://raw.githubusercontent.com/Giorgiogoldoni/geografiachatgpt/main/ucits_country_universe_seed_2026-11-18.csv",
 "geo_logical":"https://raw.githubusercontent.com/Giorgiogoldoni/geografiachatgpt/main/logical_invest_universe.csv",
}
ISHARES=re.compile(r"ISHARES|^ISH|^IS[. ]",re.I)
INVERSE=re.compile(r"-\s?\d\s?X|\bINVERSE\b|\bBEAR\b|\bSHORT\b",re.I)
LEVER=re.compile(r"\b[23456]\s?X\b|LEVERAG",re.I)

def get(url):
    req=urllib.request.Request(url,headers={"User-Agent":"DCR-universe-builder/1.0"})
    with urllib.request.urlopen(req,timeout=90) as r: return r.read().decode("utf-8-sig")

def category(name, asset=""):
    s=(name or "").lower()
    if any(x in s for x in ["country","msci ","ftse ","dax","cac ","ibex","nikkei","hang seng","china","india","japan","taiwan","korea","brazil","mexico","poland","italy","germany","france","spain","australia","singapore","south africa","turkey","europe 600","em latin","frontier","emerging markets","developed markets"]): return "geographic"
    if any(x in s for x in ["clean energy","energy transition","solar","wind","hydrogen","electric vehicle","battery","robot","automation","artificial intelligence","artificial intel","cloud","cyber","semiconductor","digitalisation","biotech","health innovation","water","defence","aerospace","space","gaming","metaverse","blockchain","infrastructure","nuclear","uranium"]): return "thematic"
    if any(x in s for x in ["momentum","value","quality","minimum volatility","min volatility","dividend","small cap","small-cap","equal weight","multifactor","multi factor","factor"]): return "factor"
    if any(x in s for x in ["overnight","ultrashort","ultra-short","money market","monetary","cash"]): return "monetary"\n    if asset=="bond" or any(x in s for x in ["bond","treasury","government","corporate","high yield","aggregate","duration","floating rate"]): return "bond"
    if asset=="commodity" or any(x in s for x in ["gold","silver","platinum","palladium","crude","oil","natural gas","commodity","copper","wheat","corn","broad basket"]): return "commodity"
    if asset=="leva_short": return "leveraged_short"
    return "equity_global_sector"

def main():
    core=json.loads(get(URLS["core"]))["instruments"]
    sniper=json.loads(get(URLS["sniper"]))["instruments"]
    # Reproduce BIGCHATGPT/scripts/build.py selection rule exactly.
    mi=[x for x in core if str(x.get("ticker_yf","")).endswith(".MI")]
    mi_isin={x.get("isin") for x in mi}
    de=[x for x in core if str(x.get("ticker_yf","")).endswith(".DE") and ISHARES.search(x.get("name","")) and x.get("isin") not in mi_isin]
    selected={}
    def add(ticker,name,isin="",ptype="ETF",asset="",leveraged=False,source="",ter=.002,cat=None):
        ticker=str(ticker or "").strip()
        if not ticker or ticker.lower() in ("nan","none") or "." not in ticker: return
        rec={"ticker":ticker,"name":str(name or ticker).strip(),"category":cat or ("leveraged_short" if (asset=="leva_short" or INVERSE.search(str(name or ""))) else "leveraged_long" if leveraged else category(name,asset)),
             "ter":float(ter or .002),"isin":str(isin or ""),"product_type":str(ptype or "ETF"),
             "asset_class":str(asset or ""),"leveraged":bool(leveraged),"source":source}
        old=selected.get(ticker)
        # Prefer an ISIN-backed BIGCHATGPT record, then enrich from other sources.
        if old is None or (not old["isin"] and rec["isin"]): selected[ticker]=rec
        elif old:
            old["source"]=";".join(sorted(set(old["source"].split(";")+source.split(";"))))
            if old["category"] in ("equity_global_sector","geographic") and rec["category"] in ("thematic","factor","geographic"): old["category"]=rec["category"]
            old["leveraged"]=old["leveraged"] or rec["leveraged"]
    for x in mi+de:
        add(x.get("ticker_yf"),x.get("name"),x.get("isin"),x.get("product_type"),x.get("asset_class"),
            x.get("is_leveraged") or bool(INVERSE.search(x.get("name",""))),"BIGCHATGPT")
    core_isin={str(x.get("isin","")):x for x in core if x.get("isin")}
    core_ticker={str(x.get("ticker_yf","")).upper():x for x in core}
    # SNIPER symbols are exact Yahoo Finance symbols; keep leveraged/short/commodity products as distinct cohorts.
    for x in sniper:
        t=x.get("yahoo") or x.get("id")
        add(t,x.get("name"),"", "ETP" if "MATERIE" in str(x.get("classification","")) else "ETF",
            "commodity" if "MATERIE" in str(x.get("classification","")) else "leva_short",
            x.get("leveraged") or x.get("short"),"SNIPERCHATGPT",
            cat=("leveraged_short" if x.get("short") or x.get("classification")=="LEVA_SHORT" else "leveraged_long" if x.get("leveraged") or x.get("classification")=="LEVA_LONG" else "commodity_leveraged" if "LEVA" in str(x.get("classification","")) else "commodity"))
    # Geografia UCITS country candidates: add only when the ISIN exists in CORE, so the exact Yahoo listing is known.
    country_rows=list(csv.DictReader(io.StringIO(get(URLS["geo_country"]))))
    geo_added=0
    for x in country_rows:
        fund=core_isin.get(str(x.get("isin","")).strip())
        if fund:
            add(fund.get("ticker_yf"),fund.get("name"),fund.get("isin"),fund.get("product_type"),fund.get("asset_class"),
                fund.get("is_leveraged"),"GEOGRAFIA_COUNTRY",cat="geographic"); geo_added+=1
    # Logical Invest country/regional universe: join ticker only when an exact Yahoo symbol or an unambiguous CORE ticker base exists.
    logical=pd.read_csv(io.StringIO(get(URLS["geo_logical"]))).fillna("")
    for _,x in logical.iterrows():
        raw=str(x.get("ticker","")).strip()
        hit=core_ticker.get(raw.upper())
        if hit:
            add(hit.get("ticker_yf"),hit.get("name"),hit.get("isin"),hit.get("product_type"),hit.get("asset_class"),
                hit.get("is_leveraged"),"GEOGRAFIA_LOGICAL",cat="geographic")
    rows=list(selected.values())
    rows.sort(key=lambda x:x["ticker"])
    # Preserve the ACWI benchmark as an independent required reference series.
    rows.insert(0,{"ticker":"ACWI","name":"MSCI ACWI benchmark","category":"benchmark","ter":.0032,
                   "isin":"","product_type":"BENCHMARK","asset_class":"equity","leveraged":False,"source":"DCR"})
    pd.DataFrame(rows).to_csv(OUT,index=False)
    counts=pd.DataFrame(rows[1:]).groupby(["product_type","category"]).size().to_dict()
    print(json.dumps({"core_total":len(core),"bigchatgpt_selected":len(mi)+len(de),
      "bigchatgpt_etfs":sum(x.get("product_type")=="ETF" for x in mi+de),
      "sniper_source":len(sniper),"geografia_country_candidates":len(country_rows),
      "geografia_country_joined_to_core":geo_added,"final_unique_tickers":len(rows)-1,
      "final_unique_isins":len({x["isin"] for x in rows[1:] if x["isin"]}),
      "category_product_counts":{str(k):v for k,v in counts.items()}},indent=2))

if __name__=="__main__": main()
