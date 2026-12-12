# DCR — Dynamic Contrarian Rotation

Modello quantitativo mensile per ETF UCITS, senza leva e senza short.

## Strategie confrontate
- **MOMENTUM**: forza relativa 12-1 mesi.
- **CONTRARIAN**: debolezza su 6-12 mesi, ma solo con miglioramento misurabile su 1-3 mesi.
- **DYNAMIC**: alterna momentum e contrarian secondo il regime di ACWI.
- **DYNAMIC PLUS**: selezione dinamica con pesi a volatilità inversa e difesa monetaria nel regime negativo.
- **ACWI**: benchmark azionario globale buy-and-hold.

## Metodo
Segnali a fine mese, ribilanciamento mensile ed esecuzione approssimata al successivo close mensile; prezzi adjusted come proxy di total return; TER e costi di transazione inclusi. Test con 5, 10 e 15 ETF, equal-weight e inverse-volatility. Report sugli ultimi cinque anni e sull'intera storia comune.

## Universo
Paniere iniziale modificabile in `universe.csv`: ETF UCITS europei globali, regionali, Paesi, settori/temi, emergenti, obbligazionari, oro/commodity e monetari.

**Limite importante:** il paniere iniziale è una lista corrente, non un archivio point-in-time di tutti gli ETF esistiti. È quindi presente survivorship/selection bias. I risultati sono preliminari finché non sarà integrato un archivio storico degli ETF cessati e delle loro quotazioni. Nessun dato mancante viene inventato.

## Simulazioni rapide
Il workflow offre tre modalità selezionabili da **Actions → DCR Backtest → Run workflow**:
- `quick`: ultimo 1 anno (test rapido).
- `standard`: ultimi 3 anni.
- `full`: ultimi 5 anni.
- `history`: dal 2005, se i dati sono disponibili.

Le modalità brevi riducono il download e il tempo di calcolo. Ogni esecuzione genera `dcr/results.json` e `dcr/report.md`.

Risultati storici simulati, non previsioni né garanzie e non costituiscono consulenza finanziaria.
