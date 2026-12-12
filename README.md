# DCR — Dynamic Contrarian Rotation

Modello quantitativo mensile per ETF UCITS, senza leva e senza short.

## Strategie confrontate
- **MOMENTUM**: forza relativa 12-1 mesi.
- **CONTRARIAN**: debolezza su 6-12 mesi, ma solo con miglioramento misurabile su 1-3 mesi.
- **DYNAMIC**: strategia del backtest storico separato; non è usata nel motore DCR di recupero/decadimento.
- **DYNAMIC PLUS**: selezione dinamica con pesi a volatilità inversa e difesa monetaria nel regime negativo.


## Metodo DCR (motore principale)
Il recupero e il decadimento sono calcolati esclusivamente sul percorso del prezzo adjusted di ciascun ETF. ACWI non è scaricato, non è un filtro di regime e non è un benchmark del motore DCR. Le statistiche sono per ETF singolo, con gruppi tematici/geografici e orizzonti da 1 a 36 mesi; gli episodi incompleti sono censurati.

Il vecchio backtest di confronto strategie, se eseguito separatamente, è un modulo distinto e non alimenta né condiziona le statistiche DCR.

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
