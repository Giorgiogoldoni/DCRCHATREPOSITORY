# DCR — recupero e decadimento assoluto degli ETF

Prezzi fino al 2026-11-30; universo sorgente 2751 strumenti più ACWI.
Prezzi disponibili 2666; simboli in batch falliti/vuoti 0. Copertura per simbolo in coverage.csv.
## Regola primaria: prezzo adjusted, non confronto con ACWI
Il riferimento è il prezzo adjusted all'ingresso (wealth=1). Il recupero parte dal minimo successivo.
La conferma del recupero del 50% della perdita è il livello a metà tra ingresso e minimo: esempio 100 -> 40 -> 70. Il recupero parte da 40, 70 è solo la conferma.
Dopo il minimo si misura il massimo raggiunto. Il decadimento scatta quando restituisce il 50% del guadagno tra minimo e massimo: minimo 40, massimo 120, soglia 80.
Sono misurati separatamente minimo-conferma, minimo-massimo, massimo-decadimento e ingresso-decadimento. Stati senza conferma o senza decadimento sono censurati, non forzati.
La regola è applicata ai singoli ETF selezionati e ai panieri statici delle coorti mensili. ACWI resta confronto secondario.
Prezzi Yahoo auto_adjust=True; TER stimato dedotto nel tempo; costo di ingresso panieri 10 bps; dati mensili a fine mese.
Le coorti si sovrappongono e non sono indipendenti. L'universo corrente comporta survivorship/selection bias; verificare coverage.csv.
## Universo per prodotto e categoria

| Prodotto | Categoria | Strumenti |
|---|---|---:|
| BENCHMARK | benchmark | 1 |
| ETC | commodity | 25 |
| ETC | equity_global_sector | 3 |
| ETC | leveraged_short | 36 |
| ETF | bond | 448 |
| ETF | commodity | 67 |
| ETF | equity_global_sector | 900 |
| ETF | factor | 90 |
| ETF | geographic | 719 |
| ETF | leveraged_long | 14 |
| ETF | leveraged_short | 181 |
| ETF | monetary | 15 |
| ETF | thematic | 97 |
| ETP | commodity | 11 |
| ETP | equity_global_sector | 34 |
| ETP | geographic | 1 |
| ETP | leveraged_long | 1 |
| ETP | leveraged_short | 108 |
| ETP | monetary | 1 |

## Tempi di decadimento panieri

| Strategia | Top N | Peso | Famiglia | Eventi | Min | Max | Media dal minimo | Mediana | Media picco-decadimento |
|---|---:|---|---|---:|---:|---:|---:|---:|---:|
| CONTRARIAN | 5 | equal | commodity | 1 | 11.0 | 11.0 | 11.0 | 11.0 | 4.0 |
| CONTRARIAN | 5 | equal | geographic | 1 | 25.0 | 25.0 | 25.0 | 25.0 | 2.0 |
| CONTRARIAN | 5 | equal | leveraged_short | 49 | 3.0 | 31.0 | 13.5 | 12.0 | 3.3 |
| CONTRARIAN | 5 | equal | mixed | 4 | 12.0 | 25.0 | 18.2 | 18.0 | 2.5 |
| CONTRARIAN | 5 | inverse_vol | commodity | 1 | 11.0 | 11.0 | 11.0 | 11.0 | 4.0 |
| CONTRARIAN | 5 | inverse_vol | geographic | 3 | 8.0 | 18.0 | 14.0 | 16.0 | 1.3 |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 37 | 3.0 | 30.0 | 13.6 | 13.0 | 4.1 |
| CONTRARIAN | 5 | inverse_vol | mixed | 10 | 5.0 | 31.0 | 14.2 | 9.5 | 3.1 |
| CONTRARIAN | 10 | equal | leveraged_short | 50 | 2.0 | 33.0 | 13.0 | 10.5 | 2.9 |
| CONTRARIAN | 10 | equal | mixed | 7 | 12.0 | 23.0 | 17.4 | 18.0 | 2.9 |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 33 | 3.0 | 26.0 | 11.0 | 9.0 | 3.4 |
| CONTRARIAN | 10 | inverse_vol | mixed | 17 | 5.0 | 33.0 | 17.9 | 16.0 | 5.1 |
| CONTRARIAN | 15 | equal | leveraged_short | 35 | 2.0 | 34.0 | 12.2 | 11.0 | 3.6 |
| CONTRARIAN | 15 | equal | mixed | 14 | 7.0 | 33.0 | 19.6 | 18.5 | 3.0 |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 21 | 3.0 | 26.0 | 12.8 | 13.0 | 3.2 |
| CONTRARIAN | 15 | inverse_vol | mixed | 26 | 2.0 | 34.0 | 20.2 | 19.0 | 5.2 |
| DYNAMIC | 5 | equal | equity_global_sector | 1 | 10.0 | 10.0 | 10.0 | 10.0 | 3.0 |
| DYNAMIC | 5 | equal | leveraged_short | 41 | 2.0 | 35.0 | 14.7 | 15.0 | 2.6 |
| DYNAMIC | 5 | equal | mixed | 5 | 6.0 | 16.0 | 10.6 | 10.0 | 1.6 |
| DYNAMIC | 5 | equal | thematic | 1 | 9.0 | 9.0 | 9.0 | 9.0 | 2.0 |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 1 | 14.0 | 14.0 | 14.0 | 14.0 | 6.0 |
| DYNAMIC | 5 | inverse_vol | geographic | 3 | 6.0 | 19.0 | 11.0 | 8.0 | 1.7 |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 30 | 3.0 | 33.0 | 15.3 | 15.5 | 3.3 |
| DYNAMIC | 5 | inverse_vol | mixed | 8 | 8.0 | 29.0 | 14.2 | 12.5 | 4.2 |
| DYNAMIC | 10 | equal | leveraged_short | 36 | 3.0 | 33.0 | 16.5 | 15.0 | 2.9 |
| DYNAMIC | 10 | equal | mixed | 18 | 2.0 | 26.0 | 14.1 | 14.0 | 4.1 |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 1 | 9.0 | 9.0 | 9.0 | 9.0 | 1.0 |
| DYNAMIC | 10 | inverse_vol | geographic | 2 | 20.0 | 27.0 | 23.5 | 23.5 | 2.5 |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 28 | 3.0 | 30.0 | 13.9 | 15.0 | 2.5 |
| DYNAMIC | 10 | inverse_vol | mixed | 14 | 8.0 | 33.0 | 20.1 | 17.0 | 5.4 |
| DYNAMIC | 15 | equal | leveraged_short | 36 | 3.0 | 30.0 | 12.9 | 12.0 | 2.6 |
| DYNAMIC | 15 | equal | mixed | 24 | 2.0 | 33.0 | 15.8 | 16.0 | 3.2 |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 1 | 14.0 | 14.0 | 14.0 | 14.0 | 1.0 |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 22 | 3.0 | 31.0 | 16.0 | 15.0 | 2.6 |
| DYNAMIC | 15 | inverse_vol | mixed | 26 | 3.0 | 34.0 | 19.1 | 17.5 | 5.2 |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 1 | 14.0 | 14.0 | 14.0 | 14.0 | 6.0 |
| DYNAMIC PLUS | 5 | equal | geographic | 3 | 6.0 | 19.0 | 11.0 | 8.0 | 1.7 |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 30 | 3.0 | 33.0 | 15.3 | 15.5 | 3.3 |
| DYNAMIC PLUS | 5 | equal | mixed | 8 | 8.0 | 29.0 | 14.2 | 12.5 | 4.2 |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 1 | 14.0 | 14.0 | 14.0 | 14.0 | 6.0 |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 3 | 6.0 | 19.0 | 11.0 | 8.0 | 1.7 |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 30 | 3.0 | 33.0 | 15.3 | 15.5 | 3.3 |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 8 | 8.0 | 29.0 | 14.2 | 12.5 | 4.2 |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 1 | 9.0 | 9.0 | 9.0 | 9.0 | 1.0 |
| DYNAMIC PLUS | 10 | equal | geographic | 2 | 20.0 | 27.0 | 23.5 | 23.5 | 2.5 |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 28 | 3.0 | 30.0 | 13.9 | 15.0 | 2.5 |
| DYNAMIC PLUS | 10 | equal | mixed | 14 | 8.0 | 33.0 | 20.1 | 17.0 | 5.4 |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 1 | 9.0 | 9.0 | 9.0 | 9.0 | 1.0 |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 2 | 20.0 | 27.0 | 23.5 | 23.5 | 2.5 |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 28 | 3.0 | 30.0 | 13.9 | 15.0 | 2.5 |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 14 | 8.0 | 33.0 | 20.1 | 17.0 | 5.4 |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 1 | 14.0 | 14.0 | 14.0 | 14.0 | 1.0 |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 22 | 3.0 | 31.0 | 16.0 | 15.0 | 2.6 |
| DYNAMIC PLUS | 15 | equal | mixed | 26 | 3.0 | 34.0 | 19.1 | 17.5 | 5.2 |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 1 | 14.0 | 14.0 | 14.0 | 14.0 | 1.0 |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 22 | 3.0 | 31.0 | 16.0 | 15.0 | 2.6 |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 26 | 3.0 | 34.0 | 19.1 | 17.5 | 5.2 |
| MOMENTUM | 5 | equal | equity_global_sector | 1 | 10.0 | 10.0 | 10.0 | 10.0 | 3.0 |
| MOMENTUM | 5 | equal | leveraged_short | 32 | 2.0 | 35.0 | 12.9 | 9.5 | 2.3 |
| MOMENTUM | 5 | equal | mixed | 5 | 6.0 | 16.0 | 10.6 | 10.0 | 1.6 |
| MOMENTUM | 5 | equal | thematic | 1 | 9.0 | 9.0 | 9.0 | 9.0 | 2.0 |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 1 | 14.0 | 14.0 | 14.0 | 14.0 | 6.0 |
| MOMENTUM | 5 | inverse_vol | geographic | 3 | 6.0 | 19.0 | 11.0 | 8.0 | 1.7 |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 21 | 3.0 | 33.0 | 14.5 | 15.0 | 2.6 |
| MOMENTUM | 5 | inverse_vol | mixed | 7 | 7.0 | 18.0 | 12.0 | 11.0 | 3.4 |
| MOMENTUM | 10 | equal | bond | 1 | 7.0 | 7.0 | 7.0 | 7.0 | 2.0 |
| MOMENTUM | 10 | equal | leveraged_short | 31 | 3.0 | 33.0 | 15.4 | 15.0 | 3.1 |
| MOMENTUM | 10 | equal | mixed | 18 | 2.0 | 26.0 | 13.3 | 12.5 | 3.9 |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 1 | 9.0 | 9.0 | 9.0 | 9.0 | 1.0 |
| MOMENTUM | 10 | inverse_vol | geographic | 2 | 20.0 | 27.0 | 23.5 | 23.5 | 2.5 |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 26 | 3.0 | 30.0 | 13.0 | 12.0 | 2.3 |
| MOMENTUM | 10 | inverse_vol | mixed | 11 | 8.0 | 33.0 | 19.1 | 18.0 | 4.5 |
| MOMENTUM | 15 | equal | leveraged_short | 34 | 3.0 | 30.0 | 13.5 | 13.5 | 2.7 |
| MOMENTUM | 15 | equal | mixed | 24 | 2.0 | 27.0 | 14.6 | 15.5 | 3.1 |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 1 | 14.0 | 14.0 | 14.0 | 14.0 | 1.0 |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 20 | 3.0 | 31.0 | 16.4 | 15.0 | 2.6 |
| MOMENTUM | 15 | inverse_vol | mixed | 22 | 3.0 | 32.0 | 17.9 | 17.0 | 4.8 |

## Stato panieri

| Strategia | Top N | Peso | Famiglia | Stato | Coorti |
|---|---:|---|---|---|---:|
| CONTRARIAN | 5 | equal | commodity | decayed_50pct | 1 |
| CONTRARIAN | 5 | equal | commodity | not_recovered_50pct | 1 |
| CONTRARIAN | 5 | equal | commodity | recovery_not_decayed | 1 |
| CONTRARIAN | 5 | equal | geographic | decayed_50pct | 1 |
| CONTRARIAN | 5 | equal | geographic | recovery_not_decayed | 8 |
| CONTRARIAN | 5 | equal | leveraged_short | decayed_50pct | 49 |
| CONTRARIAN | 5 | equal | leveraged_short | no_drawdown | 15 |
| CONTRARIAN | 5 | equal | leveraged_short | not_recovered_50pct | 72 |
| CONTRARIAN | 5 | equal | leveraged_short | recovery_not_decayed | 57 |
| CONTRARIAN | 5 | equal | mixed | decayed_50pct | 4 |
| CONTRARIAN | 5 | equal | mixed | no_drawdown | 2 |
| CONTRARIAN | 5 | equal | mixed | recovery_not_decayed | 2 |
| CONTRARIAN | 5 | inverse_vol | commodity | decayed_50pct | 1 |
| CONTRARIAN | 5 | inverse_vol | commodity | recovery_not_decayed | 1 |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | no_drawdown | 1 |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | not_recovered_50pct | 1 |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | recovery_not_decayed | 2 |
| CONTRARIAN | 5 | inverse_vol | geographic | decayed_50pct | 3 |
| CONTRARIAN | 5 | inverse_vol | geographic | no_drawdown | 1 |
| CONTRARIAN | 5 | inverse_vol | geographic | not_recovered_50pct | 1 |
| CONTRARIAN | 5 | inverse_vol | geographic | recovery_not_decayed | 15 |
| CONTRARIAN | 5 | inverse_vol | leveraged_long | not_recovered_50pct | 1 |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | decayed_50pct | 37 |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | no_drawdown | 17 |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | not_recovered_50pct | 54 |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | recovery_not_decayed | 44 |
| CONTRARIAN | 5 | inverse_vol | mixed | decayed_50pct | 10 |
| CONTRARIAN | 5 | inverse_vol | mixed | no_drawdown | 4 |
| CONTRARIAN | 5 | inverse_vol | mixed | not_recovered_50pct | 7 |
| CONTRARIAN | 5 | inverse_vol | mixed | recovery_not_decayed | 13 |
| CONTRARIAN | 10 | equal | commodity | recovery_not_decayed | 1 |
| CONTRARIAN | 10 | equal | geographic | recovery_not_decayed | 3 |
| CONTRARIAN | 10 | equal | leveraged_short | decayed_50pct | 50 |
| CONTRARIAN | 10 | equal | leveraged_short | no_drawdown | 20 |
| CONTRARIAN | 10 | equal | leveraged_short | not_recovered_50pct | 51 |
| CONTRARIAN | 10 | equal | leveraged_short | recovery_not_decayed | 53 |
| CONTRARIAN | 10 | equal | mixed | decayed_50pct | 7 |
| CONTRARIAN | 10 | equal | mixed | no_drawdown | 5 |
| CONTRARIAN | 10 | equal | mixed | not_recovered_50pct | 8 |
| CONTRARIAN | 10 | equal | mixed | recovery_not_decayed | 15 |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | not_recovered_50pct | 1 |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | recovery_not_decayed | 1 |
| CONTRARIAN | 10 | inverse_vol | geographic | recovery_not_decayed | 10 |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | decayed_50pct | 33 |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | no_drawdown | 18 |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | not_recovered_50pct | 44 |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | recovery_not_decayed | 38 |
| CONTRARIAN | 10 | inverse_vol | mixed | decayed_50pct | 17 |
| CONTRARIAN | 10 | inverse_vol | mixed | no_drawdown | 8 |
| CONTRARIAN | 10 | inverse_vol | mixed | not_recovered_50pct | 14 |
| CONTRARIAN | 10 | inverse_vol | mixed | recovery_not_decayed | 29 |
| CONTRARIAN | 15 | equal | commodity | recovery_not_decayed | 1 |
| CONTRARIAN | 15 | equal | geographic | recovery_not_decayed | 2 |
| CONTRARIAN | 15 | equal | leveraged_short | decayed_50pct | 35 |
| CONTRARIAN | 15 | equal | leveraged_short | no_drawdown | 15 |
| CONTRARIAN | 15 | equal | leveraged_short | not_recovered_50pct | 48 |
| CONTRARIAN | 15 | equal | leveraged_short | recovery_not_decayed | 52 |
| CONTRARIAN | 15 | equal | mixed | decayed_50pct | 14 |
| CONTRARIAN | 15 | equal | mixed | no_drawdown | 9 |
| CONTRARIAN | 15 | equal | mixed | not_recovered_50pct | 11 |
| CONTRARIAN | 15 | equal | mixed | recovery_not_decayed | 26 |
| CONTRARIAN | 15 | inverse_vol | bond | recovery_not_decayed | 1 |
| CONTRARIAN | 15 | inverse_vol | commodity | recovery_not_decayed | 1 |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | not_recovered_50pct | 1 |
| CONTRARIAN | 15 | inverse_vol | geographic | recovery_not_decayed | 7 |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | decayed_50pct | 21 |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | no_drawdown | 14 |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | not_recovered_50pct | 35 |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | recovery_not_decayed | 42 |
| CONTRARIAN | 15 | inverse_vol | mixed | decayed_50pct | 26 |
| CONTRARIAN | 15 | inverse_vol | mixed | no_drawdown | 14 |
| CONTRARIAN | 15 | inverse_vol | mixed | not_recovered_50pct | 14 |
| CONTRARIAN | 15 | inverse_vol | mixed | recovery_not_decayed | 37 |
| DYNAMIC | 5 | equal | commodity | not_recovered_50pct | 13 |
| DYNAMIC | 5 | equal | equity_global_sector | decayed_50pct | 1 |
| DYNAMIC | 5 | equal | geographic | recovery_not_decayed | 2 |
| DYNAMIC | 5 | equal | leveraged_short | decayed_50pct | 41 |
| DYNAMIC | 5 | equal | leveraged_short | no_drawdown | 17 |
| DYNAMIC | 5 | equal | leveraged_short | not_recovered_50pct | 59 |
| DYNAMIC | 5 | equal | leveraged_short | recovery_not_decayed | 57 |
| DYNAMIC | 5 | equal | mixed | decayed_50pct | 5 |
| DYNAMIC | 5 | equal | mixed | no_drawdown | 3 |
| DYNAMIC | 5 | equal | mixed | not_recovered_50pct | 7 |
| DYNAMIC | 5 | equal | mixed | recovery_not_decayed | 5 |
| DYNAMIC | 5 | equal | thematic | decayed_50pct | 1 |
| DYNAMIC | 5 | equal | thematic | recovery_not_decayed | 2 |
| DYNAMIC | 5 | inverse_vol | commodity | not_recovered_50pct | 11 |
| DYNAMIC | 5 | inverse_vol | commodity | recovery_not_decayed | 3 |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | decayed_50pct | 1 |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | not_recovered_50pct | 2 |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | recovery_not_decayed | 1 |
| DYNAMIC | 5 | inverse_vol | geographic | decayed_50pct | 3 |
| DYNAMIC | 5 | inverse_vol | geographic | no_drawdown | 1 |
| DYNAMIC | 5 | inverse_vol | geographic | recovery_not_decayed | 6 |
| DYNAMIC | 5 | inverse_vol | leveraged_short | decayed_50pct | 30 |
| DYNAMIC | 5 | inverse_vol | leveraged_short | no_drawdown | 17 |
| DYNAMIC | 5 | inverse_vol | leveraged_short | not_recovered_50pct | 45 |
| DYNAMIC | 5 | inverse_vol | leveraged_short | recovery_not_decayed | 48 |
| DYNAMIC | 5 | inverse_vol | mixed | decayed_50pct | 8 |
| DYNAMIC | 5 | inverse_vol | mixed | no_drawdown | 4 |
| DYNAMIC | 5 | inverse_vol | mixed | not_recovered_50pct | 11 |
| DYNAMIC | 5 | inverse_vol | mixed | recovery_not_decayed | 19 |
| DYNAMIC | 5 | inverse_vol | thematic | not_recovered_50pct | 3 |
| DYNAMIC | 10 | equal | geographic | recovery_not_decayed | 1 |
| DYNAMIC | 10 | equal | leveraged_short | decayed_50pct | 36 |
| DYNAMIC | 10 | equal | leveraged_short | no_drawdown | 16 |
| DYNAMIC | 10 | equal | leveraged_short | not_recovered_50pct | 29 |
| DYNAMIC | 10 | equal | leveraged_short | recovery_not_decayed | 56 |
| DYNAMIC | 10 | equal | mixed | decayed_50pct | 18 |
| DYNAMIC | 10 | equal | mixed | no_drawdown | 6 |
| DYNAMIC | 10 | equal | mixed | not_recovered_50pct | 23 |
| DYNAMIC | 10 | equal | mixed | recovery_not_decayed | 27 |
| DYNAMIC | 10 | equal | thematic | recovery_not_decayed | 1 |
| DYNAMIC | 10 | inverse_vol | bond | recovery_not_decayed | 1 |
| DYNAMIC | 10 | inverse_vol | commodity | not_recovered_50pct | 2 |
| DYNAMIC | 10 | inverse_vol | commodity | recovery_not_decayed | 3 |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | decayed_50pct | 1 |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | not_recovered_50pct | 1 |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | recovery_not_decayed | 2 |
| DYNAMIC | 10 | inverse_vol | geographic | decayed_50pct | 2 |
| DYNAMIC | 10 | inverse_vol | geographic | not_recovered_50pct | 1 |
| DYNAMIC | 10 | inverse_vol | geographic | recovery_not_decayed | 5 |
| DYNAMIC | 10 | inverse_vol | leveraged_short | decayed_50pct | 28 |
| DYNAMIC | 10 | inverse_vol | leveraged_short | no_drawdown | 11 |
| DYNAMIC | 10 | inverse_vol | leveraged_short | not_recovered_50pct | 24 |
| DYNAMIC | 10 | inverse_vol | leveraged_short | recovery_not_decayed | 46 |
| DYNAMIC | 10 | inverse_vol | mixed | decayed_50pct | 14 |
| DYNAMIC | 10 | inverse_vol | mixed | no_drawdown | 14 |
| DYNAMIC | 10 | inverse_vol | mixed | not_recovered_50pct | 17 |
| DYNAMIC | 10 | inverse_vol | mixed | recovery_not_decayed | 39 |
| DYNAMIC | 10 | inverse_vol | thematic | recovery_not_decayed | 2 |
| DYNAMIC | 15 | equal | commodity | recovery_not_decayed | 1 |
| DYNAMIC | 15 | equal | equity_global_sector | recovery_not_decayed | 1 |
| DYNAMIC | 15 | equal | geographic | recovery_not_decayed | 1 |
| DYNAMIC | 15 | equal | leveraged_short | decayed_50pct | 36 |
| DYNAMIC | 15 | equal | leveraged_short | no_drawdown | 12 |
| DYNAMIC | 15 | equal | leveraged_short | not_recovered_50pct | 18 |
| DYNAMIC | 15 | equal | leveraged_short | recovery_not_decayed | 45 |
| DYNAMIC | 15 | equal | mixed | decayed_50pct | 24 |
| DYNAMIC | 15 | equal | mixed | no_drawdown | 11 |
| DYNAMIC | 15 | equal | mixed | not_recovered_50pct | 11 |
| DYNAMIC | 15 | equal | mixed | recovery_not_decayed | 53 |
| DYNAMIC | 15 | inverse_vol | bond | recovery_not_decayed | 1 |
| DYNAMIC | 15 | inverse_vol | commodity | recovery_not_decayed | 2 |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | decayed_50pct | 1 |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | not_recovered_50pct | 1 |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | recovery_not_decayed | 4 |
| DYNAMIC | 15 | inverse_vol | geographic | recovery_not_decayed | 3 |
| DYNAMIC | 15 | inverse_vol | leveraged_short | decayed_50pct | 22 |
| DYNAMIC | 15 | inverse_vol | leveraged_short | no_drawdown | 5 |
| DYNAMIC | 15 | inverse_vol | leveraged_short | not_recovered_50pct | 19 |
| DYNAMIC | 15 | inverse_vol | leveraged_short | recovery_not_decayed | 38 |
| DYNAMIC | 15 | inverse_vol | mixed | decayed_50pct | 26 |
| DYNAMIC | 15 | inverse_vol | mixed | no_drawdown | 16 |
| DYNAMIC | 15 | inverse_vol | mixed | not_recovered_50pct | 13 |
| DYNAMIC | 15 | inverse_vol | mixed | recovery_not_decayed | 61 |
| DYNAMIC | 15 | inverse_vol | thematic | recovery_not_decayed | 1 |
| DYNAMIC PLUS | 5 | equal | commodity | not_recovered_50pct | 11 |
| DYNAMIC PLUS | 5 | equal | commodity | recovery_not_decayed | 3 |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | decayed_50pct | 1 |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | not_recovered_50pct | 2 |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | recovery_not_decayed | 1 |
| DYNAMIC PLUS | 5 | equal | geographic | decayed_50pct | 3 |
| DYNAMIC PLUS | 5 | equal | geographic | no_drawdown | 1 |
| DYNAMIC PLUS | 5 | equal | geographic | recovery_not_decayed | 6 |
| DYNAMIC PLUS | 5 | equal | leveraged_short | decayed_50pct | 30 |
| DYNAMIC PLUS | 5 | equal | leveraged_short | no_drawdown | 17 |
| DYNAMIC PLUS | 5 | equal | leveraged_short | not_recovered_50pct | 45 |
| DYNAMIC PLUS | 5 | equal | leveraged_short | recovery_not_decayed | 48 |
| DYNAMIC PLUS | 5 | equal | mixed | decayed_50pct | 8 |
| DYNAMIC PLUS | 5 | equal | mixed | no_drawdown | 4 |
| DYNAMIC PLUS | 5 | equal | mixed | not_recovered_50pct | 11 |
| DYNAMIC PLUS | 5 | equal | mixed | recovery_not_decayed | 19 |
| DYNAMIC PLUS | 5 | equal | thematic | not_recovered_50pct | 3 |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | not_recovered_50pct | 11 |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | recovery_not_decayed | 3 |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | decayed_50pct | 1 |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | not_recovered_50pct | 2 |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | recovery_not_decayed | 1 |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | decayed_50pct | 3 |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | no_drawdown | 1 |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | recovery_not_decayed | 6 |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | decayed_50pct | 30 |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | no_drawdown | 17 |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | not_recovered_50pct | 45 |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | recovery_not_decayed | 48 |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | decayed_50pct | 8 |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | no_drawdown | 4 |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | not_recovered_50pct | 11 |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | recovery_not_decayed | 19 |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | not_recovered_50pct | 3 |
| DYNAMIC PLUS | 10 | equal | bond | recovery_not_decayed | 1 |
| DYNAMIC PLUS | 10 | equal | commodity | not_recovered_50pct | 2 |
| DYNAMIC PLUS | 10 | equal | commodity | recovery_not_decayed | 3 |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | decayed_50pct | 1 |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | not_recovered_50pct | 1 |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | recovery_not_decayed | 2 |
| DYNAMIC PLUS | 10 | equal | geographic | decayed_50pct | 2 |
| DYNAMIC PLUS | 10 | equal | geographic | not_recovered_50pct | 1 |
| DYNAMIC PLUS | 10 | equal | geographic | recovery_not_decayed | 5 |
| DYNAMIC PLUS | 10 | equal | leveraged_short | decayed_50pct | 28 |
| DYNAMIC PLUS | 10 | equal | leveraged_short | no_drawdown | 11 |
| DYNAMIC PLUS | 10 | equal | leveraged_short | not_recovered_50pct | 24 |
| DYNAMIC PLUS | 10 | equal | leveraged_short | recovery_not_decayed | 46 |
| DYNAMIC PLUS | 10 | equal | mixed | decayed_50pct | 14 |
| DYNAMIC PLUS | 10 | equal | mixed | no_drawdown | 14 |
| DYNAMIC PLUS | 10 | equal | mixed | not_recovered_50pct | 17 |
| DYNAMIC PLUS | 10 | equal | mixed | recovery_not_decayed | 39 |
| DYNAMIC PLUS | 10 | equal | thematic | recovery_not_decayed | 2 |
| DYNAMIC PLUS | 10 | inverse_vol | bond | recovery_not_decayed | 1 |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | not_recovered_50pct | 2 |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | recovery_not_decayed | 3 |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | decayed_50pct | 1 |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | not_recovered_50pct | 1 |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | recovery_not_decayed | 2 |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | decayed_50pct | 2 |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | not_recovered_50pct | 1 |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | recovery_not_decayed | 5 |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | decayed_50pct | 28 |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | no_drawdown | 11 |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | not_recovered_50pct | 24 |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | recovery_not_decayed | 46 |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | decayed_50pct | 14 |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | no_drawdown | 14 |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | not_recovered_50pct | 17 |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | recovery_not_decayed | 39 |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | recovery_not_decayed | 2 |
| DYNAMIC PLUS | 15 | equal | bond | recovery_not_decayed | 1 |
| DYNAMIC PLUS | 15 | equal | commodity | recovery_not_decayed | 2 |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | decayed_50pct | 1 |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | not_recovered_50pct | 1 |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | recovery_not_decayed | 4 |
| DYNAMIC PLUS | 15 | equal | geographic | recovery_not_decayed | 3 |
| DYNAMIC PLUS | 15 | equal | leveraged_short | decayed_50pct | 22 |
| DYNAMIC PLUS | 15 | equal | leveraged_short | no_drawdown | 5 |
| DYNAMIC PLUS | 15 | equal | leveraged_short | not_recovered_50pct | 19 |
| DYNAMIC PLUS | 15 | equal | leveraged_short | recovery_not_decayed | 38 |
| DYNAMIC PLUS | 15 | equal | mixed | decayed_50pct | 26 |
| DYNAMIC PLUS | 15 | equal | mixed | no_drawdown | 16 |
| DYNAMIC PLUS | 15 | equal | mixed | not_recovered_50pct | 13 |
| DYNAMIC PLUS | 15 | equal | mixed | recovery_not_decayed | 61 |
| DYNAMIC PLUS | 15 | equal | thematic | recovery_not_decayed | 1 |
| DYNAMIC PLUS | 15 | inverse_vol | bond | recovery_not_decayed | 1 |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | recovery_not_decayed | 2 |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | decayed_50pct | 1 |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | not_recovered_50pct | 1 |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | recovery_not_decayed | 4 |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | recovery_not_decayed | 3 |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | decayed_50pct | 22 |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | no_drawdown | 5 |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | not_recovered_50pct | 19 |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | recovery_not_decayed | 38 |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | decayed_50pct | 26 |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | no_drawdown | 16 |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | not_recovered_50pct | 13 |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | recovery_not_decayed | 61 |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | recovery_not_decayed | 1 |
| MOMENTUM | 5 | equal | bond | recovery_not_decayed | 1 |
| MOMENTUM | 5 | equal | commodity | not_recovered_50pct | 13 |
| MOMENTUM | 5 | equal | equity_global_sector | decayed_50pct | 1 |
| MOMENTUM | 5 | equal | leveraged_short | decayed_50pct | 32 |
| MOMENTUM | 5 | equal | leveraged_short | no_drawdown | 13 |
| MOMENTUM | 5 | equal | leveraged_short | not_recovered_50pct | 75 |
| MOMENTUM | 5 | equal | leveraged_short | recovery_not_decayed | 54 |
| MOMENTUM | 5 | equal | mixed | decayed_50pct | 5 |
| MOMENTUM | 5 | equal | mixed | no_drawdown | 1 |
| MOMENTUM | 5 | equal | mixed | not_recovered_50pct | 8 |
| MOMENTUM | 5 | equal | mixed | recovery_not_decayed | 7 |
| MOMENTUM | 5 | equal | thematic | decayed_50pct | 1 |
| MOMENTUM | 5 | equal | thematic | recovery_not_decayed | 2 |
| MOMENTUM | 5 | inverse_vol | commodity | not_recovered_50pct | 11 |
| MOMENTUM | 5 | inverse_vol | commodity | recovery_not_decayed | 3 |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | decayed_50pct | 1 |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | not_recovered_50pct | 3 |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | recovery_not_decayed | 2 |
| MOMENTUM | 5 | inverse_vol | geographic | decayed_50pct | 3 |
| MOMENTUM | 5 | inverse_vol | geographic | recovery_not_decayed | 2 |
| MOMENTUM | 5 | inverse_vol | leveraged_short | decayed_50pct | 21 |
| MOMENTUM | 5 | inverse_vol | leveraged_short | no_drawdown | 14 |
| MOMENTUM | 5 | inverse_vol | leveraged_short | not_recovered_50pct | 59 |
| MOMENTUM | 5 | inverse_vol | leveraged_short | recovery_not_decayed | 48 |
| MOMENTUM | 5 | inverse_vol | mixed | decayed_50pct | 7 |
| MOMENTUM | 5 | inverse_vol | mixed | no_drawdown | 2 |
| MOMENTUM | 5 | inverse_vol | mixed | not_recovered_50pct | 14 |
| MOMENTUM | 5 | inverse_vol | mixed | recovery_not_decayed | 20 |
| MOMENTUM | 5 | inverse_vol | thematic | not_recovered_50pct | 3 |
| MOMENTUM | 10 | equal | bond | decayed_50pct | 1 |
| MOMENTUM | 10 | equal | commodity | not_recovered_50pct | 1 |
| MOMENTUM | 10 | equal | leveraged_short | decayed_50pct | 31 |
| MOMENTUM | 10 | equal | leveraged_short | no_drawdown | 14 |
| MOMENTUM | 10 | equal | leveraged_short | not_recovered_50pct | 43 |
| MOMENTUM | 10 | equal | leveraged_short | recovery_not_decayed | 46 |
| MOMENTUM | 10 | equal | mixed | decayed_50pct | 18 |
| MOMENTUM | 10 | equal | mixed | no_drawdown | 2 |
| MOMENTUM | 10 | equal | mixed | not_recovered_50pct | 26 |
| MOMENTUM | 10 | equal | mixed | recovery_not_decayed | 30 |
| MOMENTUM | 10 | equal | thematic | recovery_not_decayed | 1 |
| MOMENTUM | 10 | inverse_vol | bond | recovery_not_decayed | 2 |
| MOMENTUM | 10 | inverse_vol | commodity | not_recovered_50pct | 3 |
| MOMENTUM | 10 | inverse_vol | commodity | recovery_not_decayed | 4 |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | decayed_50pct | 1 |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | not_recovered_50pct | 1 |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | recovery_not_decayed | 2 |
| MOMENTUM | 10 | inverse_vol | geographic | decayed_50pct | 2 |
| MOMENTUM | 10 | inverse_vol | geographic | not_recovered_50pct | 1 |
| MOMENTUM | 10 | inverse_vol | geographic | recovery_not_decayed | 1 |
| MOMENTUM | 10 | inverse_vol | leveraged_short | decayed_50pct | 26 |
| MOMENTUM | 10 | inverse_vol | leveraged_short | no_drawdown | 9 |
| MOMENTUM | 10 | inverse_vol | leveraged_short | not_recovered_50pct | 40 |
| MOMENTUM | 10 | inverse_vol | leveraged_short | recovery_not_decayed | 43 |
| MOMENTUM | 10 | inverse_vol | mixed | decayed_50pct | 11 |
| MOMENTUM | 10 | inverse_vol | mixed | no_drawdown | 9 |
| MOMENTUM | 10 | inverse_vol | mixed | not_recovered_50pct | 18 |
| MOMENTUM | 10 | inverse_vol | mixed | recovery_not_decayed | 38 |
| MOMENTUM | 10 | inverse_vol | thematic | recovery_not_decayed | 2 |
| MOMENTUM | 15 | equal | bond | recovery_not_decayed | 1 |
| MOMENTUM | 15 | equal | commodity | not_recovered_50pct | 1 |
| MOMENTUM | 15 | equal | commodity | recovery_not_decayed | 1 |
| MOMENTUM | 15 | equal | equity_global_sector | recovery_not_decayed | 1 |
| MOMENTUM | 15 | equal | leveraged_short | decayed_50pct | 34 |
| MOMENTUM | 15 | equal | leveraged_short | no_drawdown | 12 |
| MOMENTUM | 15 | equal | leveraged_short | not_recovered_50pct | 26 |
| MOMENTUM | 15 | equal | leveraged_short | recovery_not_decayed | 38 |
| MOMENTUM | 15 | equal | mixed | decayed_50pct | 24 |
| MOMENTUM | 15 | equal | mixed | no_drawdown | 5 |
| MOMENTUM | 15 | equal | mixed | not_recovered_50pct | 13 |
| MOMENTUM | 15 | equal | mixed | recovery_not_decayed | 57 |
| MOMENTUM | 15 | inverse_vol | bond | recovery_not_decayed | 1 |
| MOMENTUM | 15 | inverse_vol | commodity | not_recovered_50pct | 2 |
| MOMENTUM | 15 | inverse_vol | commodity | recovery_not_decayed | 2 |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | decayed_50pct | 1 |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | not_recovered_50pct | 1 |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | recovery_not_decayed | 4 |
| MOMENTUM | 15 | inverse_vol | geographic | recovery_not_decayed | 1 |
| MOMENTUM | 15 | inverse_vol | leveraged_short | decayed_50pct | 20 |
| MOMENTUM | 15 | inverse_vol | leveraged_short | no_drawdown | 8 |
| MOMENTUM | 15 | inverse_vol | leveraged_short | not_recovered_50pct | 27 |
| MOMENTUM | 15 | inverse_vol | leveraged_short | recovery_not_decayed | 33 |
| MOMENTUM | 15 | inverse_vol | mixed | decayed_50pct | 22 |
| MOMENTUM | 15 | inverse_vol | mixed | no_drawdown | 10 |
| MOMENTUM | 15 | inverse_vol | mixed | not_recovered_50pct | 14 |
| MOMENTUM | 15 | inverse_vol | mixed | recovery_not_decayed | 66 |
| MOMENTUM | 15 | inverse_vol | thematic | recovery_not_decayed | 1 |

## Rendimento assoluto per orizzonte

| Strategia | Top N | Peso | Famiglia | Mesi | Coorti | Rendimento medio | Positivi | Extra vs ACWI |
|---|---:|---|---|---:|---:|---:|---:|---:|
| CONTRARIAN | 5 | equal | commodity | 1 | 3 | 1.6% | 33.3% | -1.5% |
| CONTRARIAN | 5 | equal | commodity | 2 | 3 | -6.2% | 0.0% | -10.1% |
| CONTRARIAN | 5 | equal | commodity | 3 | 3 | -7.3% | 33.3% | -13.3% |
| CONTRARIAN | 5 | equal | commodity | 4 | 3 | -12.0% | 0.0% | -18.1% |
| CONTRARIAN | 5 | equal | commodity | 5 | 3 | -11.5% | 0.0% | -17.8% |
| CONTRARIAN | 5 | equal | commodity | 6 | 3 | -10.9% | 0.0% | -19.0% |
| CONTRARIAN | 5 | equal | commodity | 7 | 3 | -8.1% | 0.0% | -18.9% |
| CONTRARIAN | 5 | equal | commodity | 8 | 3 | -8.4% | 0.0% | -20.7% |
| CONTRARIAN | 5 | equal | commodity | 9 | 3 | -10.4% | 0.0% | -24.9% |
| CONTRARIAN | 5 | equal | commodity | 10 | 3 | -11.7% | 33.3% | -26.5% |
| CONTRARIAN | 5 | equal | commodity | 11 | 3 | -12.3% | 33.3% | -25.1% |
| CONTRARIAN | 5 | equal | commodity | 12 | 3 | -9.0% | 33.3% | -25.2% |
| CONTRARIAN | 5 | equal | commodity | 13 | 3 | -10.2% | 33.3% | -24.5% |
| CONTRARIAN | 5 | equal | commodity | 14 | 3 | -7.8% | 33.3% | -22.6% |
| CONTRARIAN | 5 | equal | commodity | 15 | 3 | -9.1% | 33.3% | -27.2% |
| CONTRARIAN | 5 | equal | commodity | 16 | 3 | -9.6% | 33.3% | -26.9% |
| CONTRARIAN | 5 | equal | commodity | 17 | 3 | -10.4% | 0.0% | -27.7% |
| CONTRARIAN | 5 | equal | commodity | 18 | 3 | -10.0% | 33.3% | -30.5% |
| CONTRARIAN | 5 | equal | commodity | 19 | 3 | -13.8% | 0.0% | -31.2% |
| CONTRARIAN | 5 | equal | commodity | 20 | 3 | -17.2% | 0.0% | -36.6% |
| CONTRARIAN | 5 | equal | commodity | 21 | 3 | -17.3% | 0.0% | -34.8% |
| CONTRARIAN | 5 | equal | commodity | 22 | 3 | -22.8% | 0.0% | -37.1% |
| CONTRARIAN | 5 | equal | commodity | 23 | 3 | -24.5% | 0.0% | -41.1% |
| CONTRARIAN | 5 | equal | commodity | 24 | 3 | -29.2% | 0.0% | -45.0% |
| CONTRARIAN | 5 | equal | commodity | 25 | 3 | -30.3% | 0.0% | -43.4% |
| CONTRARIAN | 5 | equal | commodity | 26 | 3 | -28.6% | 0.0% | -44.0% |
| CONTRARIAN | 5 | equal | commodity | 27 | 3 | -31.5% | 0.0% | -46.2% |
| CONTRARIAN | 5 | equal | commodity | 28 | 3 | -31.9% | 0.0% | -47.1% |
| CONTRARIAN | 5 | equal | commodity | 29 | 3 | -27.9% | 0.0% | -41.8% |
| CONTRARIAN | 5 | equal | commodity | 30 | 3 | -28.4% | 0.0% | -39.2% |
| CONTRARIAN | 5 | equal | commodity | 31 | 3 | -24.0% | 0.0% | -36.1% |
| CONTRARIAN | 5 | equal | commodity | 32 | 3 | -19.5% | 0.0% | -36.3% |
| CONTRARIAN | 5 | equal | commodity | 33 | 3 | -26.5% | 0.0% | -43.4% |
| CONTRARIAN | 5 | equal | commodity | 34 | 3 | -21.0% | 0.0% | -37.3% |
| CONTRARIAN | 5 | equal | commodity | 35 | 3 | -20.4% | 0.0% | -35.4% |
| CONTRARIAN | 5 | equal | commodity | 36 | 3 | -26.4% | 0.0% | -41.4% |
| CONTRARIAN | 5 | equal | geographic | 1 | 9 | -2.1% | 33.3% | -2.9% |
| CONTRARIAN | 5 | equal | geographic | 2 | 9 | -2.7% | 33.3% | -1.8% |
| CONTRARIAN | 5 | equal | geographic | 3 | 9 | 2.5% | 44.4% | 1.6% |
| CONTRARIAN | 5 | equal | geographic | 4 | 9 | 4.7% | 55.6% | 2.9% |
| CONTRARIAN | 5 | equal | geographic | 5 | 9 | 0.8% | 55.6% | -3.5% |
| CONTRARIAN | 5 | equal | geographic | 6 | 9 | 0.3% | 55.6% | -3.9% |
| CONTRARIAN | 5 | equal | geographic | 7 | 9 | 2.2% | 44.4% | -1.3% |
| CONTRARIAN | 5 | equal | geographic | 8 | 9 | 0.3% | 22.2% | -3.9% |
| CONTRARIAN | 5 | equal | geographic | 9 | 9 | -0.6% | 44.4% | -5.5% |
| CONTRARIAN | 5 | equal | geographic | 10 | 9 | -4.4% | 11.1% | -7.8% |
| CONTRARIAN | 5 | equal | geographic | 11 | 9 | -6.6% | 22.2% | -9.8% |
| CONTRARIAN | 5 | equal | geographic | 12 | 9 | -8.1% | 33.3% | -13.7% |
| CONTRARIAN | 5 | equal | geographic | 13 | 9 | -5.1% | 33.3% | -14.2% |
| CONTRARIAN | 5 | equal | geographic | 14 | 9 | -3.8% | 33.3% | -14.5% |
| CONTRARIAN | 5 | equal | geographic | 15 | 9 | -4.2% | 55.6% | -17.4% |
| CONTRARIAN | 5 | equal | geographic | 16 | 9 | -3.6% | 33.3% | -19.2% |
| CONTRARIAN | 5 | equal | geographic | 17 | 9 | -4.7% | 55.6% | -20.5% |
| CONTRARIAN | 5 | equal | geographic | 18 | 9 | -3.5% | 55.6% | -21.3% |
| CONTRARIAN | 5 | equal | geographic | 19 | 9 | 1.2% | 55.6% | -18.6% |
| CONTRARIAN | 5 | equal | geographic | 20 | 9 | -0.2% | 44.4% | -25.1% |
| CONTRARIAN | 5 | equal | geographic | 21 | 9 | 1.6% | 44.4% | -27.1% |
| CONTRARIAN | 5 | equal | geographic | 22 | 9 | 3.4% | 44.4% | -27.3% |
| CONTRARIAN | 5 | equal | geographic | 23 | 9 | 4.9% | 44.4% | -28.7% |
| CONTRARIAN | 5 | equal | geographic | 24 | 9 | 7.7% | 44.4% | -28.6% |
| CONTRARIAN | 5 | equal | geographic | 25 | 9 | 12.1% | 44.4% | -27.2% |
| CONTRARIAN | 5 | equal | geographic | 26 | 9 | 14.0% | 44.4% | -26.2% |
| CONTRARIAN | 5 | equal | geographic | 27 | 9 | 18.4% | 44.4% | -24.5% |
| CONTRARIAN | 5 | equal | geographic | 28 | 9 | 20.7% | 55.6% | -22.9% |
| CONTRARIAN | 5 | equal | geographic | 29 | 9 | 18.6% | 55.6% | -26.6% |
| CONTRARIAN | 5 | equal | geographic | 30 | 9 | 20.2% | 55.6% | -23.9% |
| CONTRARIAN | 5 | equal | geographic | 31 | 9 | 22.0% | 66.7% | -24.7% |
| CONTRARIAN | 5 | equal | geographic | 32 | 9 | 20.9% | 66.7% | -25.1% |
| CONTRARIAN | 5 | equal | geographic | 33 | 9 | 22.8% | 66.7% | -21.4% |
| CONTRARIAN | 5 | equal | geographic | 34 | 9 | 22.1% | 66.7% | -19.4% |
| CONTRARIAN | 5 | equal | geographic | 35 | 9 | 20.2% | 66.7% | -20.1% |
| CONTRARIAN | 5 | equal | geographic | 36 | 9 | 21.3% | 88.9% | -19.5% |
| CONTRARIAN | 5 | equal | leveraged_short | 1 | 193 | 1107.5% | 47.2% | 1106.5% |
| CONTRARIAN | 5 | equal | leveraged_short | 2 | 192 | 2168.0% | 49.5% | 2165.9% |
| CONTRARIAN | 5 | equal | leveraged_short | 3 | 191 | 1922.4% | 45.5% | 1919.2% |
| CONTRARIAN | 5 | equal | leveraged_short | 4 | 190 | 1866.7% | 47.9% | 1862.5% |
| CONTRARIAN | 5 | equal | leveraged_short | 5 | 189 | 2024.3% | 46.6% | 2019.1% |
| CONTRARIAN | 5 | equal | leveraged_short | 6 | 188 | 1900.9% | 49.5% | 1894.6% |
| CONTRARIAN | 5 | equal | leveraged_short | 7 | 187 | 2272.5% | 43.3% | 2265.2% |
| CONTRARIAN | 5 | equal | leveraged_short | 8 | 186 | 3057.2% | 46.8% | 3049.1% |
| CONTRARIAN | 5 | equal | leveraged_short | 9 | 185 | 2834.6% | 49.7% | 2825.5% |
| CONTRARIAN | 5 | equal | leveraged_short | 10 | 184 | 4353.2% | 50.0% | 4343.0% |
| CONTRARIAN | 5 | equal | leveraged_short | 11 | 183 | 6250.6% | 49.7% | 6239.4% |
| CONTRARIAN | 5 | equal | leveraged_short | 12 | 182 | 3436.4% | 48.4% | 3424.4% |
| CONTRARIAN | 5 | equal | leveraged_short | 13 | 181 | 3804.2% | 46.4% | 3791.3% |
| CONTRARIAN | 5 | equal | leveraged_short | 14 | 180 | 3040.0% | 46.1% | 3026.0% |
| CONTRARIAN | 5 | equal | leveraged_short | 15 | 179 | 3060.2% | 46.4% | 3045.3% |
| CONTRARIAN | 5 | equal | leveraged_short | 16 | 178 | 1955.3% | 46.6% | 1939.4% |
| CONTRARIAN | 5 | equal | leveraged_short | 17 | 177 | 1973.0% | 45.8% | 1956.0% |
| CONTRARIAN | 5 | equal | leveraged_short | 18 | 176 | 2474.5% | 44.9% | 2456.7% |
| CONTRARIAN | 5 | equal | leveraged_short | 19 | 175 | 3100.7% | 42.9% | 3082.0% |
| CONTRARIAN | 5 | equal | leveraged_short | 20 | 174 | 2001.4% | 43.1% | 1982.0% |
| CONTRARIAN | 5 | equal | leveraged_short | 21 | 173 | 2075.0% | 43.4% | 2054.9% |
| CONTRARIAN | 5 | equal | leveraged_short | 22 | 172 | 1712.3% | 45.9% | 1691.4% |
| CONTRARIAN | 5 | equal | leveraged_short | 23 | 171 | 1454.7% | 44.4% | 1433.0% |
| CONTRARIAN | 5 | equal | leveraged_short | 24 | 170 | 1499.5% | 45.3% | 1477.0% |
| CONTRARIAN | 5 | equal | leveraged_short | 25 | 169 | 1571.4% | 44.4% | 1548.1% |
| CONTRARIAN | 5 | equal | leveraged_short | 26 | 168 | 1734.2% | 42.9% | 1710.0% |
| CONTRARIAN | 5 | equal | leveraged_short | 27 | 167 | 1586.8% | 43.1% | 1561.8% |
| CONTRARIAN | 5 | equal | leveraged_short | 28 | 166 | 1487.3% | 44.0% | 1461.4% |
| CONTRARIAN | 5 | equal | leveraged_short | 29 | 165 | 1403.4% | 44.8% | 1376.5% |
| CONTRARIAN | 5 | equal | leveraged_short | 30 | 164 | 1187.1% | 44.5% | 1158.9% |
| CONTRARIAN | 5 | equal | leveraged_short | 31 | 163 | 1040.7% | 45.4% | 1011.8% |
| CONTRARIAN | 5 | equal | leveraged_short | 32 | 162 | 1071.7% | 42.6% | 1041.6% |
| CONTRARIAN | 5 | equal | leveraged_short | 33 | 161 | 1003.0% | 40.4% | 971.8% |
| CONTRARIAN | 5 | equal | leveraged_short | 34 | 160 | 964.9% | 40.6% | 932.3% |
| CONTRARIAN | 5 | equal | leveraged_short | 35 | 159 | 981.8% | 41.5% | 948.1% |
| CONTRARIAN | 5 | equal | leveraged_short | 36 | 158 | 1082.9% | 42.4% | 1048.3% |
| CONTRARIAN | 5 | equal | mixed | 1 | 8 | 307.5% | 37.5% | 306.1% |
| CONTRARIAN | 5 | equal | mixed | 2 | 8 | 286.0% | 50.0% | 280.1% |
| CONTRARIAN | 5 | equal | mixed | 3 | 8 | 645.5% | 50.0% | 639.5% |
| CONTRARIAN | 5 | equal | mixed | 4 | 8 | 635.5% | 50.0% | 630.8% |
| CONTRARIAN | 5 | equal | mixed | 5 | 8 | 263.9% | 37.5% | 257.8% |
| CONTRARIAN | 5 | equal | mixed | 6 | 8 | -4.4% | 25.0% | -10.3% |
| CONTRARIAN | 5 | equal | mixed | 7 | 8 | 262.3% | 37.5% | 255.1% |
| CONTRARIAN | 5 | equal | mixed | 8 | 8 | 96.3% | 50.0% | 86.8% |
| CONTRARIAN | 5 | equal | mixed | 9 | 8 | 248.1% | 37.5% | 236.9% |
| CONTRARIAN | 5 | equal | mixed | 10 | 8 | 262.7% | 50.0% | 251.7% |
| CONTRARIAN | 5 | equal | mixed | 11 | 8 | -2.9% | 25.0% | -15.7% |
| CONTRARIAN | 5 | equal | mixed | 12 | 8 | 4.1% | 37.5% | -10.5% |
| CONTRARIAN | 5 | equal | mixed | 13 | 8 | 6.3% | 50.0% | -10.3% |
| CONTRARIAN | 5 | equal | mixed | 14 | 8 | 1.3% | 25.0% | -11.6% |
| CONTRARIAN | 5 | equal | mixed | 15 | 8 | -0.8% | 25.0% | -12.0% |
| CONTRARIAN | 5 | equal | mixed | 16 | 8 | 5.1% | 37.5% | -8.0% |
| CONTRARIAN | 5 | equal | mixed | 17 | 8 | 276.1% | 62.5% | 260.5% |
| CONTRARIAN | 5 | equal | mixed | 18 | 8 | 276.4% | 50.0% | 258.3% |
| CONTRARIAN | 5 | equal | mixed | 19 | 8 | 353.2% | 50.0% | 331.3% |
| CONTRARIAN | 5 | equal | mixed | 20 | 8 | 1680.0% | 50.0% | 1656.3% |
| CONTRARIAN | 5 | equal | mixed | 21 | 8 | 2129.0% | 62.5% | 2103.8% |
| CONTRARIAN | 5 | equal | mixed | 22 | 8 | 2487.0% | 62.5% | 2457.5% |
| CONTRARIAN | 5 | equal | mixed | 23 | 8 | 4652.9% | 87.5% | 4621.0% |
| CONTRARIAN | 5 | equal | mixed | 24 | 8 | 3891.3% | 62.5% | 3858.1% |
| CONTRARIAN | 5 | equal | mixed | 25 | 8 | 3972.0% | 62.5% | 3936.8% |
| CONTRARIAN | 5 | equal | mixed | 26 | 8 | 3947.3% | 62.5% | 3909.7% |
| CONTRARIAN | 5 | equal | mixed | 27 | 8 | 3834.8% | 62.5% | 3798.3% |
| CONTRARIAN | 5 | equal | mixed | 28 | 8 | 3433.9% | 62.5% | 3396.7% |
| CONTRARIAN | 5 | equal | mixed | 29 | 8 | 3296.0% | 62.5% | 3259.3% |
| CONTRARIAN | 5 | equal | mixed | 30 | 8 | 3912.5% | 75.0% | 3879.3% |
| CONTRARIAN | 5 | equal | mixed | 31 | 8 | 3518.4% | 62.5% | 3483.5% |
| CONTRARIAN | 5 | equal | mixed | 32 | 8 | 3672.9% | 62.5% | 3636.0% |
| CONTRARIAN | 5 | equal | mixed | 33 | 8 | 3783.0% | 50.0% | 3744.5% |
| CONTRARIAN | 5 | equal | mixed | 34 | 8 | 3885.5% | 62.5% | 3846.4% |
| CONTRARIAN | 5 | equal | mixed | 35 | 8 | 4258.3% | 62.5% | 4216.7% |
| CONTRARIAN | 5 | equal | mixed | 36 | 8 | 4162.6% | 62.5% | 4117.8% |
| CONTRARIAN | 5 | inverse_vol | commodity | 1 | 2 | -4.4% | 0.0% | -8.2% |
| CONTRARIAN | 5 | inverse_vol | commodity | 2 | 2 | -9.3% | 0.0% | -12.9% |
| CONTRARIAN | 5 | inverse_vol | commodity | 3 | 2 | -8.7% | 0.0% | -15.6% |
| CONTRARIAN | 5 | inverse_vol | commodity | 4 | 2 | -12.3% | 0.0% | -20.7% |
| CONTRARIAN | 5 | inverse_vol | commodity | 5 | 2 | -12.4% | 0.0% | -18.7% |
| CONTRARIAN | 5 | inverse_vol | commodity | 6 | 2 | -9.8% | 0.0% | -20.0% |
| CONTRARIAN | 5 | inverse_vol | commodity | 7 | 2 | -8.5% | 0.0% | -20.0% |
| CONTRARIAN | 5 | inverse_vol | commodity | 8 | 2 | -9.0% | 0.0% | -20.4% |
| CONTRARIAN | 5 | inverse_vol | commodity | 9 | 2 | -11.3% | 0.0% | -25.2% |
| CONTRARIAN | 5 | inverse_vol | commodity | 10 | 2 | -12.1% | 0.0% | -25.3% |
| CONTRARIAN | 5 | inverse_vol | commodity | 11 | 2 | -14.6% | 0.0% | -27.6% |
| CONTRARIAN | 5 | inverse_vol | commodity | 12 | 2 | -15.3% | 0.0% | -30.5% |
| CONTRARIAN | 5 | inverse_vol | commodity | 13 | 2 | -18.4% | 0.0% | -30.3% |
| CONTRARIAN | 5 | inverse_vol | commodity | 14 | 2 | -19.7% | 0.0% | -31.6% |
| CONTRARIAN | 5 | inverse_vol | commodity | 15 | 2 | -20.2% | 0.0% | -35.8% |
| CONTRARIAN | 5 | inverse_vol | commodity | 16 | 2 | -18.1% | 0.0% | -31.5% |
| CONTRARIAN | 5 | inverse_vol | commodity | 17 | 2 | -18.6% | 0.0% | -32.8% |
| CONTRARIAN | 5 | inverse_vol | commodity | 18 | 2 | -18.4% | 0.0% | -35.8% |
| CONTRARIAN | 5 | inverse_vol | commodity | 19 | 2 | -21.1% | 0.0% | -36.1% |
| CONTRARIAN | 5 | inverse_vol | commodity | 20 | 2 | -25.2% | 0.0% | -42.4% |
| CONTRARIAN | 5 | inverse_vol | commodity | 21 | 2 | -26.3% | 0.0% | -39.8% |
| CONTRARIAN | 5 | inverse_vol | commodity | 22 | 2 | -28.9% | 0.0% | -39.1% |
| CONTRARIAN | 5 | inverse_vol | commodity | 23 | 2 | -29.0% | 0.0% | -43.4% |
| CONTRARIAN | 5 | inverse_vol | commodity | 24 | 2 | -32.8% | 0.0% | -42.8% |
| CONTRARIAN | 5 | inverse_vol | commodity | 25 | 2 | -34.0% | 0.0% | -40.9% |
| CONTRARIAN | 5 | inverse_vol | commodity | 26 | 2 | -31.0% | 0.0% | -39.4% |
| CONTRARIAN | 5 | inverse_vol | commodity | 27 | 2 | -33.9% | 0.0% | -41.3% |
| CONTRARIAN | 5 | inverse_vol | commodity | 28 | 2 | -33.8% | 0.0% | -43.6% |
| CONTRARIAN | 5 | inverse_vol | commodity | 29 | 2 | -26.5% | 0.0% | -33.9% |
| CONTRARIAN | 5 | inverse_vol | commodity | 30 | 2 | -26.3% | 0.0% | -33.2% |
| CONTRARIAN | 5 | inverse_vol | commodity | 31 | 2 | -19.9% | 0.0% | -30.8% |
| CONTRARIAN | 5 | inverse_vol | commodity | 32 | 2 | -12.6% | 0.0% | -26.3% |
| CONTRARIAN | 5 | inverse_vol | commodity | 33 | 2 | -20.9% | 0.0% | -35.0% |
| CONTRARIAN | 5 | inverse_vol | commodity | 34 | 2 | -12.7% | 0.0% | -27.2% |
| CONTRARIAN | 5 | inverse_vol | commodity | 35 | 2 | -12.2% | 0.0% | -27.8% |
| CONTRARIAN | 5 | inverse_vol | commodity | 36 | 2 | -18.2% | 0.0% | -34.7% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 1 | 4 | 0.1% | 50.0% | -0.6% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 2 | 4 | 1.2% | 25.0% | 2.5% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 3 | 4 | 8.6% | 75.0% | 8.0% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 4 | 4 | 11.0% | 100.0% | 12.5% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 5 | 4 | 12.3% | 100.0% | 9.3% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 6 | 4 | 16.7% | 100.0% | 13.1% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 7 | 4 | 16.4% | 75.0% | 10.4% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 8 | 4 | 11.3% | 75.0% | 6.5% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 9 | 4 | 10.1% | 75.0% | 6.7% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 10 | 4 | 11.3% | 50.0% | 8.0% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 11 | 4 | 13.6% | 75.0% | 9.1% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 12 | 4 | 20.1% | 100.0% | 14.7% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 13 | 4 | 24.2% | 100.0% | 19.5% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 14 | 4 | 32.8% | 100.0% | 25.8% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 15 | 4 | 18.3% | 100.0% | 14.8% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 16 | 4 | 24.8% | 100.0% | 16.4% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 17 | 4 | 26.8% | 100.0% | 20.8% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 18 | 4 | 12.7% | 75.0% | 11.2% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 19 | 4 | 15.3% | 75.0% | 14.9% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 20 | 4 | 6.0% | 50.0% | 1.6% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 21 | 4 | 2.2% | 50.0% | -2.6% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 22 | 4 | 3.6% | 50.0% | -6.2% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 23 | 4 | 3.7% | 50.0% | -5.9% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 24 | 4 | 2.6% | 75.0% | -8.2% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 25 | 4 | -0.1% | 75.0% | -6.9% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 26 | 4 | -1.2% | 50.0% | -8.5% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 27 | 4 | -0.1% | 75.0% | -13.6% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 28 | 4 | 0.8% | 75.0% | -13.8% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 29 | 4 | -0.4% | 75.0% | -14.6% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 30 | 4 | 3.7% | 75.0% | -13.8% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 31 | 4 | 5.4% | 75.0% | -11.4% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 32 | 4 | 4.9% | 75.0% | -14.3% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 33 | 4 | 6.6% | 75.0% | -16.2% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 34 | 4 | 9.3% | 75.0% | -15.2% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 35 | 4 | 12.5% | 75.0% | -15.5% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 36 | 4 | 17.5% | 75.0% | -13.4% |
| CONTRARIAN | 5 | inverse_vol | geographic | 1 | 20 | 264.9% | 50.0% | 263.2% |
| CONTRARIAN | 5 | inverse_vol | geographic | 2 | 20 | 453.8% | 55.0% | 452.1% |
| CONTRARIAN | 5 | inverse_vol | geographic | 3 | 20 | 727.6% | 50.0% | 723.8% |
| CONTRARIAN | 5 | inverse_vol | geographic | 4 | 20 | 291.2% | 55.0% | 286.0% |
| CONTRARIAN | 5 | inverse_vol | geographic | 5 | 20 | 0.9% | 50.0% | -4.5% |
| CONTRARIAN | 5 | inverse_vol | geographic | 6 | 20 | 476.2% | 60.0% | 470.6% |
| CONTRARIAN | 5 | inverse_vol | geographic | 7 | 20 | 446.7% | 50.0% | 440.8% |
| CONTRARIAN | 5 | inverse_vol | geographic | 8 | 20 | 11.6% | 55.0% | 5.0% |
| CONTRARIAN | 5 | inverse_vol | geographic | 9 | 20 | 0.9% | 50.0% | -6.0% |
| CONTRARIAN | 5 | inverse_vol | geographic | 10 | 20 | -0.2% | 35.0% | -7.0% |
| CONTRARIAN | 5 | inverse_vol | geographic | 11 | 20 | -0.8% | 40.0% | -9.4% |
| CONTRARIAN | 5 | inverse_vol | geographic | 12 | 20 | -1.2% | 40.0% | -10.5% |
| CONTRARIAN | 5 | inverse_vol | geographic | 13 | 20 | -0.4% | 40.0% | -11.7% |
| CONTRARIAN | 5 | inverse_vol | geographic | 14 | 20 | 0.6% | 40.0% | -11.9% |
| CONTRARIAN | 5 | inverse_vol | geographic | 15 | 20 | 0.3% | 45.0% | -14.3% |
| CONTRARIAN | 5 | inverse_vol | geographic | 16 | 20 | 2.8% | 50.0% | -14.3% |
| CONTRARIAN | 5 | inverse_vol | geographic | 17 | 20 | 2.9% | 50.0% | -15.4% |
| CONTRARIAN | 5 | inverse_vol | geographic | 18 | 20 | 3.8% | 60.0% | -17.1% |
| CONTRARIAN | 5 | inverse_vol | geographic | 19 | 20 | 297.0% | 60.0% | 273.4% |
| CONTRARIAN | 5 | inverse_vol | geographic | 20 | 20 | 7.7% | 60.0% | -18.5% |
| CONTRARIAN | 5 | inverse_vol | geographic | 21 | 20 | 8.8% | 55.0% | -19.8% |
| CONTRARIAN | 5 | inverse_vol | geographic | 22 | 20 | 8.8% | 65.0% | -20.7% |
| CONTRARIAN | 5 | inverse_vol | geographic | 23 | 20 | 315.9% | 65.0% | 284.3% |
| CONTRARIAN | 5 | inverse_vol | geographic | 24 | 20 | 10.2% | 60.0% | -22.0% |
| CONTRARIAN | 5 | inverse_vol | geographic | 25 | 20 | 12.9% | 65.0% | -21.6% |
| CONTRARIAN | 5 | inverse_vol | geographic | 26 | 20 | 13.0% | 65.0% | -23.2% |
| CONTRARIAN | 5 | inverse_vol | geographic | 27 | 20 | 15.9% | 65.0% | -20.4% |
| CONTRARIAN | 5 | inverse_vol | geographic | 28 | 20 | 17.8% | 70.0% | -19.7% |
| CONTRARIAN | 5 | inverse_vol | geographic | 29 | 20 | 17.9% | 75.0% | -20.7% |
| CONTRARIAN | 5 | inverse_vol | geographic | 30 | 20 | 17.8% | 75.0% | -21.6% |
| CONTRARIAN | 5 | inverse_vol | geographic | 31 | 20 | 19.5% | 70.0% | -20.1% |
| CONTRARIAN | 5 | inverse_vol | geographic | 32 | 20 | 20.5% | 75.0% | -19.3% |
| CONTRARIAN | 5 | inverse_vol | geographic | 33 | 20 | 20.1% | 80.0% | -17.9% |
| CONTRARIAN | 5 | inverse_vol | geographic | 34 | 20 | 21.4% | 80.0% | -17.8% |
| CONTRARIAN | 5 | inverse_vol | geographic | 35 | 20 | 20.0% | 80.0% | -17.3% |
| CONTRARIAN | 5 | inverse_vol | geographic | 36 | 20 | 19.8% | 80.0% | -18.4% |
| CONTRARIAN | 5 | inverse_vol | leveraged_long | 1 | 1 | -12.8% | 0.0% | -9.9% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 1 | 152 | 655.6% | 45.4% | 654.6% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 2 | 152 | 2423.0% | 45.4% | 2421.0% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 3 | 151 | 2041.3% | 45.7% | 2038.2% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 4 | 150 | 2281.3% | 46.0% | 2277.2% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 5 | 149 | 2270.5% | 43.6% | 2265.4% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 6 | 148 | 1819.0% | 48.0% | 1812.9% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 7 | 147 | 2221.1% | 49.0% | 2213.8% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 8 | 146 | 3403.1% | 46.6% | 3394.7% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 9 | 145 | 3874.8% | 46.2% | 3865.4% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 10 | 144 | 4740.6% | 45.8% | 4729.7% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 11 | 143 | 5735.9% | 49.0% | 5724.3% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 12 | 142 | 3724.1% | 44.4% | 3711.5% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 13 | 141 | 3046.2% | 45.4% | 3032.6% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 14 | 140 | 2534.2% | 43.6% | 2519.9% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 15 | 139 | 2841.6% | 43.2% | 2826.4% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 16 | 138 | 2055.9% | 44.9% | 2039.8% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 17 | 137 | 1991.3% | 46.7% | 1974.1% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 18 | 136 | 2184.0% | 44.1% | 2166.1% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 19 | 135 | 2398.8% | 41.5% | 2379.9% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 20 | 134 | 1819.6% | 44.0% | 1799.8% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 21 | 133 | 1730.9% | 46.6% | 1710.5% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 22 | 132 | 1540.7% | 46.2% | 1519.5% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 23 | 131 | 1418.3% | 48.1% | 1396.4% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 24 | 130 | 1294.4% | 47.7% | 1271.4% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 25 | 129 | 1484.5% | 46.5% | 1460.4% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 26 | 128 | 1608.6% | 46.9% | 1583.4% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 27 | 127 | 1532.8% | 48.0% | 1506.8% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 28 | 126 | 1642.2% | 46.8% | 1615.5% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 29 | 125 | 1635.4% | 48.0% | 1607.6% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 30 | 124 | 1475.4% | 46.8% | 1446.6% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 31 | 123 | 1242.4% | 44.7% | 1212.7% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 32 | 122 | 1365.6% | 42.6% | 1334.6% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 33 | 121 | 1322.4% | 43.8% | 1289.9% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 34 | 120 | 1238.3% | 46.7% | 1204.5% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 35 | 119 | 1261.4% | 42.0% | 1226.7% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 36 | 118 | 1361.4% | 44.1% | 1325.7% |
| CONTRARIAN | 5 | inverse_vol | mixed | 1 | 34 | 1.7% | 55.9% | 0.5% |
| CONTRARIAN | 5 | inverse_vol | mixed | 2 | 34 | 168.7% | 58.8% | 165.4% |
| CONTRARIAN | 5 | inverse_vol | mixed | 3 | 34 | 2.7% | 55.9% | -0.5% |
| CONTRARIAN | 5 | inverse_vol | mixed | 4 | 34 | 167.8% | 58.8% | 163.3% |
| CONTRARIAN | 5 | inverse_vol | mixed | 5 | 34 | 1421.8% | 58.8% | 1416.0% |
| CONTRARIAN | 5 | inverse_vol | mixed | 6 | 34 | 1521.4% | 64.7% | 1514.6% |
| CONTRARIAN | 5 | inverse_vol | mixed | 7 | 34 | 1921.2% | 55.9% | 1913.9% |
| CONTRARIAN | 5 | inverse_vol | mixed | 8 | 34 | 1973.7% | 52.9% | 1966.0% |
| CONTRARIAN | 5 | inverse_vol | mixed | 9 | 34 | 1844.4% | 55.9% | 1835.1% |
| CONTRARIAN | 5 | inverse_vol | mixed | 10 | 34 | 1280.4% | 61.8% | 1271.7% |
| CONTRARIAN | 5 | inverse_vol | mixed | 11 | 34 | 1218.7% | 58.8% | 1208.3% |
| CONTRARIAN | 5 | inverse_vol | mixed | 12 | 34 | 1684.2% | 61.8% | 1673.0% |
| CONTRARIAN | 5 | inverse_vol | mixed | 13 | 34 | 1367.2% | 61.8% | 1355.2% |
| CONTRARIAN | 5 | inverse_vol | mixed | 14 | 34 | 1337.5% | 55.9% | 1324.1% |
| CONTRARIAN | 5 | inverse_vol | mixed | 15 | 34 | 1226.4% | 44.1% | 1212.2% |
| CONTRARIAN | 5 | inverse_vol | mixed | 16 | 34 | 1366.5% | 44.1% | 1351.9% |
| CONTRARIAN | 5 | inverse_vol | mixed | 17 | 34 | 1512.6% | 47.1% | 1496.9% |
| CONTRARIAN | 5 | inverse_vol | mixed | 18 | 34 | 1513.1% | 50.0% | 1495.4% |
| CONTRARIAN | 5 | inverse_vol | mixed | 19 | 34 | 1442.0% | 47.1% | 1423.5% |
| CONTRARIAN | 5 | inverse_vol | mixed | 20 | 34 | 1826.3% | 50.0% | 1808.4% |
| CONTRARIAN | 5 | inverse_vol | mixed | 21 | 34 | 1802.2% | 50.0% | 1782.6% |
| CONTRARIAN | 5 | inverse_vol | mixed | 22 | 34 | 1983.1% | 58.8% | 1961.9% |
| CONTRARIAN | 5 | inverse_vol | mixed | 23 | 34 | 1669.8% | 47.1% | 1647.9% |
| CONTRARIAN | 5 | inverse_vol | mixed | 24 | 34 | 2078.0% | 52.9% | 2055.3% |
| CONTRARIAN | 5 | inverse_vol | mixed | 25 | 34 | 2119.8% | 52.9% | 2096.9% |
| CONTRARIAN | 5 | inverse_vol | mixed | 26 | 34 | 2267.2% | 47.1% | 2244.8% |
| CONTRARIAN | 5 | inverse_vol | mixed | 27 | 34 | 2199.8% | 47.1% | 2176.2% |
| CONTRARIAN | 5 | inverse_vol | mixed | 28 | 34 | 1799.6% | 52.9% | 1774.8% |
| CONTRARIAN | 5 | inverse_vol | mixed | 29 | 34 | 1660.0% | 50.0% | 1635.0% |
| CONTRARIAN | 5 | inverse_vol | mixed | 30 | 34 | 1680.5% | 52.9% | 1654.8% |
| CONTRARIAN | 5 | inverse_vol | mixed | 31 | 34 | 1728.1% | 52.9% | 1701.1% |
| CONTRARIAN | 5 | inverse_vol | mixed | 32 | 34 | 1685.5% | 50.0% | 1657.6% |
| CONTRARIAN | 5 | inverse_vol | mixed | 33 | 34 | 1647.3% | 55.9% | 1618.7% |
| CONTRARIAN | 5 | inverse_vol | mixed | 34 | 34 | 1668.3% | 52.9% | 1639.6% |
| CONTRARIAN | 5 | inverse_vol | mixed | 35 | 34 | 1734.1% | 55.9% | 1702.5% |
| CONTRARIAN | 5 | inverse_vol | mixed | 36 | 34 | 1874.5% | 58.8% | 1842.1% |
| CONTRARIAN | 10 | equal | commodity | 1 | 1 | 2.0% | 100.0% | -2.0% |
| CONTRARIAN | 10 | equal | commodity | 2 | 1 | -7.6% | 0.0% | -13.2% |
| CONTRARIAN | 10 | equal | commodity | 3 | 1 | -12.4% | 0.0% | -20.2% |
| CONTRARIAN | 10 | equal | commodity | 4 | 1 | -13.6% | 0.0% | -16.4% |
| CONTRARIAN | 10 | equal | commodity | 5 | 1 | -5.3% | 0.0% | -13.4% |
| CONTRARIAN | 10 | equal | commodity | 6 | 1 | -10.4% | 0.0% | -19.1% |
| CONTRARIAN | 10 | equal | commodity | 7 | 1 | -11.1% | 0.0% | -21.1% |
| CONTRARIAN | 10 | equal | commodity | 8 | 1 | -13.8% | 0.0% | -26.1% |
| CONTRARIAN | 10 | equal | commodity | 9 | 1 | -6.3% | 0.0% | -20.6% |
| CONTRARIAN | 10 | equal | commodity | 10 | 1 | -8.6% | 0.0% | -21.2% |
| CONTRARIAN | 10 | equal | commodity | 11 | 1 | -10.4% | 0.0% | -25.9% |
| CONTRARIAN | 10 | equal | commodity | 12 | 1 | -20.5% | 0.0% | -32.1% |
| CONTRARIAN | 10 | equal | commodity | 13 | 1 | -25.7% | 0.0% | -38.7% |
| CONTRARIAN | 10 | equal | commodity | 14 | 1 | -26.1% | 0.0% | -40.7% |
| CONTRARIAN | 10 | equal | commodity | 15 | 1 | -21.3% | 0.0% | -33.2% |
| CONTRARIAN | 10 | equal | commodity | 16 | 1 | -12.5% | 0.0% | -22.9% |
| CONTRARIAN | 10 | equal | commodity | 17 | 1 | -15.3% | 0.0% | -31.8% |
| CONTRARIAN | 10 | equal | commodity | 18 | 1 | -13.9% | 0.0% | -28.7% |
| CONTRARIAN | 10 | equal | commodity | 19 | 1 | -19.5% | 0.0% | -37.6% |
| CONTRARIAN | 10 | equal | commodity | 20 | 1 | -17.2% | 0.0% | -35.3% |
| CONTRARIAN | 10 | equal | commodity | 21 | 1 | -20.7% | 0.0% | -35.7% |
| CONTRARIAN | 10 | equal | commodity | 22 | 1 | -28.3% | 0.0% | -44.3% |
| CONTRARIAN | 10 | equal | commodity | 23 | 1 | -29.3% | 0.0% | -37.4% |
| CONTRARIAN | 10 | equal | commodity | 24 | 1 | -29.0% | 0.0% | -33.3% |
| CONTRARIAN | 10 | equal | commodity | 25 | 1 | -23.6% | 0.0% | -36.0% |
| CONTRARIAN | 10 | equal | commodity | 26 | 1 | -28.5% | 0.0% | -40.3% |
| CONTRARIAN | 10 | equal | commodity | 27 | 1 | -30.2% | 0.0% | -39.7% |
| CONTRARIAN | 10 | equal | commodity | 28 | 1 | -27.9% | 0.0% | -31.5% |
| CONTRARIAN | 10 | equal | commodity | 29 | 1 | -20.8% | 0.0% | -23.1% |
| CONTRARIAN | 10 | equal | commodity | 30 | 1 | -21.4% | 0.0% | -31.3% |
| CONTRARIAN | 10 | equal | commodity | 31 | 1 | -8.6% | 0.0% | -20.0% |
| CONTRARIAN | 10 | equal | commodity | 32 | 1 | -15.6% | 0.0% | -27.3% |
| CONTRARIAN | 10 | equal | commodity | 33 | 1 | -0.3% | 0.0% | -12.0% |
| CONTRARIAN | 10 | equal | commodity | 34 | 1 | 4.4% | 100.0% | -11.5% |
| CONTRARIAN | 10 | equal | commodity | 35 | 1 | -5.3% | 0.0% | -21.6% |
| CONTRARIAN | 10 | equal | commodity | 36 | 1 | -1.4% | 0.0% | -18.7% |
| CONTRARIAN | 10 | equal | geographic | 1 | 3 | -5.5% | 33.3% | -5.1% |
| CONTRARIAN | 10 | equal | geographic | 2 | 3 | -2.4% | 33.3% | -2.5% |
| CONTRARIAN | 10 | equal | geographic | 3 | 3 | -0.3% | 33.3% | -2.7% |
| CONTRARIAN | 10 | equal | geographic | 4 | 3 | 6.7% | 100.0% | 2.2% |
| CONTRARIAN | 10 | equal | geographic | 5 | 3 | 8.8% | 100.0% | 2.0% |
| CONTRARIAN | 10 | equal | geographic | 6 | 3 | 10.9% | 100.0% | 3.8% |
| CONTRARIAN | 10 | equal | geographic | 7 | 3 | 10.5% | 100.0% | 3.5% |
| CONTRARIAN | 10 | equal | geographic | 8 | 3 | 8.6% | 66.7% | 6.5% |
| CONTRARIAN | 10 | equal | geographic | 9 | 3 | 4.5% | 33.3% | 2.1% |
| CONTRARIAN | 10 | equal | geographic | 10 | 3 | -2.7% | 33.3% | -1.3% |
| CONTRARIAN | 10 | equal | geographic | 11 | 3 | -3.4% | 33.3% | -6.3% |
| CONTRARIAN | 10 | equal | geographic | 12 | 3 | 1.2% | 33.3% | -6.0% |
| CONTRARIAN | 10 | equal | geographic | 13 | 3 | 5.8% | 33.3% | -5.6% |
| CONTRARIAN | 10 | equal | geographic | 14 | 3 | 5.7% | 33.3% | -7.5% |
| CONTRARIAN | 10 | equal | geographic | 15 | 3 | 4.2% | 33.3% | -11.0% |
| CONTRARIAN | 10 | equal | geographic | 16 | 3 | 6.4% | 33.3% | -12.4% |
| CONTRARIAN | 10 | equal | geographic | 17 | 3 | 5.8% | 66.7% | -14.9% |
| CONTRARIAN | 10 | equal | geographic | 18 | 3 | 7.5% | 66.7% | -17.9% |
| CONTRARIAN | 10 | equal | geographic | 19 | 3 | 11.0% | 66.7% | -18.5% |
| CONTRARIAN | 10 | equal | geographic | 20 | 3 | 11.1% | 66.7% | -19.6% |
| CONTRARIAN | 10 | equal | geographic | 21 | 3 | 17.5% | 66.7% | -16.9% |
| CONTRARIAN | 10 | equal | geographic | 22 | 3 | 20.3% | 100.0% | -17.1% |
| CONTRARIAN | 10 | equal | geographic | 23 | 3 | 17.8% | 100.0% | -23.0% |
| CONTRARIAN | 10 | equal | geographic | 24 | 3 | 24.7% | 100.0% | -17.9% |
| CONTRARIAN | 10 | equal | geographic | 25 | 3 | 29.3% | 100.0% | -17.5% |
| CONTRARIAN | 10 | equal | geographic | 26 | 3 | 28.0% | 100.0% | -15.1% |
| CONTRARIAN | 10 | equal | geographic | 27 | 3 | 28.0% | 100.0% | -18.1% |
| CONTRARIAN | 10 | equal | geographic | 28 | 3 | 35.2% | 100.0% | -7.7% |
| CONTRARIAN | 10 | equal | geographic | 29 | 3 | 33.7% | 100.0% | -13.9% |
| CONTRARIAN | 10 | equal | geographic | 30 | 3 | 28.9% | 100.0% | -15.0% |
| CONTRARIAN | 10 | equal | geographic | 31 | 3 | 34.6% | 100.0% | -11.2% |
| CONTRARIAN | 10 | equal | geographic | 32 | 3 | 31.3% | 100.0% | -13.3% |
| CONTRARIAN | 10 | equal | geographic | 33 | 3 | 33.3% | 100.0% | -6.3% |
| CONTRARIAN | 10 | equal | geographic | 34 | 3 | 36.9% | 100.0% | -0.3% |
| CONTRARIAN | 10 | equal | geographic | 35 | 3 | 28.9% | 100.0% | -1.4% |
| CONTRARIAN | 10 | equal | geographic | 36 | 3 | 23.9% | 100.0% | -6.2% |
| CONTRARIAN | 10 | equal | leveraged_short | 1 | 174 | 618.5% | 48.9% | 617.5% |
| CONTRARIAN | 10 | equal | leveraged_short | 2 | 173 | 1313.0% | 48.6% | 1311.1% |
| CONTRARIAN | 10 | equal | leveraged_short | 3 | 172 | 1198.3% | 48.3% | 1195.2% |
| CONTRARIAN | 10 | equal | leveraged_short | 4 | 171 | 1649.9% | 48.0% | 1645.8% |
| CONTRARIAN | 10 | equal | leveraged_short | 5 | 170 | 1506.2% | 48.2% | 1501.2% |
| CONTRARIAN | 10 | equal | leveraged_short | 6 | 169 | 1202.0% | 49.1% | 1195.8% |
| CONTRARIAN | 10 | equal | leveraged_short | 7 | 168 | 1432.2% | 49.4% | 1424.9% |
| CONTRARIAN | 10 | equal | leveraged_short | 8 | 167 | 1939.3% | 49.7% | 1930.9% |
| CONTRARIAN | 10 | equal | leveraged_short | 9 | 166 | 1988.6% | 50.6% | 1979.3% |
| CONTRARIAN | 10 | equal | leveraged_short | 10 | 165 | 2613.0% | 50.3% | 2602.3% |
| CONTRARIAN | 10 | equal | leveraged_short | 11 | 164 | 4446.2% | 51.8% | 4434.6% |
| CONTRARIAN | 10 | equal | leveraged_short | 12 | 163 | 4058.8% | 52.1% | 4046.2% |
| CONTRARIAN | 10 | equal | leveraged_short | 13 | 162 | 2488.5% | 49.4% | 2475.0% |
| CONTRARIAN | 10 | equal | leveraged_short | 14 | 161 | 2346.8% | 49.1% | 2332.3% |
| CONTRARIAN | 10 | equal | leveraged_short | 15 | 160 | 2549.6% | 46.2% | 2534.1% |
| CONTRARIAN | 10 | equal | leveraged_short | 16 | 159 | 1957.6% | 45.9% | 1941.1% |
| CONTRARIAN | 10 | equal | leveraged_short | 17 | 158 | 1327.5% | 49.4% | 1310.2% |
| CONTRARIAN | 10 | equal | leveraged_short | 18 | 157 | 1588.1% | 48.4% | 1570.1% |
| CONTRARIAN | 10 | equal | leveraged_short | 19 | 156 | 2113.3% | 48.1% | 2094.2% |
| CONTRARIAN | 10 | equal | leveraged_short | 20 | 155 | 1976.1% | 46.5% | 1955.9% |
| CONTRARIAN | 10 | equal | leveraged_short | 21 | 154 | 1463.1% | 47.4% | 1442.3% |
| CONTRARIAN | 10 | equal | leveraged_short | 22 | 153 | 1234.0% | 46.4% | 1212.4% |
| CONTRARIAN | 10 | equal | leveraged_short | 23 | 152 | 922.8% | 44.7% | 900.5% |
| CONTRARIAN | 10 | equal | leveraged_short | 24 | 151 | 937.8% | 45.7% | 914.5% |
| CONTRARIAN | 10 | equal | leveraged_short | 25 | 150 | 994.0% | 44.0% | 969.8% |
| CONTRARIAN | 10 | equal | leveraged_short | 26 | 149 | 1068.3% | 47.0% | 1043.3% |
| CONTRARIAN | 10 | equal | leveraged_short | 27 | 148 | 997.1% | 46.6% | 971.1% |
| CONTRARIAN | 10 | equal | leveraged_short | 28 | 147 | 994.3% | 49.7% | 967.5% |
| CONTRARIAN | 10 | equal | leveraged_short | 29 | 146 | 914.9% | 50.0% | 887.4% |
| CONTRARIAN | 10 | equal | leveraged_short | 30 | 145 | 760.5% | 51.0% | 731.8% |
| CONTRARIAN | 10 | equal | leveraged_short | 31 | 144 | 671.4% | 51.4% | 641.8% |
| CONTRARIAN | 10 | equal | leveraged_short | 32 | 143 | 708.2% | 50.3% | 677.6% |
| CONTRARIAN | 10 | equal | leveraged_short | 33 | 143 | 663.0% | 47.6% | 630.9% |
| CONTRARIAN | 10 | equal | leveraged_short | 34 | 142 | 676.2% | 50.0% | 643.2% |
| CONTRARIAN | 10 | equal | leveraged_short | 35 | 141 | 702.2% | 51.8% | 667.9% |
| CONTRARIAN | 10 | equal | leveraged_short | 36 | 140 | 811.3% | 52.1% | 776.1% |
| CONTRARIAN | 10 | equal | mixed | 1 | 35 | 68.7% | 54.3% | 66.8% |
| CONTRARIAN | 10 | equal | mixed | 2 | 35 | 95.0% | 62.9% | 91.4% |
| CONTRARIAN | 10 | equal | mixed | 3 | 35 | 136.1% | 60.0% | 132.1% |
| CONTRARIAN | 10 | equal | mixed | 4 | 35 | 186.7% | 62.9% | 182.4% |
| CONTRARIAN | 10 | equal | mixed | 5 | 35 | 150.1% | 45.7% | 144.5% |
| CONTRARIAN | 10 | equal | mixed | 6 | 35 | 639.6% | 51.4% | 633.7% |
| CONTRARIAN | 10 | equal | mixed | 7 | 35 | 632.2% | 51.4% | 626.1% |
| CONTRARIAN | 10 | equal | mixed | 8 | 35 | 652.4% | 54.3% | 645.2% |
| CONTRARIAN | 10 | equal | mixed | 9 | 35 | 642.8% | 51.4% | 634.7% |
| CONTRARIAN | 10 | equal | mixed | 10 | 35 | 681.4% | 54.3% | 673.6% |
| CONTRARIAN | 10 | equal | mixed | 11 | 35 | 655.4% | 45.7% | 646.9% |
| CONTRARIAN | 10 | equal | mixed | 12 | 35 | 602.9% | 42.9% | 593.8% |
| CONTRARIAN | 10 | equal | mixed | 13 | 35 | 554.6% | 51.4% | 544.5% |
| CONTRARIAN | 10 | equal | mixed | 14 | 35 | 553.0% | 48.6% | 542.1% |
| CONTRARIAN | 10 | equal | mixed | 15 | 35 | 524.3% | 45.7% | 512.7% |
| CONTRARIAN | 10 | equal | mixed | 16 | 35 | 538.8% | 45.7% | 526.0% |
| CONTRARIAN | 10 | equal | mixed | 17 | 35 | 641.2% | 51.4% | 626.7% |
| CONTRARIAN | 10 | equal | mixed | 18 | 35 | 943.2% | 48.6% | 926.9% |
| CONTRARIAN | 10 | equal | mixed | 19 | 35 | 888.3% | 51.4% | 871.3% |
| CONTRARIAN | 10 | equal | mixed | 20 | 35 | 885.4% | 45.7% | 868.0% |
| CONTRARIAN | 10 | equal | mixed | 21 | 35 | 929.9% | 51.4% | 910.2% |
| CONTRARIAN | 10 | equal | mixed | 22 | 35 | 1052.3% | 51.4% | 1031.3% |
| CONTRARIAN | 10 | equal | mixed | 23 | 35 | 1187.5% | 60.0% | 1165.0% |
| CONTRARIAN | 10 | equal | mixed | 24 | 35 | 1145.0% | 54.3% | 1121.7% |
| CONTRARIAN | 10 | equal | mixed | 25 | 35 | 1240.8% | 57.1% | 1216.7% |
| CONTRARIAN | 10 | equal | mixed | 26 | 35 | 1250.7% | 51.4% | 1225.1% |
| CONTRARIAN | 10 | equal | mixed | 27 | 35 | 1192.1% | 48.6% | 1166.5% |
| CONTRARIAN | 10 | equal | mixed | 28 | 35 | 1164.6% | 48.6% | 1137.0% |
| CONTRARIAN | 10 | equal | mixed | 29 | 35 | 1041.0% | 57.1% | 1012.2% |
| CONTRARIAN | 10 | equal | mixed | 30 | 35 | 1031.5% | 57.1% | 1002.9% |
| CONTRARIAN | 10 | equal | mixed | 31 | 35 | 986.1% | 57.1% | 955.9% |
| CONTRARIAN | 10 | equal | mixed | 32 | 35 | 979.4% | 54.3% | 947.9% |
| CONTRARIAN | 10 | equal | mixed | 33 | 34 | 974.4% | 50.0% | 943.3% |
| CONTRARIAN | 10 | equal | mixed | 34 | 34 | 992.8% | 47.1% | 959.9% |
| CONTRARIAN | 10 | equal | mixed | 35 | 34 | 1065.5% | 47.1% | 1031.8% |
| CONTRARIAN | 10 | equal | mixed | 36 | 34 | 1068.5% | 47.1% | 1032.9% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 1 | 2 | 0.2% | 50.0% | -0.4% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 2 | 2 | -2.2% | 0.0% | -4.9% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 3 | 2 | -1.2% | 50.0% | -3.7% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 4 | 2 | -0.1% | 0.0% | -6.9% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 5 | 2 | 0.1% | 50.0% | -8.6% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 6 | 2 | 0.4% | 50.0% | -7.7% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 7 | 2 | -3.2% | 0.0% | -14.8% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 8 | 2 | -3.6% | 0.0% | -11.3% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 9 | 2 | -0.8% | 50.0% | -14.4% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 10 | 2 | -2.2% | 50.0% | -18.4% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 11 | 2 | -1.8% | 50.0% | -19.5% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 12 | 2 | -1.0% | 50.0% | -21.1% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 13 | 2 | -1.0% | 50.0% | -19.3% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 14 | 2 | 0.6% | 50.0% | -20.0% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 15 | 2 | 2.7% | 50.0% | -19.7% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 16 | 2 | 2.3% | 50.0% | -18.8% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 17 | 2 | -0.4% | 50.0% | -23.5% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 18 | 2 | -0.5% | 50.0% | -25.5% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 19 | 2 | 0.3% | 50.0% | -22.4% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 20 | 2 | 3.2% | 50.0% | -20.4% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 21 | 2 | 5.9% | 50.0% | -18.7% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 22 | 2 | 2.7% | 50.0% | -21.8% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 23 | 2 | 4.2% | 50.0% | -22.9% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 24 | 2 | 2.4% | 50.0% | -23.1% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 25 | 2 | 3.8% | 50.0% | -19.4% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 26 | 2 | 2.9% | 50.0% | -24.2% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 27 | 2 | 0.3% | 50.0% | -21.6% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 28 | 2 | 0.8% | 50.0% | -21.0% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 29 | 2 | 2.7% | 50.0% | -23.3% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 30 | 2 | 3.2% | 50.0% | -20.9% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 31 | 2 | -2.6% | 50.0% | -25.9% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 32 | 2 | -12.0% | 0.0% | -27.8% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 33 | 2 | -12.2% | 0.0% | -25.2% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 34 | 2 | -10.6% | 0.0% | -32.1% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 35 | 2 | -6.4% | 50.0% | -28.4% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 36 | 2 | -9.4% | 50.0% | -30.2% |
| CONTRARIAN | 10 | inverse_vol | geographic | 1 | 10 | -2.2% | 40.0% | -3.2% |
| CONTRARIAN | 10 | inverse_vol | geographic | 2 | 10 | -0.3% | 50.0% | -1.5% |
| CONTRARIAN | 10 | inverse_vol | geographic | 3 | 10 | 0.0% | 50.0% | -2.4% |
| CONTRARIAN | 10 | inverse_vol | geographic | 4 | 10 | 0.9% | 60.0% | -4.1% |
| CONTRARIAN | 10 | inverse_vol | geographic | 5 | 10 | 0.7% | 60.0% | -3.9% |
| CONTRARIAN | 10 | inverse_vol | geographic | 6 | 10 | 3.9% | 70.0% | -1.5% |
| CONTRARIAN | 10 | inverse_vol | geographic | 7 | 10 | 4.0% | 70.0% | 1.1% |
| CONTRARIAN | 10 | inverse_vol | geographic | 8 | 10 | 0.2% | 40.0% | -2.9% |
| CONTRARIAN | 10 | inverse_vol | geographic | 9 | 10 | 0.7% | 50.0% | -1.7% |
| CONTRARIAN | 10 | inverse_vol | geographic | 10 | 10 | -4.5% | 30.0% | -5.7% |
| CONTRARIAN | 10 | inverse_vol | geographic | 11 | 10 | -7.6% | 30.0% | -10.7% |
| CONTRARIAN | 10 | inverse_vol | geographic | 12 | 10 | -5.2% | 40.0% | -11.9% |
| CONTRARIAN | 10 | inverse_vol | geographic | 13 | 10 | 0.1% | 40.0% | -6.9% |
| CONTRARIAN | 10 | inverse_vol | geographic | 14 | 10 | 1.9% | 30.0% | -7.2% |
| CONTRARIAN | 10 | inverse_vol | geographic | 15 | 10 | -3.4% | 20.0% | -13.1% |
| CONTRARIAN | 10 | inverse_vol | geographic | 16 | 10 | 0.1% | 40.0% | -12.4% |
| CONTRARIAN | 10 | inverse_vol | geographic | 17 | 10 | -0.6% | 40.0% | -14.4% |
| CONTRARIAN | 10 | inverse_vol | geographic | 18 | 10 | -0.4% | 50.0% | -18.1% |
| CONTRARIAN | 10 | inverse_vol | geographic | 19 | 10 | 1.8% | 50.0% | -20.0% |
| CONTRARIAN | 10 | inverse_vol | geographic | 20 | 10 | 6.1% | 60.0% | -18.7% |
| CONTRARIAN | 10 | inverse_vol | geographic | 21 | 10 | 8.9% | 60.0% | -18.8% |
| CONTRARIAN | 10 | inverse_vol | geographic | 22 | 10 | 10.1% | 80.0% | -20.1% |
| CONTRARIAN | 10 | inverse_vol | geographic | 23 | 10 | 11.2% | 90.0% | -21.6% |
| CONTRARIAN | 10 | inverse_vol | geographic | 24 | 10 | 14.8% | 90.0% | -21.1% |
| CONTRARIAN | 10 | inverse_vol | geographic | 25 | 10 | 17.6% | 90.0% | -21.4% |
| CONTRARIAN | 10 | inverse_vol | geographic | 26 | 10 | 19.2% | 100.0% | -21.6% |
| CONTRARIAN | 10 | inverse_vol | geographic | 27 | 10 | 18.6% | 100.0% | -23.3% |
| CONTRARIAN | 10 | inverse_vol | geographic | 28 | 10 | 24.0% | 100.0% | -20.1% |
| CONTRARIAN | 10 | inverse_vol | geographic | 29 | 10 | 25.8% | 100.0% | -18.5% |
| CONTRARIAN | 10 | inverse_vol | geographic | 30 | 10 | 28.2% | 100.0% | -17.4% |
| CONTRARIAN | 10 | inverse_vol | geographic | 31 | 10 | 28.2% | 100.0% | -17.2% |
| CONTRARIAN | 10 | inverse_vol | geographic | 32 | 10 | 28.2% | 100.0% | -17.4% |
| CONTRARIAN | 10 | inverse_vol | geographic | 33 | 10 | 27.6% | 100.0% | -15.4% |
| CONTRARIAN | 10 | inverse_vol | geographic | 34 | 10 | 30.7% | 100.0% | -11.0% |
| CONTRARIAN | 10 | inverse_vol | geographic | 35 | 10 | 28.6% | 100.0% | -10.3% |
| CONTRARIAN | 10 | inverse_vol | geographic | 36 | 10 | 26.5% | 100.0% | -11.0% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 1 | 133 | 287.6% | 49.6% | 286.8% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 2 | 132 | 1035.6% | 54.5% | 1033.5% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 3 | 131 | 930.0% | 48.1% | 926.8% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 4 | 130 | 1217.5% | 53.8% | 1213.3% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 5 | 129 | 1124.2% | 55.0% | 1118.8% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 6 | 128 | 785.4% | 52.3% | 779.0% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 7 | 127 | 1033.2% | 58.3% | 1025.3% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 8 | 126 | 1371.1% | 54.8% | 1362.0% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 9 | 125 | 1612.2% | 54.4% | 1602.2% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 10 | 124 | 1890.7% | 50.8% | 1879.4% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 11 | 123 | 3004.0% | 56.1% | 2991.7% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 12 | 122 | 2838.8% | 54.1% | 2825.5% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 13 | 121 | 1636.0% | 53.7% | 1621.8% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 14 | 120 | 1613.1% | 50.0% | 1598.3% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 15 | 119 | 1524.2% | 49.6% | 1508.1% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 16 | 118 | 1376.3% | 53.4% | 1359.7% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 17 | 117 | 1061.1% | 53.0% | 1043.6% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 18 | 116 | 1195.6% | 50.0% | 1177.6% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 19 | 115 | 1426.7% | 51.3% | 1407.6% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 20 | 114 | 1444.4% | 49.1% | 1424.4% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 21 | 113 | 1033.2% | 48.7% | 1012.7% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 22 | 112 | 944.9% | 49.1% | 924.0% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 23 | 111 | 685.6% | 50.5% | 663.7% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 24 | 110 | 622.6% | 51.8% | 600.0% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 25 | 109 | 693.8% | 50.5% | 670.3% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 26 | 108 | 775.2% | 50.0% | 751.3% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 27 | 107 | 795.1% | 51.4% | 769.9% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 28 | 106 | 812.9% | 50.9% | 786.8% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 29 | 105 | 763.7% | 52.4% | 736.8% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 30 | 104 | 700.1% | 51.0% | 672.0% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 31 | 103 | 579.0% | 51.5% | 549.7% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 32 | 102 | 652.5% | 51.0% | 621.6% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 33 | 101 | 624.8% | 50.5% | 592.9% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 34 | 100 | 610.7% | 52.0% | 577.6% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 35 | 99 | 589.8% | 48.5% | 555.5% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 36 | 98 | 670.3% | 50.0% | 634.9% |
| CONTRARIAN | 10 | inverse_vol | mixed | 1 | 68 | 37.4% | 54.4% | 35.7% |
| CONTRARIAN | 10 | inverse_vol | mixed | 2 | 68 | 99.4% | 47.1% | 97.0% |
| CONTRARIAN | 10 | inverse_vol | mixed | 3 | 68 | 40.7% | 47.1% | 37.5% |
| CONTRARIAN | 10 | inverse_vol | mixed | 4 | 68 | 80.2% | 52.9% | 76.2% |
| CONTRARIAN | 10 | inverse_vol | mixed | 5 | 68 | 401.3% | 47.1% | 396.5% |
| CONTRARIAN | 10 | inverse_vol | mixed | 6 | 68 | 837.5% | 50.0% | 831.7% |
| CONTRARIAN | 10 | inverse_vol | mixed | 7 | 68 | 861.3% | 44.1% | 854.9% |
| CONTRARIAN | 10 | inverse_vol | mixed | 8 | 68 | 927.4% | 45.6% | 920.2% |
| CONTRARIAN | 10 | inverse_vol | mixed | 9 | 68 | 801.0% | 44.1% | 792.8% |
| CONTRARIAN | 10 | inverse_vol | mixed | 10 | 68 | 677.7% | 44.1% | 669.1% |
| CONTRARIAN | 10 | inverse_vol | mixed | 11 | 68 | 624.8% | 45.6% | 615.3% |
| CONTRARIAN | 10 | inverse_vol | mixed | 12 | 68 | 693.9% | 48.5% | 683.9% |
| CONTRARIAN | 10 | inverse_vol | mixed | 13 | 68 | 609.5% | 48.5% | 598.2% |
| CONTRARIAN | 10 | inverse_vol | mixed | 14 | 68 | 583.4% | 50.0% | 570.7% |
| CONTRARIAN | 10 | inverse_vol | mixed | 15 | 68 | 611.5% | 55.9% | 598.6% |
| CONTRARIAN | 10 | inverse_vol | mixed | 16 | 68 | 672.1% | 50.0% | 657.3% |
| CONTRARIAN | 10 | inverse_vol | mixed | 17 | 68 | 745.7% | 52.9% | 729.6% |
| CONTRARIAN | 10 | inverse_vol | mixed | 18 | 68 | 770.8% | 50.0% | 753.5% |
| CONTRARIAN | 10 | inverse_vol | mixed | 19 | 68 | 789.7% | 52.9% | 771.8% |
| CONTRARIAN | 10 | inverse_vol | mixed | 20 | 68 | 811.8% | 52.9% | 793.1% |
| CONTRARIAN | 10 | inverse_vol | mixed | 21 | 68 | 810.2% | 51.5% | 790.3% |
| CONTRARIAN | 10 | inverse_vol | mixed | 22 | 68 | 834.8% | 54.4% | 813.1% |
| CONTRARIAN | 10 | inverse_vol | mixed | 23 | 68 | 891.9% | 54.4% | 869.8% |
| CONTRARIAN | 10 | inverse_vol | mixed | 24 | 68 | 943.1% | 55.9% | 919.9% |
| CONTRARIAN | 10 | inverse_vol | mixed | 25 | 68 | 998.6% | 52.9% | 974.8% |
| CONTRARIAN | 10 | inverse_vol | mixed | 26 | 68 | 1050.8% | 54.4% | 1025.5% |
| CONTRARIAN | 10 | inverse_vol | mixed | 27 | 68 | 1011.3% | 55.9% | 985.7% |
| CONTRARIAN | 10 | inverse_vol | mixed | 28 | 68 | 874.9% | 55.9% | 848.6% |
| CONTRARIAN | 10 | inverse_vol | mixed | 29 | 68 | 885.7% | 58.8% | 858.4% |
| CONTRARIAN | 10 | inverse_vol | mixed | 30 | 68 | 889.2% | 57.4% | 861.6% |
| CONTRARIAN | 10 | inverse_vol | mixed | 31 | 68 | 958.8% | 57.4% | 930.1% |
| CONTRARIAN | 10 | inverse_vol | mixed | 32 | 68 | 957.4% | 58.8% | 928.0% |
| CONTRARIAN | 10 | inverse_vol | mixed | 33 | 68 | 927.8% | 60.3% | 896.8% |
| CONTRARIAN | 10 | inverse_vol | mixed | 34 | 68 | 927.4% | 63.2% | 895.4% |
| CONTRARIAN | 10 | inverse_vol | mixed | 35 | 68 | 945.4% | 58.8% | 912.2% |
| CONTRARIAN | 10 | inverse_vol | mixed | 36 | 68 | 971.5% | 60.3% | 936.9% |
| CONTRARIAN | 15 | equal | commodity | 1 | 1 | -3.0% | 0.0% | -8.5% |
| CONTRARIAN | 15 | equal | commodity | 2 | 1 | -4.7% | 0.0% | -14.4% |
| CONTRARIAN | 15 | equal | commodity | 3 | 1 | -13.7% | 0.0% | -25.1% |
| CONTRARIAN | 15 | equal | commodity | 4 | 1 | -17.0% | 0.0% | -30.7% |
| CONTRARIAN | 15 | equal | commodity | 5 | 1 | -14.6% | 0.0% | -23.1% |
| CONTRARIAN | 15 | equal | commodity | 6 | 1 | -8.8% | 0.0% | -22.9% |
| CONTRARIAN | 15 | equal | commodity | 7 | 1 | -10.8% | 0.0% | -25.5% |
| CONTRARIAN | 15 | equal | commodity | 8 | 1 | -8.5% | 0.0% | -24.6% |
| CONTRARIAN | 15 | equal | commodity | 9 | 1 | -9.0% | 0.0% | -27.4% |
| CONTRARIAN | 15 | equal | commodity | 10 | 1 | -6.0% | 0.0% | -26.6% |
| CONTRARIAN | 15 | equal | commodity | 11 | 1 | -4.7% | 0.0% | -23.5% |
| CONTRARIAN | 15 | equal | commodity | 12 | 1 | -4.5% | 0.0% | -26.4% |
| CONTRARIAN | 15 | equal | commodity | 13 | 1 | -13.9% | 0.0% | -31.8% |
| CONTRARIAN | 15 | equal | commodity | 14 | 1 | -18.8% | 0.0% | -38.1% |
| CONTRARIAN | 15 | equal | commodity | 15 | 1 | -17.3% | 0.0% | -38.3% |
| CONTRARIAN | 15 | equal | commodity | 16 | 1 | -14.8% | 0.0% | -32.8% |
| CONTRARIAN | 15 | equal | commodity | 17 | 1 | -5.7% | 0.0% | -22.2% |
| CONTRARIAN | 15 | equal | commodity | 18 | 1 | -10.3% | 0.0% | -33.2% |
| CONTRARIAN | 15 | equal | commodity | 19 | 1 | -11.8% | 0.0% | -33.0% |
| CONTRARIAN | 15 | equal | commodity | 20 | 1 | -12.6% | 0.0% | -37.2% |
| CONTRARIAN | 15 | equal | commodity | 21 | 1 | -12.9% | 0.0% | -37.5% |
| CONTRARIAN | 15 | equal | commodity | 22 | 1 | -17.7% | 0.0% | -39.1% |
| CONTRARIAN | 15 | equal | commodity | 23 | 1 | -24.2% | 0.0% | -46.6% |
| CONTRARIAN | 15 | equal | commodity | 24 | 1 | -25.1% | 0.0% | -39.1% |
| CONTRARIAN | 15 | equal | commodity | 25 | 1 | -25.5% | 0.0% | -35.6% |
| CONTRARIAN | 15 | equal | commodity | 26 | 1 | -22.2% | 0.0% | -40.8% |
| CONTRARIAN | 15 | equal | commodity | 27 | 1 | -27.0% | 0.0% | -44.9% |
| CONTRARIAN | 15 | equal | commodity | 28 | 1 | -28.3% | 0.0% | -43.8% |
| CONTRARIAN | 15 | equal | commodity | 29 | 1 | -25.9% | 0.0% | -35.2% |
| CONTRARIAN | 15 | equal | commodity | 30 | 1 | -18.5% | 0.0% | -26.5% |
| CONTRARIAN | 15 | equal | commodity | 31 | 1 | -20.0% | 0.0% | -35.9% |
| CONTRARIAN | 15 | equal | commodity | 32 | 1 | -12.6% | 0.0% | -30.1% |
| CONTRARIAN | 15 | equal | commodity | 33 | 1 | -19.1% | 0.0% | -37.0% |
| CONTRARIAN | 15 | equal | commodity | 34 | 1 | -9.0% | 0.0% | -26.9% |
| CONTRARIAN | 15 | equal | commodity | 35 | 1 | -4.2% | 0.0% | -26.5% |
| CONTRARIAN | 15 | equal | commodity | 36 | 1 | -9.9% | 0.0% | -32.6% |
| CONTRARIAN | 15 | equal | geographic | 1 | 2 | -4.0% | 50.0% | -4.6% |
| CONTRARIAN | 15 | equal | geographic | 2 | 2 | -3.7% | 50.0% | -3.7% |
| CONTRARIAN | 15 | equal | geographic | 3 | 2 | -2.1% | 0.0% | -4.4% |
| CONTRARIAN | 15 | equal | geographic | 4 | 2 | 4.3% | 100.0% | 0.1% |
| CONTRARIAN | 15 | equal | geographic | 5 | 2 | 4.3% | 100.0% | -1.5% |
| CONTRARIAN | 15 | equal | geographic | 6 | 2 | 10.5% | 100.0% | 3.5% |
| CONTRARIAN | 15 | equal | geographic | 7 | 2 | 12.9% | 100.0% | 2.0% |
| CONTRARIAN | 15 | equal | geographic | 8 | 2 | 14.5% | 100.0% | 4.2% |
| CONTRARIAN | 15 | equal | geographic | 9 | 2 | 9.8% | 50.0% | 3.4% |
| CONTRARIAN | 15 | equal | geographic | 10 | 2 | -1.0% | 50.0% | 0.6% |
| CONTRARIAN | 15 | equal | geographic | 11 | 2 | -0.9% | 50.0% | -4.2% |
| CONTRARIAN | 15 | equal | geographic | 12 | 2 | 2.3% | 50.0% | -4.7% |
| CONTRARIAN | 15 | equal | geographic | 13 | 2 | 5.3% | 50.0% | -4.9% |
| CONTRARIAN | 15 | equal | geographic | 14 | 2 | 7.9% | 50.0% | -6.5% |
| CONTRARIAN | 15 | equal | geographic | 15 | 2 | 8.4% | 50.0% | -10.3% |
| CONTRARIAN | 15 | equal | geographic | 16 | 2 | 6.3% | 50.0% | -11.5% |
| CONTRARIAN | 15 | equal | geographic | 17 | 2 | 1.4% | 50.0% | -16.4% |
| CONTRARIAN | 15 | equal | geographic | 18 | 2 | 5.4% | 50.0% | -19.6% |
| CONTRARIAN | 15 | equal | geographic | 19 | 2 | 8.0% | 50.0% | -21.8% |
| CONTRARIAN | 15 | equal | geographic | 20 | 2 | 9.4% | 50.0% | -20.4% |
| CONTRARIAN | 15 | equal | geographic | 21 | 2 | 13.8% | 50.0% | -18.6% |
| CONTRARIAN | 15 | equal | geographic | 22 | 2 | 16.8% | 50.0% | -19.0% |
| CONTRARIAN | 15 | equal | geographic | 23 | 2 | 15.2% | 100.0% | -24.9% |
| CONTRARIAN | 15 | equal | geographic | 24 | 2 | 20.0% | 100.0% | -22.2% |
| CONTRARIAN | 15 | equal | geographic | 25 | 2 | 24.3% | 100.0% | -22.7% |
| CONTRARIAN | 15 | equal | geographic | 26 | 2 | 21.7% | 100.0% | -22.7% |
| CONTRARIAN | 15 | equal | geographic | 27 | 2 | 19.8% | 100.0% | -25.3% |
| CONTRARIAN | 15 | equal | geographic | 28 | 2 | 23.9% | 100.0% | -18.2% |
| CONTRARIAN | 15 | equal | geographic | 29 | 2 | 24.1% | 100.0% | -22.3% |
| CONTRARIAN | 15 | equal | geographic | 30 | 2 | 17.4% | 100.0% | -26.8% |
| CONTRARIAN | 15 | equal | geographic | 31 | 2 | 23.2% | 100.0% | -26.1% |
| CONTRARIAN | 15 | equal | geographic | 32 | 2 | 18.9% | 100.0% | -27.2% |
| CONTRARIAN | 15 | equal | geographic | 33 | 2 | 21.9% | 100.0% | -22.3% |
| CONTRARIAN | 15 | equal | geographic | 34 | 2 | 25.7% | 100.0% | -14.7% |
| CONTRARIAN | 15 | equal | geographic | 35 | 2 | 23.8% | 100.0% | -11.6% |
| CONTRARIAN | 15 | equal | geographic | 36 | 2 | 20.7% | 100.0% | -10.2% |
| CONTRARIAN | 15 | equal | leveraged_short | 1 | 150 | 503.2% | 42.7% | 502.1% |
| CONTRARIAN | 15 | equal | leveraged_short | 2 | 149 | 1043.3% | 49.0% | 1041.5% |
| CONTRARIAN | 15 | equal | leveraged_short | 3 | 148 | 1019.7% | 50.7% | 1016.7% |
| CONTRARIAN | 15 | equal | leveraged_short | 4 | 147 | 1375.2% | 52.4% | 1371.1% |
| CONTRARIAN | 15 | equal | leveraged_short | 5 | 146 | 1274.8% | 52.7% | 1269.5% |
| CONTRARIAN | 15 | equal | leveraged_short | 6 | 145 | 1056.1% | 53.1% | 1049.8% |
| CONTRARIAN | 15 | equal | leveraged_short | 7 | 144 | 1170.6% | 47.2% | 1163.1% |
| CONTRARIAN | 15 | equal | leveraged_short | 8 | 143 | 1571.3% | 49.0% | 1562.7% |
| CONTRARIAN | 15 | equal | leveraged_short | 9 | 142 | 1577.5% | 48.6% | 1567.8% |
| CONTRARIAN | 15 | equal | leveraged_short | 10 | 141 | 2077.4% | 48.2% | 2066.5% |
| CONTRARIAN | 15 | equal | leveraged_short | 11 | 140 | 3519.3% | 48.6% | 3507.4% |
| CONTRARIAN | 15 | equal | leveraged_short | 12 | 139 | 3245.9% | 50.4% | 3233.1% |
| CONTRARIAN | 15 | equal | leveraged_short | 13 | 138 | 2036.8% | 49.3% | 2023.1% |
| CONTRARIAN | 15 | equal | leveraged_short | 14 | 137 | 1926.5% | 48.2% | 1911.7% |
| CONTRARIAN | 15 | equal | leveraged_short | 15 | 136 | 2092.8% | 47.1% | 2077.1% |
| CONTRARIAN | 15 | equal | leveraged_short | 16 | 135 | 1640.7% | 44.4% | 1624.0% |
| CONTRARIAN | 15 | equal | leveraged_short | 17 | 134 | 1130.4% | 47.0% | 1112.8% |
| CONTRARIAN | 15 | equal | leveraged_short | 18 | 133 | 1337.8% | 48.9% | 1319.5% |
| CONTRARIAN | 15 | equal | leveraged_short | 19 | 132 | 1781.0% | 48.5% | 1761.7% |
| CONTRARIAN | 15 | equal | leveraged_short | 20 | 131 | 1696.1% | 46.6% | 1675.7% |
| CONTRARIAN | 15 | equal | leveraged_short | 21 | 130 | 1276.5% | 46.2% | 1255.5% |
| CONTRARIAN | 15 | equal | leveraged_short | 22 | 129 | 1130.0% | 45.7% | 1108.2% |
| CONTRARIAN | 15 | equal | leveraged_short | 23 | 128 | 913.5% | 43.0% | 890.8% |
| CONTRARIAN | 15 | equal | leveraged_short | 24 | 127 | 905.3% | 45.7% | 881.4% |
| CONTRARIAN | 15 | equal | leveraged_short | 25 | 126 | 952.2% | 46.8% | 927.6% |
| CONTRARIAN | 15 | equal | leveraged_short | 26 | 125 | 978.9% | 47.2% | 953.7% |
| CONTRARIAN | 15 | equal | leveraged_short | 27 | 124 | 948.0% | 48.4% | 921.6% |
| CONTRARIAN | 15 | equal | leveraged_short | 28 | 123 | 934.7% | 49.6% | 907.5% |
| CONTRARIAN | 15 | equal | leveraged_short | 29 | 122 | 905.3% | 50.8% | 877.3% |
| CONTRARIAN | 15 | equal | leveraged_short | 30 | 121 | 801.9% | 49.6% | 772.6% |
| CONTRARIAN | 15 | equal | leveraged_short | 31 | 120 | 676.1% | 48.3% | 645.9% |
| CONTRARIAN | 15 | equal | leveraged_short | 32 | 119 | 655.5% | 51.3% | 624.1% |
| CONTRARIAN | 15 | equal | leveraged_short | 33 | 119 | 639.8% | 50.4% | 607.2% |
| CONTRARIAN | 15 | equal | leveraged_short | 34 | 118 | 650.4% | 50.8% | 617.0% |
| CONTRARIAN | 15 | equal | leveraged_short | 35 | 117 | 647.2% | 48.7% | 612.4% |
| CONTRARIAN | 15 | equal | leveraged_short | 36 | 116 | 675.6% | 52.6% | 639.9% |
| CONTRARIAN | 15 | equal | mixed | 1 | 60 | 247.9% | 65.0% | 246.9% |
| CONTRARIAN | 15 | equal | mixed | 2 | 60 | 281.6% | 55.0% | 278.8% |
| CONTRARIAN | 15 | equal | mixed | 3 | 60 | 296.5% | 58.3% | 293.0% |
| CONTRARIAN | 15 | equal | mixed | 4 | 60 | 323.2% | 53.3% | 318.9% |
| CONTRARIAN | 15 | equal | mixed | 5 | 60 | 303.4% | 55.0% | 298.4% |
| CONTRARIAN | 15 | equal | mixed | 6 | 60 | 478.1% | 48.3% | 472.3% |
| CONTRARIAN | 15 | equal | mixed | 7 | 60 | 622.3% | 48.3% | 616.2% |
| CONTRARIAN | 15 | equal | mixed | 8 | 60 | 666.6% | 58.3% | 659.8% |
| CONTRARIAN | 15 | equal | mixed | 9 | 60 | 730.9% | 55.0% | 723.3% |
| CONTRARIAN | 15 | equal | mixed | 10 | 60 | 715.4% | 58.3% | 707.2% |
| CONTRARIAN | 15 | equal | mixed | 11 | 60 | 702.9% | 55.0% | 693.9% |
| CONTRARIAN | 15 | equal | mixed | 12 | 60 | 644.1% | 53.3% | 634.3% |
| CONTRARIAN | 15 | equal | mixed | 13 | 60 | 637.6% | 55.0% | 626.6% |
| CONTRARIAN | 15 | equal | mixed | 14 | 60 | 645.8% | 53.3% | 634.2% |
| CONTRARIAN | 15 | equal | mixed | 15 | 60 | 612.0% | 51.7% | 599.6% |
| CONTRARIAN | 15 | equal | mixed | 16 | 60 | 643.6% | 46.7% | 630.0% |
| CONTRARIAN | 15 | equal | mixed | 17 | 60 | 696.1% | 51.7% | 680.9% |
| CONTRARIAN | 15 | equal | mixed | 18 | 60 | 811.0% | 51.7% | 794.5% |
| CONTRARIAN | 15 | equal | mixed | 19 | 60 | 788.7% | 55.0% | 771.2% |
| CONTRARIAN | 15 | equal | mixed | 20 | 60 | 802.3% | 53.3% | 784.3% |
| CONTRARIAN | 15 | equal | mixed | 21 | 60 | 836.3% | 53.3% | 816.6% |
| CONTRARIAN | 15 | equal | mixed | 22 | 60 | 870.6% | 56.7% | 849.6% |
| CONTRARIAN | 15 | equal | mixed | 23 | 60 | 930.6% | 58.3% | 908.9% |
| CONTRARIAN | 15 | equal | mixed | 24 | 60 | 867.6% | 65.0% | 845.4% |
| CONTRARIAN | 15 | equal | mixed | 25 | 60 | 858.8% | 60.0% | 835.3% |
| CONTRARIAN | 15 | equal | mixed | 26 | 60 | 877.1% | 58.3% | 852.0% |
| CONTRARIAN | 15 | equal | mixed | 27 | 60 | 860.5% | 56.7% | 835.1% |
| CONTRARIAN | 15 | equal | mixed | 28 | 60 | 848.2% | 60.0% | 821.7% |
| CONTRARIAN | 15 | equal | mixed | 29 | 60 | 792.0% | 58.3% | 764.6% |
| CONTRARIAN | 15 | equal | mixed | 30 | 60 | 741.2% | 60.0% | 713.5% |
| CONTRARIAN | 15 | equal | mixed | 31 | 60 | 771.3% | 66.7% | 742.7% |
| CONTRARIAN | 15 | equal | mixed | 32 | 60 | 829.3% | 68.3% | 799.6% |
| CONTRARIAN | 15 | equal | mixed | 33 | 59 | 828.4% | 66.1% | 797.9% |
| CONTRARIAN | 15 | equal | mixed | 34 | 59 | 818.9% | 66.1% | 786.6% |
| CONTRARIAN | 15 | equal | mixed | 35 | 59 | 840.7% | 64.4% | 808.1% |
| CONTRARIAN | 15 | equal | mixed | 36 | 59 | 874.9% | 62.7% | 840.6% |
| CONTRARIAN | 15 | inverse_vol | bond | 1 | 1 | -1.5% | 0.0% | 0.2% |
| CONTRARIAN | 15 | inverse_vol | bond | 2 | 1 | -1.9% | 0.0% | 2.1% |
| CONTRARIAN | 15 | inverse_vol | bond | 3 | 1 | -0.5% | 0.0% | 10.5% |
| CONTRARIAN | 15 | inverse_vol | bond | 4 | 1 | -0.2% | 0.0% | 20.2% |
| CONTRARIAN | 15 | inverse_vol | bond | 5 | 1 | -1.5% | 0.0% | 9.8% |
| CONTRARIAN | 15 | inverse_vol | bond | 6 | 1 | -4.5% | 0.0% | 7.9% |
| CONTRARIAN | 15 | inverse_vol | bond | 7 | 1 | -1.5% | 0.0% | 11.7% |
| CONTRARIAN | 15 | inverse_vol | bond | 8 | 1 | -0.2% | 0.0% | 8.3% |
| CONTRARIAN | 15 | inverse_vol | bond | 9 | 1 | 1.5% | 100.0% | 5.4% |
| CONTRARIAN | 15 | inverse_vol | bond | 10 | 1 | 1.9% | 100.0% | 4.7% |
| CONTRARIAN | 15 | inverse_vol | bond | 11 | 1 | 1.3% | 100.0% | 5.2% |
| CONTRARIAN | 15 | inverse_vol | bond | 12 | 1 | 3.1% | 100.0% | 16.0% |
| CONTRARIAN | 15 | inverse_vol | bond | 13 | 1 | 2.2% | 100.0% | 10.7% |
| CONTRARIAN | 15 | inverse_vol | bond | 14 | 1 | 3.3% | 100.0% | 10.9% |
| CONTRARIAN | 15 | inverse_vol | bond | 15 | 1 | 4.0% | 100.0% | 9.1% |
| CONTRARIAN | 15 | inverse_vol | bond | 16 | 1 | 5.0% | 100.0% | 7.6% |
| CONTRARIAN | 15 | inverse_vol | bond | 17 | 1 | 6.2% | 100.0% | 9.3% |
| CONTRARIAN | 15 | inverse_vol | bond | 18 | 1 | 7.6% | 100.0% | 9.1% |
| CONTRARIAN | 15 | inverse_vol | bond | 19 | 1 | 7.7% | 100.0% | 6.4% |
| CONTRARIAN | 15 | inverse_vol | bond | 20 | 1 | 1001.2% | 100.0% | 996.1% |
| CONTRARIAN | 15 | inverse_vol | bond | 21 | 1 | 1077.2% | 100.0% | 1072.1% |
| CONTRARIAN | 15 | inverse_vol | bond | 22 | 1 | 1276.9% | 100.0% | 1270.0% |
| CONTRARIAN | 15 | inverse_vol | bond | 23 | 1 | 1315.7% | 100.0% | 1305.7% |
| CONTRARIAN | 15 | inverse_vol | bond | 24 | 1 | 1211.3% | 100.0% | 1201.7% |
| CONTRARIAN | 15 | inverse_vol | bond | 25 | 1 | 1053.2% | 100.0% | 1046.4% |
| CONTRARIAN | 15 | inverse_vol | bond | 26 | 1 | 1002.3% | 100.0% | 990.7% |
| CONTRARIAN | 15 | inverse_vol | bond | 27 | 1 | 1111.4% | 100.0% | 1102.4% |
| CONTRARIAN | 15 | inverse_vol | bond | 28 | 1 | 962.7% | 100.0% | 947.6% |
| CONTRARIAN | 15 | inverse_vol | bond | 29 | 1 | 937.3% | 100.0% | 917.6% |
| CONTRARIAN | 15 | inverse_vol | bond | 30 | 1 | 1001.8% | 100.0% | 980.3% |
| CONTRARIAN | 15 | inverse_vol | bond | 31 | 1 | 1109.9% | 100.0% | 1085.8% |
| CONTRARIAN | 15 | inverse_vol | bond | 32 | 1 | 1233.7% | 100.0% | 1215.4% |
| CONTRARIAN | 15 | inverse_vol | bond | 33 | 1 | 1234.0% | 100.0% | 1209.6% |
| CONTRARIAN | 15 | inverse_vol | bond | 34 | 1 | 1180.4% | 100.0% | 1155.2% |
| CONTRARIAN | 15 | inverse_vol | bond | 35 | 1 | 1276.2% | 100.0% | 1249.5% |
| CONTRARIAN | 15 | inverse_vol | bond | 36 | 1 | 1222.8% | 100.0% | 1193.6% |
| CONTRARIAN | 15 | inverse_vol | commodity | 1 | 1 | -5.1% | 0.0% | -10.7% |
| CONTRARIAN | 15 | inverse_vol | commodity | 2 | 1 | -6.1% | 0.0% | -15.9% |
| CONTRARIAN | 15 | inverse_vol | commodity | 3 | 1 | -14.2% | 0.0% | -25.7% |
| CONTRARIAN | 15 | inverse_vol | commodity | 4 | 1 | -17.7% | 0.0% | -31.4% |
| CONTRARIAN | 15 | inverse_vol | commodity | 5 | 1 | -15.5% | 0.0% | -23.9% |
| CONTRARIAN | 15 | inverse_vol | commodity | 6 | 1 | -9.6% | 0.0% | -23.6% |
| CONTRARIAN | 15 | inverse_vol | commodity | 7 | 1 | -12.6% | 0.0% | -27.3% |
| CONTRARIAN | 15 | inverse_vol | commodity | 8 | 1 | -11.9% | 0.0% | -28.0% |
| CONTRARIAN | 15 | inverse_vol | commodity | 9 | 1 | -13.0% | 0.0% | -31.5% |
| CONTRARIAN | 15 | inverse_vol | commodity | 10 | 1 | -8.3% | 0.0% | -28.9% |
| CONTRARIAN | 15 | inverse_vol | commodity | 11 | 1 | -8.5% | 0.0% | -27.4% |
| CONTRARIAN | 15 | inverse_vol | commodity | 12 | 1 | -8.1% | 0.0% | -30.0% |
| CONTRARIAN | 15 | inverse_vol | commodity | 13 | 1 | -15.8% | 0.0% | -33.7% |
| CONTRARIAN | 15 | inverse_vol | commodity | 14 | 1 | -20.2% | 0.0% | -39.5% |
| CONTRARIAN | 15 | inverse_vol | commodity | 15 | 1 | -19.2% | 0.0% | -40.1% |
| CONTRARIAN | 15 | inverse_vol | commodity | 16 | 1 | -16.5% | 0.0% | -34.6% |
| CONTRARIAN | 15 | inverse_vol | commodity | 17 | 1 | -7.7% | 0.0% | -24.2% |
| CONTRARIAN | 15 | inverse_vol | commodity | 18 | 1 | -11.6% | 0.0% | -34.6% |
| CONTRARIAN | 15 | inverse_vol | commodity | 19 | 1 | -12.1% | 0.0% | -33.2% |
| CONTRARIAN | 15 | inverse_vol | commodity | 20 | 1 | -14.4% | 0.0% | -39.1% |
| CONTRARIAN | 15 | inverse_vol | commodity | 21 | 1 | -13.3% | 0.0% | -37.9% |
| CONTRARIAN | 15 | inverse_vol | commodity | 22 | 1 | -17.6% | 0.0% | -39.0% |
| CONTRARIAN | 15 | inverse_vol | commodity | 23 | 1 | -23.3% | 0.0% | -45.7% |
| CONTRARIAN | 15 | inverse_vol | commodity | 24 | 1 | -23.5% | 0.0% | -37.5% |
| CONTRARIAN | 15 | inverse_vol | commodity | 25 | 1 | -24.0% | 0.0% | -34.1% |
| CONTRARIAN | 15 | inverse_vol | commodity | 26 | 1 | -20.6% | 0.0% | -39.2% |
| CONTRARIAN | 15 | inverse_vol | commodity | 27 | 1 | -25.4% | 0.0% | -43.4% |
| CONTRARIAN | 15 | inverse_vol | commodity | 28 | 1 | -27.1% | 0.0% | -42.5% |
| CONTRARIAN | 15 | inverse_vol | commodity | 29 | 1 | -24.0% | 0.0% | -33.3% |
| CONTRARIAN | 15 | inverse_vol | commodity | 30 | 1 | -16.7% | 0.0% | -24.6% |
| CONTRARIAN | 15 | inverse_vol | commodity | 31 | 1 | -18.3% | 0.0% | -34.2% |
| CONTRARIAN | 15 | inverse_vol | commodity | 32 | 1 | -11.5% | 0.0% | -29.1% |
| CONTRARIAN | 15 | inverse_vol | commodity | 33 | 1 | -17.5% | 0.0% | -35.4% |
| CONTRARIAN | 15 | inverse_vol | commodity | 34 | 1 | -7.9% | 0.0% | -25.8% |
| CONTRARIAN | 15 | inverse_vol | commodity | 35 | 1 | -3.6% | 0.0% | -25.9% |
| CONTRARIAN | 15 | inverse_vol | commodity | 36 | 1 | -8.9% | 0.0% | -31.7% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 1 | 1 | -3.6% | 0.0% | -5.0% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 2 | 1 | -0.9% | 0.0% | 0.1% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 3 | 1 | -3.0% | 0.0% | -0.7% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 4 | 1 | -7.1% | 0.0% | -10.1% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 5 | 1 | -7.3% | 0.0% | -8.9% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 6 | 1 | -8.3% | 0.0% | -12.7% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 7 | 1 | -8.6% | 0.0% | -13.1% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 8 | 1 | -7.2% | 0.0% | -8.9% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 9 | 1 | -9.0% | 0.0% | -11.6% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 10 | 1 | -4.7% | 0.0% | -0.4% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 11 | 1 | -1.7% | 0.0% | 6.0% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 12 | 1 | -7.9% | 0.0% | -7.3% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 13 | 1 | -7.5% | 0.0% | -6.4% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 14 | 1 | -5.9% | 0.0% | -2.7% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 15 | 1 | -2.1% | 0.0% | 6.3% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 16 | 1 | 0.4% | 100.0% | 9.9% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 17 | 1 | -6.4% | 0.0% | -3.6% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 18 | 1 | -7.7% | 0.0% | -6.2% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 19 | 1 | -8.5% | 0.0% | -7.3% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 20 | 1 | -7.8% | 0.0% | -6.5% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 21 | 1 | -11.9% | 0.0% | -14.4% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 22 | 1 | -12.7% | 0.0% | -15.6% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 23 | 1 | -13.3% | 0.0% | -17.1% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 24 | 1 | -13.6% | 0.0% | -15.4% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 25 | 1 | -13.5% | 0.0% | -16.4% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 26 | 1 | -17.3% | 0.0% | -22.2% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 27 | 1 | -17.7% | 0.0% | -25.6% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 28 | 1 | -18.5% | 0.0% | -29.2% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 29 | 1 | -21.1% | 0.0% | -33.3% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 30 | 1 | -22.6% | 0.0% | -36.6% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 31 | 1 | -23.9% | 0.0% | -40.4% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 32 | 1 | -24.0% | 0.0% | -41.4% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 33 | 1 | -25.0% | 0.0% | -45.6% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 34 | 1 | -25.5% | 0.0% | -46.6% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 35 | 1 | -27.3% | 0.0% | -50.7% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 36 | 1 | -28.4% | 0.0% | -54.4% |
| CONTRARIAN | 15 | inverse_vol | geographic | 1 | 7 | -1.2% | 28.6% | -2.5% |
| CONTRARIAN | 15 | inverse_vol | geographic | 2 | 7 | 0.3% | 42.9% | -0.8% |
| CONTRARIAN | 15 | inverse_vol | geographic | 3 | 7 | 0.2% | 57.1% | -1.3% |
| CONTRARIAN | 15 | inverse_vol | geographic | 4 | 7 | 1.2% | 57.1% | -3.3% |
| CONTRARIAN | 15 | inverse_vol | geographic | 5 | 7 | 2.3% | 57.1% | -2.5% |
| CONTRARIAN | 15 | inverse_vol | geographic | 6 | 7 | 5.4% | 85.7% | -1.0% |
| CONTRARIAN | 15 | inverse_vol | geographic | 7 | 7 | 4.0% | 57.1% | 0.4% |
| CONTRARIAN | 15 | inverse_vol | geographic | 8 | 7 | -0.0% | 42.9% | -2.3% |
| CONTRARIAN | 15 | inverse_vol | geographic | 9 | 7 | -1.1% | 42.9% | -1.0% |
| CONTRARIAN | 15 | inverse_vol | geographic | 10 | 7 | -7.6% | 28.6% | -5.2% |
| CONTRARIAN | 15 | inverse_vol | geographic | 11 | 7 | -10.5% | 28.6% | -9.9% |
| CONTRARIAN | 15 | inverse_vol | geographic | 12 | 7 | -8.4% | 28.6% | -11.3% |
| CONTRARIAN | 15 | inverse_vol | geographic | 13 | 7 | -4.4% | 42.9% | -7.1% |
| CONTRARIAN | 15 | inverse_vol | geographic | 14 | 7 | -3.3% | 28.6% | -9.9% |
| CONTRARIAN | 15 | inverse_vol | geographic | 15 | 7 | -6.1% | 28.6% | -13.7% |
| CONTRARIAN | 15 | inverse_vol | geographic | 16 | 7 | -4.4% | 28.6% | -13.2% |
| CONTRARIAN | 15 | inverse_vol | geographic | 17 | 7 | -6.1% | 28.6% | -16.2% |
| CONTRARIAN | 15 | inverse_vol | geographic | 18 | 7 | -5.4% | 42.9% | -20.3% |
| CONTRARIAN | 15 | inverse_vol | geographic | 19 | 7 | -6.2% | 42.9% | -21.8% |
| CONTRARIAN | 15 | inverse_vol | geographic | 20 | 7 | -3.4% | 28.6% | -21.2% |
| CONTRARIAN | 15 | inverse_vol | geographic | 21 | 7 | 1.4% | 57.1% | -20.6% |
| CONTRARIAN | 15 | inverse_vol | geographic | 22 | 7 | 3.5% | 71.4% | -21.9% |
| CONTRARIAN | 15 | inverse_vol | geographic | 23 | 7 | 2.1% | 71.4% | -24.2% |
| CONTRARIAN | 15 | inverse_vol | geographic | 24 | 7 | 3.7% | 71.4% | -24.5% |
| CONTRARIAN | 15 | inverse_vol | geographic | 25 | 7 | 6.3% | 71.4% | -26.2% |
| CONTRARIAN | 15 | inverse_vol | geographic | 26 | 7 | 7.3% | 71.4% | -27.2% |
| CONTRARIAN | 15 | inverse_vol | geographic | 27 | 7 | 8.4% | 71.4% | -28.3% |
| CONTRARIAN | 15 | inverse_vol | geographic | 28 | 7 | 12.2% | 85.7% | -25.3% |
| CONTRARIAN | 15 | inverse_vol | geographic | 29 | 7 | 15.4% | 85.7% | -24.1% |
| CONTRARIAN | 15 | inverse_vol | geographic | 30 | 7 | 18.3% | 85.7% | -23.1% |
| CONTRARIAN | 15 | inverse_vol | geographic | 31 | 7 | 18.4% | 85.7% | -21.9% |
| CONTRARIAN | 15 | inverse_vol | geographic | 32 | 7 | 17.6% | 85.7% | -22.6% |
| CONTRARIAN | 15 | inverse_vol | geographic | 33 | 7 | 18.2% | 85.7% | -21.0% |
| CONTRARIAN | 15 | inverse_vol | geographic | 34 | 7 | 22.6% | 85.7% | -16.7% |
| CONTRARIAN | 15 | inverse_vol | geographic | 35 | 7 | 20.4% | 85.7% | -14.3% |
| CONTRARIAN | 15 | inverse_vol | geographic | 36 | 7 | 18.5% | 85.7% | -18.0% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 1 | 112 | 274.5% | 42.0% | 273.4% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 2 | 111 | 786.0% | 51.4% | 783.8% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 3 | 110 | 712.3% | 46.4% | 708.9% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 4 | 109 | 894.6% | 48.6% | 890.1% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 5 | 108 | 858.1% | 49.1% | 852.5% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 6 | 107 | 666.2% | 47.7% | 659.5% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 7 | 106 | 803.4% | 51.9% | 795.3% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 8 | 105 | 1008.0% | 51.4% | 998.5% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 9 | 104 | 1160.9% | 51.9% | 1150.6% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 10 | 103 | 1380.2% | 50.5% | 1368.4% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 11 | 102 | 2262.3% | 48.0% | 2249.7% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 12 | 101 | 2164.2% | 51.5% | 2150.5% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 13 | 100 | 1217.7% | 50.0% | 1202.8% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 14 | 99 | 1209.4% | 48.5% | 1193.6% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 15 | 98 | 1121.5% | 48.0% | 1104.3% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 16 | 97 | 1007.9% | 50.5% | 990.4% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 17 | 96 | 717.3% | 52.1% | 698.7% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 18 | 95 | 818.2% | 50.5% | 798.5% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 19 | 94 | 1177.8% | 50.0% | 1157.2% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 20 | 93 | 1227.7% | 47.3% | 1206.4% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 21 | 92 | 924.9% | 51.1% | 903.1% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 22 | 91 | 899.2% | 49.5% | 877.0% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 23 | 90 | 715.8% | 47.8% | 693.1% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 24 | 89 | 644.9% | 47.2% | 621.2% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 25 | 88 | 656.9% | 44.3% | 632.3% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 26 | 87 | 724.1% | 43.7% | 699.0% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 27 | 86 | 744.6% | 47.7% | 718.4% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 28 | 85 | 753.3% | 48.2% | 726.2% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 29 | 84 | 805.0% | 53.6% | 776.8% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 30 | 83 | 753.8% | 49.4% | 724.5% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 31 | 82 | 668.8% | 51.2% | 638.5% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 32 | 81 | 665.3% | 51.9% | 633.8% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 33 | 80 | 660.7% | 48.8% | 628.0% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 34 | 79 | 685.2% | 45.6% | 651.5% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 35 | 78 | 634.5% | 47.4% | 599.7% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 36 | 77 | 652.0% | 46.8% | 616.1% |
| CONTRARIAN | 15 | inverse_vol | mixed | 1 | 91 | 88.3% | 61.5% | 87.3% |
| CONTRARIAN | 15 | inverse_vol | mixed | 2 | 91 | 149.5% | 58.2% | 147.3% |
| CONTRARIAN | 15 | inverse_vol | mixed | 3 | 91 | 171.3% | 53.8% | 168.1% |
| CONTRARIAN | 15 | inverse_vol | mixed | 4 | 91 | 198.1% | 60.4% | 194.2% |
| CONTRARIAN | 15 | inverse_vol | mixed | 5 | 91 | 385.0% | 54.9% | 380.1% |
| CONTRARIAN | 15 | inverse_vol | mixed | 6 | 91 | 592.2% | 60.4% | 586.5% |
| CONTRARIAN | 15 | inverse_vol | mixed | 7 | 91 | 680.3% | 53.8% | 673.8% |
| CONTRARIAN | 15 | inverse_vol | mixed | 8 | 91 | 708.6% | 53.8% | 701.4% |
| CONTRARIAN | 15 | inverse_vol | mixed | 9 | 91 | 680.6% | 56.0% | 672.2% |
| CONTRARIAN | 15 | inverse_vol | mixed | 10 | 91 | 610.9% | 52.7% | 601.7% |
| CONTRARIAN | 15 | inverse_vol | mixed | 11 | 91 | 578.9% | 59.3% | 568.7% |
| CONTRARIAN | 15 | inverse_vol | mixed | 12 | 91 | 617.5% | 56.0% | 606.6% |
| CONTRARIAN | 15 | inverse_vol | mixed | 13 | 91 | 587.5% | 54.9% | 575.7% |
| CONTRARIAN | 15 | inverse_vol | mixed | 14 | 91 | 582.7% | 54.9% | 570.1% |
| CONTRARIAN | 15 | inverse_vol | mixed | 15 | 91 | 573.4% | 56.0% | 560.2% |
| CONTRARIAN | 15 | inverse_vol | mixed | 16 | 91 | 611.0% | 53.8% | 596.0% |
| CONTRARIAN | 15 | inverse_vol | mixed | 17 | 91 | 658.1% | 56.0% | 642.2% |
| CONTRARIAN | 15 | inverse_vol | mixed | 18 | 91 | 688.8% | 56.0% | 672.2% |
| CONTRARIAN | 15 | inverse_vol | mixed | 19 | 91 | 700.3% | 58.2% | 682.7% |
| CONTRARIAN | 15 | inverse_vol | mixed | 20 | 91 | 693.3% | 59.3% | 674.4% |
| CONTRARIAN | 15 | inverse_vol | mixed | 21 | 91 | 686.3% | 58.2% | 666.3% |
| CONTRARIAN | 15 | inverse_vol | mixed | 22 | 91 | 699.6% | 59.3% | 678.3% |
| CONTRARIAN | 15 | inverse_vol | mixed | 23 | 91 | 748.8% | 62.6% | 726.3% |
| CONTRARIAN | 15 | inverse_vol | mixed | 24 | 91 | 742.8% | 65.9% | 719.4% |
| CONTRARIAN | 15 | inverse_vol | mixed | 25 | 91 | 807.0% | 68.1% | 782.8% |
| CONTRARIAN | 15 | inverse_vol | mixed | 26 | 91 | 824.9% | 69.2% | 799.6% |
| CONTRARIAN | 15 | inverse_vol | mixed | 27 | 91 | 804.9% | 71.4% | 779.1% |
| CONTRARIAN | 15 | inverse_vol | mixed | 28 | 91 | 726.3% | 65.9% | 699.6% |
| CONTRARIAN | 15 | inverse_vol | mixed | 29 | 91 | 667.7% | 65.9% | 640.4% |
| CONTRARIAN | 15 | inverse_vol | mixed | 30 | 91 | 664.0% | 70.3% | 636.1% |
| CONTRARIAN | 15 | inverse_vol | mixed | 31 | 91 | 684.2% | 69.2% | 655.3% |
| CONTRARIAN | 15 | inverse_vol | mixed | 32 | 91 | 699.2% | 68.1% | 669.0% |
| CONTRARIAN | 15 | inverse_vol | mixed | 33 | 91 | 689.0% | 71.4% | 657.9% |
| CONTRARIAN | 15 | inverse_vol | mixed | 34 | 91 | 703.9% | 69.2% | 671.6% |
| CONTRARIAN | 15 | inverse_vol | mixed | 35 | 91 | 716.5% | 71.4% | 682.8% |
| CONTRARIAN | 15 | inverse_vol | mixed | 36 | 91 | 710.5% | 69.2% | 675.9% |
| DYNAMIC | 5 | equal | commodity | 1 | 13 | 1.0% | 38.5% | -0.5% |
| DYNAMIC | 5 | equal | commodity | 2 | 13 | 0.9% | 38.5% | -1.4% |
| DYNAMIC | 5 | equal | commodity | 3 | 13 | 2.6% | 38.5% | -1.4% |
| DYNAMIC | 5 | equal | commodity | 4 | 13 | 0.9% | 46.2% | -4.6% |
| DYNAMIC | 5 | equal | commodity | 5 | 13 | 206.1% | 46.2% | 199.2% |
| DYNAMIC | 5 | equal | commodity | 6 | 13 | 216.5% | 53.8% | 208.1% |
| DYNAMIC | 5 | equal | commodity | 7 | 13 | 2.0% | 53.8% | -7.1% |
| DYNAMIC | 5 | equal | commodity | 8 | 13 | 212.2% | 61.5% | 203.1% |
| DYNAMIC | 5 | equal | commodity | 9 | 13 | 209.8% | 61.5% | 199.2% |
| DYNAMIC | 5 | equal | commodity | 10 | 13 | 220.8% | 69.2% | 209.6% |
| DYNAMIC | 5 | equal | commodity | 11 | 13 | -0.7% | 61.5% | -12.8% |
| DYNAMIC | 5 | equal | commodity | 12 | 13 | -0.9% | 53.8% | -13.6% |
| DYNAMIC | 5 | equal | commodity | 13 | 13 | -1.8% | 46.2% | -15.6% |
| DYNAMIC | 5 | equal | commodity | 14 | 13 | -3.1% | 38.5% | -17.6% |
| DYNAMIC | 5 | equal | commodity | 15 | 13 | 218.4% | 53.8% | 203.3% |
| DYNAMIC | 5 | equal | commodity | 16 | 13 | 446.3% | 38.5% | 431.6% |
| DYNAMIC | 5 | equal | commodity | 17 | 13 | 452.6% | 38.5% | 436.8% |
| DYNAMIC | 5 | equal | commodity | 18 | 13 | 231.9% | 15.4% | 216.4% |
| DYNAMIC | 5 | equal | commodity | 19 | 13 | -11.0% | 7.7% | -26.2% |
| DYNAMIC | 5 | equal | commodity | 20 | 13 | -12.1% | 7.7% | -27.0% |
| DYNAMIC | 5 | equal | commodity | 21 | 13 | -14.1% | 7.7% | -28.9% |
| DYNAMIC | 5 | equal | commodity | 22 | 13 | -14.9% | 7.7% | -29.8% |
| DYNAMIC | 5 | equal | commodity | 23 | 13 | -16.9% | 7.7% | -32.3% |
| DYNAMIC | 5 | equal | commodity | 24 | 13 | -17.5% | 7.7% | -32.2% |
| DYNAMIC | 5 | equal | commodity | 25 | 13 | -19.5% | 7.7% | -33.3% |
| DYNAMIC | 5 | equal | commodity | 26 | 13 | -20.3% | 7.7% | -32.9% |
| DYNAMIC | 5 | equal | commodity | 27 | 13 | -22.8% | 0.0% | -35.2% |
| DYNAMIC | 5 | equal | commodity | 28 | 13 | -23.8% | 0.0% | -35.2% |
| DYNAMIC | 5 | equal | commodity | 29 | 13 | -24.9% | 0.0% | -36.4% |
| DYNAMIC | 5 | equal | commodity | 30 | 13 | -25.6% | 0.0% | -38.2% |
| DYNAMIC | 5 | equal | commodity | 31 | 13 | -25.9% | 0.0% | -39.4% |
| DYNAMIC | 5 | equal | commodity | 32 | 13 | -27.4% | 0.0% | -42.1% |
| DYNAMIC | 5 | equal | commodity | 33 | 13 | -27.9% | 0.0% | -42.6% |
| DYNAMIC | 5 | equal | commodity | 34 | 13 | -28.4% | 0.0% | -44.4% |
| DYNAMIC | 5 | equal | commodity | 35 | 13 | -29.1% | 0.0% | -46.5% |
| DYNAMIC | 5 | equal | commodity | 36 | 13 | -29.1% | 0.0% | -47.3% |
| DYNAMIC | 5 | equal | equity_global_sector | 1 | 1 | -15.5% | 0.0% | -6.1% |
| DYNAMIC | 5 | equal | equity_global_sector | 2 | 1 | -16.8% | 0.0% | -4.2% |
| DYNAMIC | 5 | equal | equity_global_sector | 3 | 1 | -3.6% | 0.0% | 0.8% |
| DYNAMIC | 5 | equal | equity_global_sector | 4 | 1 | -4.9% | 0.0% | 3.7% |
| DYNAMIC | 5 | equal | equity_global_sector | 5 | 1 | 16.2% | 100.0% | 15.8% |
| DYNAMIC | 5 | equal | equity_global_sector | 6 | 1 | 41.1% | 100.0% | 36.8% |
| DYNAMIC | 5 | equal | equity_global_sector | 7 | 1 | 33.0% | 100.0% | 31.0% |
| DYNAMIC | 5 | equal | equity_global_sector | 8 | 1 | 49.1% | 100.0% | 39.2% |
| DYNAMIC | 5 | equal | equity_global_sector | 9 | 1 | 70.1% | 100.0% | 59.1% |
| DYNAMIC | 5 | equal | equity_global_sector | 10 | 1 | 60.5% | 100.0% | 46.0% |
| DYNAMIC | 5 | equal | equity_global_sector | 11 | 1 | 40.0% | 100.0% | 26.5% |
| DYNAMIC | 5 | equal | equity_global_sector | 12 | 1 | 23.9% | 100.0% | 4.9% |
| DYNAMIC | 5 | equal | equity_global_sector | 13 | 1 | 20.5% | 100.0% | 3.9% |
| DYNAMIC | 5 | equal | equity_global_sector | 14 | 1 | 36.3% | 100.0% | 21.7% |
| DYNAMIC | 5 | equal | equity_global_sector | 15 | 1 | 54.9% | 100.0% | 42.9% |
| DYNAMIC | 5 | equal | equity_global_sector | 16 | 1 | 40.8% | 100.0% | 37.0% |
| DYNAMIC | 5 | equal | equity_global_sector | 17 | 1 | 16.2% | 100.0% | 23.3% |
| DYNAMIC | 5 | equal | equity_global_sector | 18 | 1 | 22.6% | 100.0% | 19.1% |
| DYNAMIC | 5 | equal | equity_global_sector | 19 | 1 | 7.8% | 100.0% | 5.6% |
| DYNAMIC | 5 | equal | equity_global_sector | 20 | 1 | 8.6% | 100.0% | 7.3% |
| DYNAMIC | 5 | equal | equity_global_sector | 21 | 1 | 2.6% | 100.0% | -4.2% |
| DYNAMIC | 5 | equal | equity_global_sector | 22 | 1 | 23.0% | 100.0% | 10.9% |
| DYNAMIC | 5 | equal | equity_global_sector | 23 | 1 | 3.9% | 100.0% | -9.5% |
| DYNAMIC | 5 | equal | equity_global_sector | 24 | 1 | -5.0% | 0.0% | -17.0% |
| DYNAMIC | 5 | equal | equity_global_sector | 25 | 1 | -12.1% | 0.0% | -13.8% |
| DYNAMIC | 5 | equal | equity_global_sector | 26 | 1 | -8.1% | 0.0% | -14.9% |
| DYNAMIC | 5 | equal | equity_global_sector | 27 | 1 | 4.3% | 100.0% | -3.4% |
| DYNAMIC | 5 | equal | equity_global_sector | 28 | 1 | -7.9% | 0.0% | -18.6% |
| DYNAMIC | 5 | equal | equity_global_sector | 29 | 1 | -7.5% | 0.0% | -21.2% |
| DYNAMIC | 5 | equal | equity_global_sector | 30 | 1 | -13.8% | 0.0% | -26.9% |
| DYNAMIC | 5 | equal | equity_global_sector | 31 | 1 | -12.9% | 0.0% | -27.8% |
| DYNAMIC | 5 | equal | equity_global_sector | 32 | 1 | -12.4% | 0.0% | -30.6% |
| DYNAMIC | 5 | equal | equity_global_sector | 33 | 1 | -11.7% | 0.0% | -34.4% |
| DYNAMIC | 5 | equal | equity_global_sector | 34 | 1 | -10.0% | 0.0% | -32.6% |
| DYNAMIC | 5 | equal | equity_global_sector | 35 | 1 | -7.4% | 0.0% | -32.2% |
| DYNAMIC | 5 | equal | equity_global_sector | 36 | 1 | -11.6% | 0.0% | -39.9% |
| DYNAMIC | 5 | equal | geographic | 1 | 2 | -8.3% | 0.0% | -9.2% |
| DYNAMIC | 5 | equal | geographic | 2 | 2 | -5.7% | 0.0% | -3.7% |
| DYNAMIC | 5 | equal | geographic | 3 | 2 | -4.7% | 50.0% | -1.3% |
| DYNAMIC | 5 | equal | geographic | 4 | 2 | -4.2% | 50.0% | -4.4% |
| DYNAMIC | 5 | equal | geographic | 5 | 2 | -4.9% | 50.0% | -9.4% |
| DYNAMIC | 5 | equal | geographic | 6 | 2 | 3.6% | 50.0% | 1.6% |
| DYNAMIC | 5 | equal | geographic | 7 | 2 | 11.5% | 50.0% | 3.7% |
| DYNAMIC | 5 | equal | geographic | 8 | 2 | 8.6% | 50.0% | 2.5% |
| DYNAMIC | 5 | equal | geographic | 9 | 2 | 11.7% | 50.0% | 3.3% |
| DYNAMIC | 5 | equal | geographic | 10 | 2 | 17.8% | 50.0% | 9.6% |
| DYNAMIC | 5 | equal | geographic | 11 | 2 | 12.3% | 50.0% | 4.1% |
| DYNAMIC | 5 | equal | geographic | 12 | 2 | 13.6% | 50.0% | 1.2% |
| DYNAMIC | 5 | equal | geographic | 13 | 2 | 22.5% | 50.0% | 6.4% |
| DYNAMIC | 5 | equal | geographic | 14 | 2 | 25.1% | 50.0% | 9.4% |
| DYNAMIC | 5 | equal | geographic | 15 | 2 | 22.6% | 50.0% | 8.6% |
| DYNAMIC | 5 | equal | geographic | 16 | 2 | 20.2% | 50.0% | 6.7% |
| DYNAMIC | 5 | equal | geographic | 17 | 2 | 17.0% | 50.0% | -2.7% |
| DYNAMIC | 5 | equal | geographic | 18 | 2 | 13.8% | 50.0% | -9.2% |
| DYNAMIC | 5 | equal | geographic | 19 | 2 | 13.1% | 50.0% | -11.7% |
| DYNAMIC | 5 | equal | geographic | 20 | 2 | 18.7% | 50.0% | -9.2% |
| DYNAMIC | 5 | equal | geographic | 21 | 2 | 23.0% | 50.0% | -8.1% |
| DYNAMIC | 5 | equal | geographic | 22 | 2 | 22.4% | 50.0% | -7.8% |
| DYNAMIC | 5 | equal | geographic | 23 | 2 | 17.6% | 50.0% | -16.9% |
| DYNAMIC | 5 | equal | geographic | 24 | 2 | 23.6% | 50.0% | -13.2% |
| DYNAMIC | 5 | equal | geographic | 25 | 2 | 29.4% | 50.0% | -12.3% |
| DYNAMIC | 5 | equal | geographic | 26 | 2 | 28.1% | 50.0% | -12.2% |
| DYNAMIC | 5 | equal | geographic | 27 | 2 | 29.5% | 50.0% | -11.4% |
| DYNAMIC | 5 | equal | geographic | 28 | 2 | 31.0% | 50.0% | -8.6% |
| DYNAMIC | 5 | equal | geographic | 29 | 2 | 22.6% | 50.0% | -20.2% |
| DYNAMIC | 5 | equal | geographic | 30 | 2 | 17.3% | 50.0% | -23.1% |
| DYNAMIC | 5 | equal | geographic | 31 | 2 | 23.6% | 50.0% | -21.2% |
| DYNAMIC | 5 | equal | geographic | 32 | 2 | 21.5% | 50.0% | -23.5% |
| DYNAMIC | 5 | equal | geographic | 33 | 2 | 24.8% | 50.0% | -17.9% |
| DYNAMIC | 5 | equal | geographic | 34 | 2 | 30.9% | 50.0% | -7.0% |
| DYNAMIC | 5 | equal | geographic | 35 | 2 | 32.1% | 50.0% | -11.0% |
| DYNAMIC | 5 | equal | geographic | 36 | 2 | 28.9% | 100.0% | -13.1% |
| DYNAMIC | 5 | equal | leveraged_short | 1 | 174 | 74.3% | 47.1% | 73.2% |
| DYNAMIC | 5 | equal | leveraged_short | 2 | 173 | 115.6% | 49.1% | 113.7% |
| DYNAMIC | 5 | equal | leveraged_short | 3 | 172 | 2062.3% | 47.7% | 2059.4% |
| DYNAMIC | 5 | equal | leveraged_short | 4 | 171 | 871.9% | 43.9% | 868.3% |
| DYNAMIC | 5 | equal | leveraged_short | 5 | 170 | 1161.4% | 44.1% | 1157.1% |
| DYNAMIC | 5 | equal | leveraged_short | 6 | 169 | 456.3% | 44.4% | 450.9% |
| DYNAMIC | 5 | equal | leveraged_short | 7 | 168 | 540.2% | 48.2% | 533.7% |
| DYNAMIC | 5 | equal | leveraged_short | 8 | 167 | 691.7% | 47.9% | 684.1% |
| DYNAMIC | 5 | equal | leveraged_short | 9 | 166 | 592.4% | 53.6% | 583.9% |
| DYNAMIC | 5 | equal | leveraged_short | 10 | 165 | 568.1% | 49.7% | 558.7% |
| DYNAMIC | 5 | equal | leveraged_short | 11 | 164 | 584.9% | 46.3% | 574.6% |
| DYNAMIC | 5 | equal | leveraged_short | 12 | 163 | 452.8% | 49.1% | 441.6% |
| DYNAMIC | 5 | equal | leveraged_short | 13 | 162 | 410.9% | 48.1% | 398.7% |
| DYNAMIC | 5 | equal | leveraged_short | 14 | 161 | 2157.6% | 48.4% | 2144.1% |
| DYNAMIC | 5 | equal | leveraged_short | 15 | 160 | 1632.0% | 45.6% | 1617.2% |
| DYNAMIC | 5 | equal | leveraged_short | 16 | 159 | 1356.2% | 43.4% | 1340.0% |
| DYNAMIC | 5 | equal | leveraged_short | 17 | 158 | 1770.6% | 43.7% | 1753.4% |
| DYNAMIC | 5 | equal | leveraged_short | 18 | 157 | 1923.2% | 44.6% | 1904.9% |
| DYNAMIC | 5 | equal | leveraged_short | 19 | 156 | 2068.4% | 41.7% | 2048.8% |
| DYNAMIC | 5 | equal | leveraged_short | 20 | 155 | 4738.7% | 45.2% | 4718.0% |
| DYNAMIC | 5 | equal | leveraged_short | 21 | 154 | 5702.7% | 46.8% | 5680.9% |
| DYNAMIC | 5 | equal | leveraged_short | 22 | 153 | 5769.7% | 47.7% | 5746.8% |
| DYNAMIC | 5 | equal | leveraged_short | 23 | 152 | 4109.5% | 47.4% | 4085.7% |
| DYNAMIC | 5 | equal | leveraged_short | 24 | 151 | 3955.6% | 47.7% | 3930.7% |
| DYNAMIC | 5 | equal | leveraged_short | 25 | 150 | 1243.4% | 49.3% | 1217.6% |
| DYNAMIC | 5 | equal | leveraged_short | 26 | 149 | 1188.6% | 48.3% | 1161.7% |
| DYNAMIC | 5 | equal | leveraged_short | 27 | 148 | 3580.0% | 50.7% | 3552.2% |
| DYNAMIC | 5 | equal | leveraged_short | 28 | 147 | 2574.2% | 50.3% | 2545.4% |
| DYNAMIC | 5 | equal | leveraged_short | 29 | 146 | 1094.4% | 52.1% | 1064.6% |
| DYNAMIC | 5 | equal | leveraged_short | 30 | 145 | 640.5% | 47.6% | 609.4% |
| DYNAMIC | 5 | equal | leveraged_short | 31 | 144 | 643.6% | 48.6% | 611.4% |
| DYNAMIC | 5 | equal | leveraged_short | 32 | 143 | 902.4% | 49.0% | 869.1% |
| DYNAMIC | 5 | equal | leveraged_short | 33 | 142 | 497.2% | 50.0% | 462.7% |
| DYNAMIC | 5 | equal | leveraged_short | 34 | 141 | 455.3% | 46.1% | 419.9% |
| DYNAMIC | 5 | equal | leveraged_short | 35 | 140 | 475.8% | 50.7% | 439.6% |
| DYNAMIC | 5 | equal | leveraged_short | 36 | 139 | 599.4% | 51.8% | 562.2% |
| DYNAMIC | 5 | equal | mixed | 1 | 20 | 143.7% | 40.0% | 142.4% |
| DYNAMIC | 5 | equal | mixed | 2 | 20 | -0.7% | 55.0% | -5.3% |
| DYNAMIC | 5 | equal | mixed | 3 | 20 | -1.3% | 50.0% | -7.1% |
| DYNAMIC | 5 | equal | mixed | 4 | 20 | 110.2% | 45.0% | 102.1% |
| DYNAMIC | 5 | equal | mixed | 5 | 20 | 109.8% | 55.0% | 99.6% |
| DYNAMIC | 5 | equal | mixed | 6 | 20 | -1.2% | 35.0% | -11.9% |
| DYNAMIC | 5 | equal | mixed | 7 | 20 | 0.7% | 35.0% | -10.1% |
| DYNAMIC | 5 | equal | mixed | 8 | 20 | 1.4% | 45.0% | -8.8% |
| DYNAMIC | 5 | equal | mixed | 9 | 20 | 0.5% | 35.0% | -11.0% |
| DYNAMIC | 5 | equal | mixed | 10 | 20 | 146.5% | 45.0% | 133.3% |
| DYNAMIC | 5 | equal | mixed | 11 | 20 | 3.8% | 45.0% | -10.7% |
| DYNAMIC | 5 | equal | mixed | 12 | 20 | 170.6% | 45.0% | 153.8% |
| DYNAMIC | 5 | equal | mixed | 13 | 20 | 164.4% | 40.0% | 147.5% |
| DYNAMIC | 5 | equal | mixed | 14 | 20 | 3.1% | 35.0% | -12.9% |
| DYNAMIC | 5 | equal | mixed | 15 | 20 | -1.9% | 35.0% | -17.7% |
| DYNAMIC | 5 | equal | mixed | 16 | 20 | -3.3% | 35.0% | -19.5% |
| DYNAMIC | 5 | equal | mixed | 17 | 20 | -5.1% | 30.0% | -23.1% |
| DYNAMIC | 5 | equal | mixed | 18 | 20 | -5.6% | 30.0% | -24.0% |
| DYNAMIC | 5 | equal | mixed | 19 | 20 | -4.5% | 35.0% | -24.2% |
| DYNAMIC | 5 | equal | mixed | 20 | 20 | -2.4% | 35.0% | -22.2% |
| DYNAMIC | 5 | equal | mixed | 21 | 20 | -0.0% | 35.0% | -19.3% |
| DYNAMIC | 5 | equal | mixed | 22 | 20 | 0.8% | 30.0% | -19.2% |
| DYNAMIC | 5 | equal | mixed | 23 | 20 | 2.3% | 30.0% | -18.3% |
| DYNAMIC | 5 | equal | mixed | 24 | 20 | 1.6% | 30.0% | -19.1% |
| DYNAMIC | 5 | equal | mixed | 25 | 20 | 0.4% | 35.0% | -23.4% |
| DYNAMIC | 5 | equal | mixed | 26 | 20 | 0.2% | 25.0% | -23.9% |
| DYNAMIC | 5 | equal | mixed | 27 | 20 | 3.5% | 25.0% | -22.7% |
| DYNAMIC | 5 | equal | mixed | 28 | 20 | 166.2% | 30.0% | 139.0% |
| DYNAMIC | 5 | equal | mixed | 29 | 20 | 1.9% | 25.0% | -25.4% |
| DYNAMIC | 5 | equal | mixed | 30 | 20 | -0.6% | 30.0% | -25.9% |
| DYNAMIC | 5 | equal | mixed | 31 | 20 | 0.3% | 30.0% | -25.2% |
| DYNAMIC | 5 | equal | mixed | 32 | 20 | 171.7% | 35.0% | 144.4% |
| DYNAMIC | 5 | equal | mixed | 33 | 20 | 3.1% | 30.0% | -24.8% |
| DYNAMIC | 5 | equal | mixed | 34 | 20 | 4.1% | 30.0% | -26.1% |
| DYNAMIC | 5 | equal | mixed | 35 | 20 | 5.9% | 25.0% | -26.1% |
| DYNAMIC | 5 | equal | mixed | 36 | 20 | 1.8% | 30.0% | -31.4% |
| DYNAMIC | 5 | equal | thematic | 1 | 3 | 2.8% | 66.7% | -0.5% |
| DYNAMIC | 5 | equal | thematic | 2 | 3 | 7.8% | 100.0% | 2.2% |
| DYNAMIC | 5 | equal | thematic | 3 | 3 | 5.3% | 100.0% | -3.1% |
| DYNAMIC | 5 | equal | thematic | 4 | 3 | 2.9% | 66.7% | -7.5% |
| DYNAMIC | 5 | equal | thematic | 5 | 3 | 8.8% | 100.0% | -4.0% |
| DYNAMIC | 5 | equal | thematic | 6 | 3 | 8.6% | 100.0% | -5.9% |
| DYNAMIC | 5 | equal | thematic | 7 | 3 | 11.4% | 100.0% | -2.8% |
| DYNAMIC | 5 | equal | thematic | 8 | 3 | 14.7% | 100.0% | -0.1% |
| DYNAMIC | 5 | equal | thematic | 9 | 3 | 21.8% | 100.0% | 4.9% |
| DYNAMIC | 5 | equal | thematic | 10 | 3 | 20.1% | 100.0% | 4.4% |
| DYNAMIC | 5 | equal | thematic | 11 | 3 | 15.1% | 66.7% | -2.4% |
| DYNAMIC | 5 | equal | thematic | 12 | 3 | 9.4% | 33.3% | -4.2% |
| DYNAMIC | 5 | equal | thematic | 13 | 3 | 10.1% | 66.7% | -4.6% |
| DYNAMIC | 5 | equal | thematic | 14 | 3 | -1.4% | 66.7% | -12.0% |
| DYNAMIC | 5 | equal | thematic | 15 | 3 | -11.1% | 0.0% | -17.6% |
| DYNAMIC | 5 | equal | thematic | 16 | 3 | -17.1% | 33.3% | -21.8% |
| DYNAMIC | 5 | equal | thematic | 17 | 3 | -21.6% | 0.0% | -22.5% |
| DYNAMIC | 5 | equal | thematic | 18 | 3 | -20.8% | 0.0% | -22.7% |
| DYNAMIC | 5 | equal | thematic | 19 | 3 | -26.4% | 0.0% | -20.9% |
| DYNAMIC | 5 | equal | thematic | 20 | 3 | -26.9% | 0.0% | -22.5% |
| DYNAMIC | 5 | equal | thematic | 21 | 3 | -28.1% | 0.0% | -26.6% |
| DYNAMIC | 5 | equal | thematic | 22 | 3 | -32.8% | 0.0% | -29.2% |
| DYNAMIC | 5 | equal | thematic | 23 | 3 | -32.3% | 0.0% | -31.4% |
| DYNAMIC | 5 | equal | thematic | 24 | 3 | -30.8% | 0.0% | -34.0% |
| DYNAMIC | 5 | equal | thematic | 25 | 3 | -32.5% | 0.0% | -34.0% |
| DYNAMIC | 5 | equal | thematic | 26 | 3 | -31.7% | 0.0% | -37.3% |
| DYNAMIC | 5 | equal | thematic | 27 | 3 | -31.3% | 0.0% | -35.9% |
| DYNAMIC | 5 | equal | thematic | 28 | 3 | -26.1% | 0.0% | -33.5% |
| DYNAMIC | 5 | equal | thematic | 29 | 3 | -23.9% | 0.0% | -35.2% |
| DYNAMIC | 5 | equal | thematic | 30 | 3 | -22.1% | 0.0% | -33.2% |
| DYNAMIC | 5 | equal | thematic | 31 | 3 | -25.0% | 0.0% | -35.6% |
| DYNAMIC | 5 | equal | thematic | 32 | 3 | -27.2% | 0.0% | -36.7% |
| DYNAMIC | 5 | equal | thematic | 33 | 3 | -27.4% | 0.0% | -37.9% |
| DYNAMIC | 5 | equal | thematic | 34 | 3 | -23.1% | 0.0% | -36.7% |
| DYNAMIC | 5 | equal | thematic | 35 | 3 | -21.6% | 0.0% | -36.2% |
| DYNAMIC | 5 | equal | thematic | 36 | 3 | -17.1% | 0.0% | -36.8% |
| DYNAMIC | 5 | inverse_vol | commodity | 1 | 14 | 0.4% | 35.7% | -0.8% |
| DYNAMIC | 5 | inverse_vol | commodity | 2 | 14 | 0.5% | 42.9% | -2.6% |
| DYNAMIC | 5 | inverse_vol | commodity | 3 | 14 | 0.5% | 42.9% | -3.2% |
| DYNAMIC | 5 | inverse_vol | commodity | 4 | 14 | 0.6% | 42.9% | -4.7% |
| DYNAMIC | 5 | inverse_vol | commodity | 5 | 14 | 0.5% | 50.0% | -5.0% |
| DYNAMIC | 5 | inverse_vol | commodity | 6 | 14 | 95.8% | 57.1% | 89.9% |
| DYNAMIC | 5 | inverse_vol | commodity | 7 | 14 | 1.7% | 57.1% | -5.7% |
| DYNAMIC | 5 | inverse_vol | commodity | 8 | 14 | -2.0% | 42.9% | -8.1% |
| DYNAMIC | 5 | inverse_vol | commodity | 9 | 14 | -0.4% | 57.1% | -7.8% |
| DYNAMIC | 5 | inverse_vol | commodity | 10 | 14 | -1.2% | 57.1% | -8.9% |
| DYNAMIC | 5 | inverse_vol | commodity | 11 | 14 | -1.5% | 57.1% | -9.4% |
| DYNAMIC | 5 | inverse_vol | commodity | 12 | 14 | -0.1% | 57.1% | -8.9% |
| DYNAMIC | 5 | inverse_vol | commodity | 13 | 14 | -0.7% | 57.1% | -10.1% |
| DYNAMIC | 5 | inverse_vol | commodity | 14 | 14 | -2.4% | 50.0% | -11.2% |
| DYNAMIC | 5 | inverse_vol | commodity | 15 | 14 | -2.5% | 57.1% | -13.4% |
| DYNAMIC | 5 | inverse_vol | commodity | 16 | 14 | 97.0% | 57.1% | 86.2% |
| DYNAMIC | 5 | inverse_vol | commodity | 17 | 14 | 92.6% | 57.1% | 80.4% |
| DYNAMIC | 5 | inverse_vol | commodity | 18 | 14 | 97.6% | 57.1% | 85.5% |
| DYNAMIC | 5 | inverse_vol | commodity | 19 | 14 | -10.4% | 35.7% | -21.8% |
| DYNAMIC | 5 | inverse_vol | commodity | 20 | 14 | -11.5% | 28.6% | -22.9% |
| DYNAMIC | 5 | inverse_vol | commodity | 21 | 14 | -12.4% | 28.6% | -24.2% |
| DYNAMIC | 5 | inverse_vol | commodity | 22 | 14 | -12.1% | 14.3% | -23.7% |
| DYNAMIC | 5 | inverse_vol | commodity | 23 | 14 | -15.0% | 14.3% | -27.4% |
| DYNAMIC | 5 | inverse_vol | commodity | 24 | 14 | -16.4% | 7.1% | -28.4% |
| DYNAMIC | 5 | inverse_vol | commodity | 25 | 14 | -17.7% | 14.3% | -29.3% |
| DYNAMIC | 5 | inverse_vol | commodity | 26 | 14 | -18.1% | 14.3% | -29.9% |
| DYNAMIC | 5 | inverse_vol | commodity | 27 | 14 | -19.7% | 7.1% | -31.7% |
| DYNAMIC | 5 | inverse_vol | commodity | 28 | 14 | -20.7% | 7.1% | -32.2% |
| DYNAMIC | 5 | inverse_vol | commodity | 29 | 14 | -21.2% | 7.1% | -33.3% |
| DYNAMIC | 5 | inverse_vol | commodity | 30 | 14 | -23.4% | 7.1% | -36.8% |
| DYNAMIC | 5 | inverse_vol | commodity | 31 | 14 | -23.4% | 14.3% | -38.7% |
| DYNAMIC | 5 | inverse_vol | commodity | 32 | 14 | -25.8% | 0.0% | -42.4% |
| DYNAMIC | 5 | inverse_vol | commodity | 33 | 14 | -25.3% | 7.1% | -42.5% |
| DYNAMIC | 5 | inverse_vol | commodity | 34 | 14 | -24.8% | 7.1% | -42.8% |
| DYNAMIC | 5 | inverse_vol | commodity | 35 | 14 | -24.9% | 7.1% | -44.7% |
| DYNAMIC | 5 | inverse_vol | commodity | 36 | 14 | -24.5% | 14.3% | -45.5% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 1 | 4 | -4.2% | 25.0% | -2.2% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 2 | 4 | -7.0% | 25.0% | -4.0% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 3 | 4 | -4.9% | 25.0% | -4.9% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 4 | 4 | -10.0% | 25.0% | -13.7% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 5 | 4 | -8.1% | 25.0% | -16.5% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 6 | 4 | -6.3% | 50.0% | -16.0% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 7 | 4 | -6.8% | 50.0% | -15.6% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 8 | 4 | -3.6% | 75.0% | -17.5% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 9 | 4 | -1.6% | 50.0% | -18.2% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 10 | 4 | -0.7% | 50.0% | -19.0% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 11 | 4 | -5.5% | 50.0% | -25.0% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 12 | 4 | -6.7% | 50.0% | -29.2% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 13 | 4 | -11.0% | 50.0% | -33.1% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 14 | 4 | -12.1% | 50.0% | -32.3% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 15 | 4 | -9.8% | 50.0% | -31.4% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 16 | 4 | -13.7% | 25.0% | -32.1% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 17 | 4 | -17.4% | 25.0% | -36.3% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 18 | 4 | -17.9% | 25.0% | -38.4% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 19 | 4 | -20.8% | 0.0% | -40.0% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 20 | 4 | -22.7% | 0.0% | -44.6% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 21 | 4 | -20.0% | 0.0% | -38.7% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 22 | 4 | -19.0% | 0.0% | -41.7% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 23 | 4 | -19.8% | 0.0% | -40.5% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 24 | 4 | -23.4% | 0.0% | -45.3% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 25 | 4 | -23.4% | 0.0% | -42.3% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 26 | 4 | -21.9% | 0.0% | -37.9% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 27 | 4 | -19.9% | 0.0% | -36.3% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 28 | 4 | -21.8% | 0.0% | -44.2% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 29 | 4 | -22.7% | 0.0% | -43.2% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 30 | 4 | -24.2% | 0.0% | -46.4% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 31 | 4 | -22.2% | 0.0% | -42.8% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 32 | 4 | -20.8% | 0.0% | -42.1% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 33 | 4 | -17.7% | 25.0% | -42.2% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 34 | 4 | -18.2% | 50.0% | -44.5% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 35 | 4 | -18.1% | 50.0% | -46.3% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 36 | 4 | -18.7% | 50.0% | -50.0% |
| DYNAMIC | 5 | inverse_vol | geographic | 1 | 10 | -1.4% | 40.0% | -2.7% |
| DYNAMIC | 5 | inverse_vol | geographic | 2 | 10 | 1.1% | 40.0% | -1.1% |
| DYNAMIC | 5 | inverse_vol | geographic | 3 | 10 | 1.3% | 60.0% | -1.8% |
| DYNAMIC | 5 | inverse_vol | geographic | 4 | 10 | 2.1% | 70.0% | -2.8% |
| DYNAMIC | 5 | inverse_vol | geographic | 5 | 10 | 1232.7% | 70.0% | 1226.8% |
| DYNAMIC | 5 | inverse_vol | geographic | 6 | 10 | 5.5% | 60.0% | -1.8% |
| DYNAMIC | 5 | inverse_vol | geographic | 7 | 10 | 5.2% | 70.0% | -1.8% |
| DYNAMIC | 5 | inverse_vol | geographic | 8 | 10 | 1.7% | 60.0% | -5.8% |
| DYNAMIC | 5 | inverse_vol | geographic | 9 | 10 | 5.4% | 50.0% | -4.4% |
| DYNAMIC | 5 | inverse_vol | geographic | 10 | 10 | 8.1% | 60.0% | -4.1% |
| DYNAMIC | 5 | inverse_vol | geographic | 11 | 10 | 8.9% | 60.0% | -4.6% |
| DYNAMIC | 5 | inverse_vol | geographic | 12 | 10 | 7.0% | 50.0% | -7.7% |
| DYNAMIC | 5 | inverse_vol | geographic | 13 | 10 | 5.7% | 40.0% | -9.9% |
| DYNAMIC | 5 | inverse_vol | geographic | 14 | 10 | 6.3% | 50.0% | -9.6% |
| DYNAMIC | 5 | inverse_vol | geographic | 15 | 10 | 1334.9% | 50.0% | 1319.1% |
| DYNAMIC | 5 | inverse_vol | geographic | 16 | 10 | 1321.9% | 50.0% | 1304.0% |
| DYNAMIC | 5 | inverse_vol | geographic | 17 | 10 | 1390.9% | 50.0% | 1370.6% |
| DYNAMIC | 5 | inverse_vol | geographic | 18 | 10 | 6.6% | 60.0% | -15.7% |
| DYNAMIC | 5 | inverse_vol | geographic | 19 | 10 | 4.2% | 60.0% | -17.5% |
| DYNAMIC | 5 | inverse_vol | geographic | 20 | 10 | 6.0% | 50.0% | -15.5% |
| DYNAMIC | 5 | inverse_vol | geographic | 21 | 10 | 11.5% | 50.0% | -13.2% |
| DYNAMIC | 5 | inverse_vol | geographic | 22 | 10 | 12.4% | 60.0% | -13.8% |
| DYNAMIC | 5 | inverse_vol | geographic | 23 | 10 | 13.0% | 60.0% | -16.4% |
| DYNAMIC | 5 | inverse_vol | geographic | 24 | 10 | 18.9% | 70.0% | -12.8% |
| DYNAMIC | 5 | inverse_vol | geographic | 25 | 10 | 21.6% | 70.0% | -13.1% |
| DYNAMIC | 5 | inverse_vol | geographic | 26 | 10 | 18.0% | 70.0% | -15.2% |
| DYNAMIC | 5 | inverse_vol | geographic | 27 | 10 | 22.9% | 80.0% | -12.7% |
| DYNAMIC | 5 | inverse_vol | geographic | 28 | 10 | 23.0% | 70.0% | -12.0% |
| DYNAMIC | 5 | inverse_vol | geographic | 29 | 10 | 21.0% | 60.0% | -15.7% |
| DYNAMIC | 5 | inverse_vol | geographic | 30 | 10 | 23.8% | 60.0% | -14.2% |
| DYNAMIC | 5 | inverse_vol | geographic | 31 | 10 | 27.6% | 60.0% | -10.3% |
| DYNAMIC | 5 | inverse_vol | geographic | 32 | 10 | 29.4% | 70.0% | -11.5% |
| DYNAMIC | 5 | inverse_vol | geographic | 33 | 10 | 30.0% | 70.0% | -7.8% |
| DYNAMIC | 5 | inverse_vol | geographic | 34 | 10 | 32.4% | 70.0% | -5.9% |
| DYNAMIC | 5 | inverse_vol | geographic | 35 | 10 | 28.8% | 70.0% | -8.3% |
| DYNAMIC | 5 | inverse_vol | geographic | 36 | 10 | 25.3% | 70.0% | -12.2% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 1 | 140 | 1.3% | 48.6% | 0.5% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 2 | 139 | 37.2% | 47.5% | 35.5% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 3 | 138 | 1907.9% | 50.0% | 1905.1% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 4 | 137 | 869.4% | 45.3% | 866.2% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 5 | 136 | 1133.3% | 44.9% | 1129.1% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 6 | 135 | 445.9% | 45.2% | 440.7% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 7 | 134 | 546.7% | 49.3% | 540.7% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 8 | 133 | 1018.0% | 45.9% | 1010.5% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 9 | 132 | 786.4% | 53.0% | 778.2% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 10 | 131 | 809.1% | 48.1% | 800.0% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 11 | 130 | 882.8% | 50.8% | 872.6% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 12 | 129 | 642.8% | 49.6% | 631.8% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 13 | 128 | 609.9% | 51.6% | 597.7% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 14 | 127 | 2221.2% | 48.0% | 2207.8% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 15 | 126 | 1731.8% | 47.6% | 1716.9% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 16 | 125 | 1505.1% | 47.2% | 1488.8% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 17 | 124 | 1871.9% | 46.0% | 1854.6% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 18 | 123 | 1896.6% | 44.7% | 1878.1% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 19 | 122 | 2087.2% | 44.3% | 2067.0% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 20 | 121 | 4622.5% | 49.6% | 4600.7% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 21 | 120 | 5495.6% | 50.0% | 5472.6% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 22 | 119 | 5600.4% | 50.4% | 5576.2% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 23 | 118 | 4032.2% | 50.8% | 4007.4% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 24 | 117 | 3920.3% | 50.4% | 3894.2% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 25 | 116 | 1286.3% | 53.4% | 1259.2% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 26 | 115 | 1228.5% | 52.2% | 1200.3% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 27 | 114 | 3562.6% | 51.8% | 3533.6% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 28 | 113 | 2641.6% | 51.3% | 2611.9% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 29 | 112 | 1167.2% | 51.8% | 1136.6% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 30 | 111 | 888.2% | 51.4% | 856.4% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 31 | 110 | 824.9% | 48.2% | 792.2% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 32 | 109 | 1116.4% | 47.7% | 1082.4% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 33 | 108 | 703.2% | 48.1% | 667.9% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 34 | 107 | 679.3% | 46.7% | 642.8% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 35 | 106 | 751.3% | 50.0% | 713.8% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 36 | 105 | 961.7% | 53.3% | 923.4% |
| DYNAMIC | 5 | inverse_vol | mixed | 1 | 42 | 131.9% | 47.6% | 129.8% |
| DYNAMIC | 5 | inverse_vol | mixed | 2 | 42 | 0.3% | 50.0% | -3.3% |
| DYNAMIC | 5 | inverse_vol | mixed | 3 | 42 | 0.6% | 45.2% | -3.7% |
| DYNAMIC | 5 | inverse_vol | mixed | 4 | 42 | 2.8% | 52.4% | -3.6% |
| DYNAMIC | 5 | inverse_vol | mixed | 5 | 42 | 2.2% | 50.0% | -5.1% |
| DYNAMIC | 5 | inverse_vol | mixed | 6 | 42 | 2.1% | 47.6% | -6.2% |
| DYNAMIC | 5 | inverse_vol | mixed | 7 | 42 | 2.9% | 47.6% | -7.2% |
| DYNAMIC | 5 | inverse_vol | mixed | 8 | 42 | 4.1% | 40.5% | -6.0% |
| DYNAMIC | 5 | inverse_vol | mixed | 9 | 42 | 4.8% | 54.8% | -6.1% |
| DYNAMIC | 5 | inverse_vol | mixed | 10 | 42 | 138.5% | 52.4% | 126.7% |
| DYNAMIC | 5 | inverse_vol | mixed | 11 | 42 | 5.8% | 52.4% | -6.7% |
| DYNAMIC | 5 | inverse_vol | mixed | 12 | 42 | 158.7% | 52.4% | 144.7% |
| DYNAMIC | 5 | inverse_vol | mixed | 13 | 42 | 152.6% | 52.4% | 137.8% |
| DYNAMIC | 5 | inverse_vol | mixed | 14 | 42 | 5.6% | 45.2% | -10.4% |
| DYNAMIC | 5 | inverse_vol | mixed | 15 | 42 | 4.0% | 45.2% | -11.4% |
| DYNAMIC | 5 | inverse_vol | mixed | 16 | 42 | 2.5% | 35.7% | -13.6% |
| DYNAMIC | 5 | inverse_vol | mixed | 17 | 42 | 1.2% | 40.5% | -16.2% |
| DYNAMIC | 5 | inverse_vol | mixed | 18 | 42 | 1.4% | 35.7% | -16.1% |
| DYNAMIC | 5 | inverse_vol | mixed | 19 | 42 | 0.8% | 31.0% | -17.6% |
| DYNAMIC | 5 | inverse_vol | mixed | 20 | 42 | 2.8% | 35.7% | -15.3% |
| DYNAMIC | 5 | inverse_vol | mixed | 21 | 42 | 19.9% | 35.7% | 1.8% |
| DYNAMIC | 5 | inverse_vol | mixed | 22 | 42 | 19.4% | 33.3% | 0.5% |
| DYNAMIC | 5 | inverse_vol | mixed | 23 | 42 | 19.7% | 35.7% | -0.3% |
| DYNAMIC | 5 | inverse_vol | mixed | 24 | 42 | 20.1% | 35.7% | 0.3% |
| DYNAMIC | 5 | inverse_vol | mixed | 25 | 42 | 17.5% | 35.7% | -3.5% |
| DYNAMIC | 5 | inverse_vol | mixed | 26 | 42 | 21.1% | 35.7% | -1.3% |
| DYNAMIC | 5 | inverse_vol | mixed | 27 | 42 | 41.4% | 38.1% | 18.1% |
| DYNAMIC | 5 | inverse_vol | mixed | 28 | 42 | 188.2% | 42.9% | 163.3% |
| DYNAMIC | 5 | inverse_vol | mixed | 29 | 42 | 39.0% | 42.9% | 13.1% |
| DYNAMIC | 5 | inverse_vol | mixed | 30 | 42 | 38.1% | 42.9% | 12.2% |
| DYNAMIC | 5 | inverse_vol | mixed | 31 | 42 | 39.0% | 40.5% | 11.5% |
| DYNAMIC | 5 | inverse_vol | mixed | 32 | 42 | 193.1% | 42.9% | 165.2% |
| DYNAMIC | 5 | inverse_vol | mixed | 33 | 42 | 32.7% | 45.2% | 3.7% |
| DYNAMIC | 5 | inverse_vol | mixed | 34 | 42 | 29.1% | 47.6% | -0.6% |
| DYNAMIC | 5 | inverse_vol | mixed | 35 | 42 | 29.4% | 45.2% | -1.8% |
| DYNAMIC | 5 | inverse_vol | mixed | 36 | 42 | 28.3% | 47.6% | -4.0% |
| DYNAMIC | 5 | inverse_vol | thematic | 1 | 3 | 1.4% | 33.3% | -1.8% |
| DYNAMIC | 5 | inverse_vol | thematic | 2 | 3 | 3.8% | 66.7% | -1.8% |
| DYNAMIC | 5 | inverse_vol | thematic | 3 | 3 | 0.3% | 33.3% | -8.1% |
| DYNAMIC | 5 | inverse_vol | thematic | 4 | 3 | -1.1% | 66.7% | -11.6% |
| DYNAMIC | 5 | inverse_vol | thematic | 5 | 3 | 2.2% | 100.0% | -10.6% |
| DYNAMIC | 5 | inverse_vol | thematic | 6 | 3 | 1.4% | 33.3% | -13.1% |
| DYNAMIC | 5 | inverse_vol | thematic | 7 | 3 | 3.5% | 100.0% | -10.7% |
| DYNAMIC | 5 | inverse_vol | thematic | 8 | 3 | 6.4% | 66.7% | -8.5% |
| DYNAMIC | 5 | inverse_vol | thematic | 9 | 3 | 10.2% | 100.0% | -6.6% |
| DYNAMIC | 5 | inverse_vol | thematic | 10 | 3 | 7.6% | 100.0% | -8.0% |
| DYNAMIC | 5 | inverse_vol | thematic | 11 | 3 | 2.3% | 66.7% | -15.2% |
| DYNAMIC | 5 | inverse_vol | thematic | 12 | 3 | -1.8% | 33.3% | -15.4% |
| DYNAMIC | 5 | inverse_vol | thematic | 13 | 3 | -2.8% | 33.3% | -17.5% |
| DYNAMIC | 5 | inverse_vol | thematic | 14 | 3 | -10.4% | 0.0% | -21.0% |
| DYNAMIC | 5 | inverse_vol | thematic | 15 | 3 | -16.6% | 0.0% | -23.1% |
| DYNAMIC | 5 | inverse_vol | thematic | 16 | 3 | -21.0% | 0.0% | -25.6% |
| DYNAMIC | 5 | inverse_vol | thematic | 17 | 3 | -21.8% | 0.0% | -22.7% |
| DYNAMIC | 5 | inverse_vol | thematic | 18 | 3 | -20.5% | 0.0% | -22.4% |
| DYNAMIC | 5 | inverse_vol | thematic | 19 | 3 | -24.5% | 0.0% | -19.0% |
| DYNAMIC | 5 | inverse_vol | thematic | 20 | 3 | -25.7% | 0.0% | -21.3% |
| DYNAMIC | 5 | inverse_vol | thematic | 21 | 3 | -26.9% | 0.0% | -25.4% |
| DYNAMIC | 5 | inverse_vol | thematic | 22 | 3 | -30.3% | 0.0% | -26.6% |
| DYNAMIC | 5 | inverse_vol | thematic | 23 | 3 | -30.3% | 0.0% | -29.4% |
| DYNAMIC | 5 | inverse_vol | thematic | 24 | 3 | -29.2% | 0.0% | -32.3% |
| DYNAMIC | 5 | inverse_vol | thematic | 25 | 3 | -30.7% | 0.0% | -32.2% |
| DYNAMIC | 5 | inverse_vol | thematic | 26 | 3 | -30.6% | 0.0% | -36.3% |
| DYNAMIC | 5 | inverse_vol | thematic | 27 | 3 | -30.3% | 0.0% | -34.9% |
| DYNAMIC | 5 | inverse_vol | thematic | 28 | 3 | -27.1% | 0.0% | -34.5% |
| DYNAMIC | 5 | inverse_vol | thematic | 29 | 3 | -26.2% | 0.0% | -37.5% |
| DYNAMIC | 5 | inverse_vol | thematic | 30 | 3 | -25.7% | 0.0% | -36.8% |
| DYNAMIC | 5 | inverse_vol | thematic | 31 | 3 | -29.1% | 0.0% | -39.6% |
| DYNAMIC | 5 | inverse_vol | thematic | 32 | 3 | -31.2% | 0.0% | -40.7% |
| DYNAMIC | 5 | inverse_vol | thematic | 33 | 3 | -31.9% | 0.0% | -42.3% |
| DYNAMIC | 5 | inverse_vol | thematic | 34 | 3 | -27.9% | 0.0% | -41.5% |
| DYNAMIC | 5 | inverse_vol | thematic | 35 | 3 | -27.5% | 0.0% | -42.2% |
| DYNAMIC | 5 | inverse_vol | thematic | 36 | 3 | -24.9% | 0.0% | -44.6% |
| DYNAMIC | 10 | equal | geographic | 1 | 1 | -12.0% | 0.0% | -6.7% |
| DYNAMIC | 10 | equal | geographic | 2 | 1 | -9.5% | 0.0% | -3.0% |
| DYNAMIC | 10 | equal | geographic | 3 | 1 | 0.9% | 100.0% | 0.5% |
| DYNAMIC | 10 | equal | geographic | 4 | 1 | 7.8% | 100.0% | 6.0% |
| DYNAMIC | 10 | equal | geographic | 5 | 1 | 6.7% | 100.0% | 4.6% |
| DYNAMIC | 10 | equal | geographic | 6 | 1 | 17.0% | 100.0% | 15.0% |
| DYNAMIC | 10 | equal | geographic | 7 | 1 | 19.6% | 100.0% | 13.7% |
| DYNAMIC | 10 | equal | geographic | 8 | 1 | 22.7% | 100.0% | 16.4% |
| DYNAMIC | 10 | equal | geographic | 9 | 1 | 27.4% | 100.0% | 20.2% |
| DYNAMIC | 10 | equal | geographic | 10 | 1 | 36.0% | 100.0% | 30.8% |
| DYNAMIC | 10 | equal | geographic | 11 | 1 | 29.7% | 100.0% | 23.4% |
| DYNAMIC | 10 | equal | geographic | 12 | 1 | 32.8% | 100.0% | 24.4% |
| DYNAMIC | 10 | equal | geographic | 13 | 1 | 38.7% | 100.0% | 27.2% |
| DYNAMIC | 10 | equal | geographic | 14 | 1 | 44.5% | 100.0% | 30.1% |
| DYNAMIC | 10 | equal | geographic | 15 | 1 | 39.2% | 100.0% | 23.3% |
| DYNAMIC | 10 | equal | geographic | 16 | 1 | 37.8% | 100.0% | 20.1% |
| DYNAMIC | 10 | equal | geographic | 17 | 1 | 32.1% | 100.0% | 11.7% |
| DYNAMIC | 10 | equal | geographic | 18 | 1 | 27.1% | 100.0% | 5.8% |
| DYNAMIC | 10 | equal | geographic | 19 | 1 | 29.7% | 100.0% | 5.0% |
| DYNAMIC | 10 | equal | geographic | 20 | 1 | 35.0% | 100.0% | 9.8% |
| DYNAMIC | 10 | equal | geographic | 21 | 1 | 36.9% | 100.0% | 9.4% |
| DYNAMIC | 10 | equal | geographic | 22 | 1 | 39.3% | 100.0% | 9.1% |
| DYNAMIC | 10 | equal | geographic | 23 | 1 | 33.8% | 100.0% | 0.9% |
| DYNAMIC | 10 | equal | geographic | 24 | 1 | 43.2% | 100.0% | 8.4% |
| DYNAMIC | 10 | equal | geographic | 25 | 1 | 48.1% | 100.0% | 5.6% |
| DYNAMIC | 10 | equal | geographic | 26 | 1 | 44.1% | 100.0% | 8.0% |
| DYNAMIC | 10 | equal | geographic | 27 | 1 | 37.5% | 100.0% | 3.4% |
| DYNAMIC | 10 | equal | geographic | 28 | 1 | 44.6% | 100.0% | 10.0% |
| DYNAMIC | 10 | equal | geographic | 29 | 1 | 39.3% | 100.0% | 4.0% |
| DYNAMIC | 10 | equal | geographic | 30 | 1 | 32.4% | 100.0% | -2.0% |
| DYNAMIC | 10 | equal | geographic | 31 | 1 | 36.9% | 100.0% | -1.7% |
| DYNAMIC | 10 | equal | geographic | 32 | 1 | 28.4% | 100.0% | -11.1% |
| DYNAMIC | 10 | equal | geographic | 33 | 1 | 33.2% | 100.0% | -7.2% |
| DYNAMIC | 10 | equal | geographic | 34 | 1 | 36.9% | 100.0% | 6.9% |
| DYNAMIC | 10 | equal | geographic | 35 | 1 | 32.6% | 100.0% | 0.6% |
| DYNAMIC | 10 | equal | geographic | 36 | 1 | 23.6% | 100.0% | 1.1% |
| DYNAMIC | 10 | equal | leveraged_short | 1 | 137 | 38.1% | 45.3% | 37.0% |
| DYNAMIC | 10 | equal | leveraged_short | 2 | 136 | 111.2% | 50.0% | 109.3% |
| DYNAMIC | 10 | equal | leveraged_short | 3 | 135 | 1224.3% | 45.2% | 1221.2% |
| DYNAMIC | 10 | equal | leveraged_short | 4 | 134 | 584.6% | 47.0% | 580.6% |
| DYNAMIC | 10 | equal | leveraged_short | 5 | 133 | 734.6% | 48.9% | 729.8% |
| DYNAMIC | 10 | equal | leveraged_short | 6 | 132 | 315.9% | 50.0% | 309.9% |
| DYNAMIC | 10 | equal | leveraged_short | 7 | 131 | 382.3% | 55.0% | 375.3% |
| DYNAMIC | 10 | equal | leveraged_short | 8 | 130 | 477.3% | 54.6% | 469.4% |
| DYNAMIC | 10 | equal | leveraged_short | 9 | 129 | 414.5% | 55.8% | 405.7% |
| DYNAMIC | 10 | equal | leveraged_short | 10 | 128 | 415.6% | 59.4% | 405.8% |
| DYNAMIC | 10 | equal | leveraged_short | 11 | 127 | 416.4% | 56.7% | 405.6% |
| DYNAMIC | 10 | equal | leveraged_short | 12 | 126 | 358.2% | 57.1% | 346.2% |
| DYNAMIC | 10 | equal | leveraged_short | 13 | 125 | 333.8% | 57.6% | 321.0% |
| DYNAMIC | 10 | equal | leveraged_short | 14 | 124 | 1312.2% | 53.2% | 1298.4% |
| DYNAMIC | 10 | equal | leveraged_short | 15 | 123 | 1042.7% | 53.7% | 1027.4% |
| DYNAMIC | 10 | equal | leveraged_short | 16 | 122 | 887.4% | 54.9% | 870.9% |
| DYNAMIC | 10 | equal | leveraged_short | 17 | 121 | 1100.0% | 57.0% | 1082.1% |
| DYNAMIC | 10 | equal | leveraged_short | 18 | 120 | 1198.5% | 54.2% | 1179.3% |
| DYNAMIC | 10 | equal | leveraged_short | 19 | 119 | 1278.6% | 53.8% | 1257.9% |
| DYNAMIC | 10 | equal | leveraged_short | 20 | 118 | 2835.0% | 56.8% | 2812.9% |
| DYNAMIC | 10 | equal | leveraged_short | 21 | 117 | 3436.1% | 59.8% | 3413.1% |
| DYNAMIC | 10 | equal | leveraged_short | 22 | 116 | 3488.4% | 60.3% | 3464.3% |
| DYNAMIC | 10 | equal | leveraged_short | 23 | 115 | 2534.5% | 57.4% | 2509.5% |
| DYNAMIC | 10 | equal | leveraged_short | 24 | 114 | 2450.8% | 59.6% | 2424.7% |
| DYNAMIC | 10 | equal | leveraged_short | 25 | 113 | 847.7% | 59.3% | 820.8% |
| DYNAMIC | 10 | equal | leveraged_short | 26 | 112 | 771.3% | 61.6% | 743.6% |
| DYNAMIC | 10 | equal | leveraged_short | 27 | 111 | 2189.6% | 62.2% | 2161.0% |
| DYNAMIC | 10 | equal | leveraged_short | 28 | 110 | 1672.8% | 62.7% | 1643.6% |
| DYNAMIC | 10 | equal | leveraged_short | 29 | 109 | 741.8% | 60.6% | 711.6% |
| DYNAMIC | 10 | equal | leveraged_short | 30 | 108 | 472.7% | 63.9% | 441.1% |
| DYNAMIC | 10 | equal | leveraged_short | 31 | 107 | 466.9% | 59.8% | 434.2% |
| DYNAMIC | 10 | equal | leveraged_short | 32 | 106 | 639.5% | 59.4% | 605.6% |
| DYNAMIC | 10 | equal | leveraged_short | 33 | 105 | 368.7% | 59.0% | 333.3% |
| DYNAMIC | 10 | equal | leveraged_short | 34 | 104 | 339.9% | 60.6% | 303.4% |
| DYNAMIC | 10 | equal | leveraged_short | 35 | 103 | 354.4% | 66.0% | 316.9% |
| DYNAMIC | 10 | equal | leveraged_short | 36 | 102 | 432.5% | 67.6% | 393.8% |
| DYNAMIC | 10 | equal | mixed | 1 | 74 | 43.3% | 48.6% | 42.2% |
| DYNAMIC | 10 | equal | mixed | 2 | 74 | 74.3% | 62.2% | 71.6% |
| DYNAMIC | 10 | equal | mixed | 3 | 74 | 79.5% | 59.5% | 76.1% |
| DYNAMIC | 10 | equal | mixed | 4 | 74 | 77.8% | 59.5% | 73.4% |
| DYNAMIC | 10 | equal | mixed | 5 | 74 | 59.2% | 56.8% | 53.4% |
| DYNAMIC | 10 | equal | mixed | 6 | 74 | 78.8% | 56.8% | 72.2% |
| DYNAMIC | 10 | equal | mixed | 7 | 74 | 24.4% | 58.1% | 17.0% |
| DYNAMIC | 10 | equal | mixed | 8 | 74 | 59.0% | 58.1% | 50.5% |
| DYNAMIC | 10 | equal | mixed | 9 | 74 | 44.5% | 62.2% | 35.1% |
| DYNAMIC | 10 | equal | mixed | 10 | 74 | 45.5% | 56.8% | 35.1% |
| DYNAMIC | 10 | equal | mixed | 11 | 74 | 34.1% | 55.4% | 22.9% |
| DYNAMIC | 10 | equal | mixed | 12 | 74 | 11.1% | 51.4% | -0.8% |
| DYNAMIC | 10 | equal | mixed | 13 | 74 | 9.2% | 51.4% | -4.0% |
| DYNAMIC | 10 | equal | mixed | 14 | 74 | 23.4% | 50.0% | 9.6% |
| DYNAMIC | 10 | equal | mixed | 15 | 74 | 58.6% | 51.4% | 44.5% |
| DYNAMIC | 10 | equal | mixed | 16 | 74 | 71.2% | 50.0% | 56.4% |
| DYNAMIC | 10 | equal | mixed | 17 | 74 | 94.8% | 51.4% | 79.5% |
| DYNAMIC | 10 | equal | mixed | 18 | 74 | 77.3% | 48.6% | 61.5% |
| DYNAMIC | 10 | equal | mixed | 19 | 74 | 30.7% | 41.9% | 14.6% |
| DYNAMIC | 10 | equal | mixed | 20 | 74 | 32.9% | 44.6% | 16.5% |
| DYNAMIC | 10 | equal | mixed | 21 | 74 | 59.0% | 39.2% | 41.6% |
| DYNAMIC | 10 | equal | mixed | 22 | 74 | 79.2% | 43.2% | 61.1% |
| DYNAMIC | 10 | equal | mixed | 23 | 74 | 64.8% | 45.9% | 45.8% |
| DYNAMIC | 10 | equal | mixed | 24 | 74 | 24.2% | 48.6% | 4.6% |
| DYNAMIC | 10 | equal | mixed | 25 | 74 | 22.6% | 43.2% | 1.9% |
| DYNAMIC | 10 | equal | mixed | 26 | 74 | 32.8% | 43.2% | 10.9% |
| DYNAMIC | 10 | equal | mixed | 27 | 74 | 31.8% | 47.3% | 9.0% |
| DYNAMIC | 10 | equal | mixed | 28 | 74 | 31.7% | 45.9% | 7.5% |
| DYNAMIC | 10 | equal | mixed | 29 | 74 | 75.7% | 44.6% | 50.9% |
| DYNAMIC | 10 | equal | mixed | 30 | 74 | 31.6% | 41.9% | 6.7% |
| DYNAMIC | 10 | equal | mixed | 31 | 74 | 30.3% | 43.2% | 4.5% |
| DYNAMIC | 10 | equal | mixed | 32 | 74 | 28.6% | 43.2% | 1.7% |
| DYNAMIC | 10 | equal | mixed | 33 | 74 | 52.3% | 50.0% | 25.0% |
| DYNAMIC | 10 | equal | mixed | 34 | 74 | 29.5% | 45.9% | 1.0% |
| DYNAMIC | 10 | equal | mixed | 35 | 74 | 31.0% | 48.6% | 1.6% |
| DYNAMIC | 10 | equal | mixed | 36 | 74 | 28.8% | 44.6% | -1.6% |
| DYNAMIC | 10 | equal | thematic | 1 | 1 | -0.0% | 0.0% | -2.3% |
| DYNAMIC | 10 | equal | thematic | 2 | 1 | -2.1% | 0.0% | -7.3% |
| DYNAMIC | 10 | equal | thematic | 3 | 1 | -1.4% | 0.0% | -11.1% |
| DYNAMIC | 10 | equal | thematic | 4 | 1 | -6.6% | 0.0% | -17.9% |
| DYNAMIC | 10 | equal | thematic | 5 | 1 | 1.7% | 100.0% | -11.0% |
| DYNAMIC | 10 | equal | thematic | 6 | 1 | 0.3% | 100.0% | -13.5% |
| DYNAMIC | 10 | equal | thematic | 7 | 1 | 4.7% | 100.0% | -11.5% |
| DYNAMIC | 10 | equal | thematic | 8 | 1 | 0.4% | 100.0% | -10.9% |
| DYNAMIC | 10 | equal | thematic | 9 | 1 | 9.1% | 100.0% | -8.2% |
| DYNAMIC | 10 | equal | thematic | 10 | 1 | 10.8% | 100.0% | -3.8% |
| DYNAMIC | 10 | equal | thematic | 11 | 1 | 7.5% | 100.0% | -11.6% |
| DYNAMIC | 10 | equal | thematic | 12 | 1 | -7.1% | 0.0% | -20.7% |
| DYNAMIC | 10 | equal | thematic | 13 | 1 | -9.5% | 0.0% | -19.6% |
| DYNAMIC | 10 | equal | thematic | 14 | 1 | -7.1% | 0.0% | -19.3% |
| DYNAMIC | 10 | equal | thematic | 15 | 1 | -16.0% | 0.0% | -19.2% |
| DYNAMIC | 10 | equal | thematic | 16 | 1 | -21.4% | 0.0% | -25.1% |
| DYNAMIC | 10 | equal | thematic | 17 | 1 | -28.2% | 0.0% | -23.5% |
| DYNAMIC | 10 | equal | thematic | 18 | 1 | -20.4% | 0.0% | -22.4% |
| DYNAMIC | 10 | equal | thematic | 19 | 1 | -21.1% | 0.0% | -18.7% |
| DYNAMIC | 10 | equal | thematic | 20 | 1 | -27.9% | 0.0% | -16.3% |
| DYNAMIC | 10 | equal | thematic | 21 | 1 | -29.2% | 0.0% | -23.2% |
| DYNAMIC | 10 | equal | thematic | 22 | 1 | -29.5% | 0.0% | -31.3% |
| DYNAMIC | 10 | equal | thematic | 23 | 1 | -35.3% | 0.0% | -32.4% |
| DYNAMIC | 10 | equal | thematic | 24 | 1 | -28.1% | 0.0% | -32.6% |
| DYNAMIC | 10 | equal | thematic | 25 | 1 | -27.8% | 0.0% | -28.8% |
| DYNAMIC | 10 | equal | thematic | 26 | 1 | -25.7% | 0.0% | -30.0% |
| DYNAMIC | 10 | equal | thematic | 27 | 1 | -29.9% | 0.0% | -35.9% |
| DYNAMIC | 10 | equal | thematic | 28 | 1 | -23.6% | 0.0% | -28.5% |
| DYNAMIC | 10 | equal | thematic | 29 | 1 | -20.5% | 0.0% | -31.4% |
| DYNAMIC | 10 | equal | thematic | 30 | 1 | -16.7% | 0.0% | -31.6% |
| DYNAMIC | 10 | equal | thematic | 31 | 1 | -21.6% | 0.0% | -33.2% |
| DYNAMIC | 10 | equal | thematic | 32 | 1 | -25.2% | 0.0% | -32.0% |
| DYNAMIC | 10 | equal | thematic | 33 | 1 | -30.1% | 0.0% | -34.2% |
| DYNAMIC | 10 | equal | thematic | 34 | 1 | -22.9% | 0.0% | -36.2% |
| DYNAMIC | 10 | equal | thematic | 35 | 1 | -16.6% | 0.0% | -35.3% |
| DYNAMIC | 10 | equal | thematic | 36 | 1 | -16.8% | 0.0% | -35.9% |
| DYNAMIC | 10 | inverse_vol | bond | 1 | 1 | -0.1% | 0.0% | 2.6% |
| DYNAMIC | 10 | inverse_vol | bond | 2 | 1 | 1.8% | 100.0% | -0.7% |
| DYNAMIC | 10 | inverse_vol | bond | 3 | 1 | 0.6% | 100.0% | -3.9% |
| DYNAMIC | 10 | inverse_vol | bond | 4 | 1 | 2.3% | 100.0% | 3.3% |
| DYNAMIC | 10 | inverse_vol | bond | 5 | 1 | 3.4% | 100.0% | 2.3% |
| DYNAMIC | 10 | inverse_vol | bond | 6 | 1 | 4.6% | 100.0% | -2.9% |
| DYNAMIC | 10 | inverse_vol | bond | 7 | 1 | 4.8% | 100.0% | -2.4% |
| DYNAMIC | 10 | inverse_vol | bond | 8 | 1 | 9.6% | 100.0% | 12.4% |
| DYNAMIC | 10 | inverse_vol | bond | 9 | 1 | 9.3% | 100.0% | 15.6% |
| DYNAMIC | 10 | inverse_vol | bond | 10 | 1 | 7.2% | 100.0% | 4.7% |
| DYNAMIC | 10 | inverse_vol | bond | 11 | 1 | 11.6% | 100.0% | 13.5% |
| DYNAMIC | 10 | inverse_vol | bond | 12 | 1 | 9.7% | 100.0% | 2.0% |
| DYNAMIC | 10 | inverse_vol | bond | 13 | 1 | 9.3% | 100.0% | -2.4% |
| DYNAMIC | 10 | inverse_vol | bond | 14 | 1 | 9.5% | 100.0% | 0.2% |
| DYNAMIC | 10 | inverse_vol | bond | 15 | 1 | 8.8% | 100.0% | -9.0% |
| DYNAMIC | 10 | inverse_vol | bond | 16 | 1 | 6.3% | 100.0% | -12.8% |
| DYNAMIC | 10 | inverse_vol | bond | 17 | 1 | 7.6% | 100.0% | -15.2% |
| DYNAMIC | 10 | inverse_vol | bond | 18 | 1 | 5.9% | 100.0% | -15.8% |
| DYNAMIC | 10 | inverse_vol | bond | 19 | 1 | 5.9% | 100.0% | -21.7% |
| DYNAMIC | 10 | inverse_vol | bond | 20 | 1 | 7.8% | 100.0% | -17.3% |
| DYNAMIC | 10 | inverse_vol | bond | 21 | 1 | 7.1% | 100.0% | -15.8% |
| DYNAMIC | 10 | inverse_vol | bond | 22 | 1 | 9.4% | 100.0% | -10.7% |
| DYNAMIC | 10 | inverse_vol | bond | 23 | 1 | 15.4% | 100.0% | 4.2% |
| DYNAMIC | 10 | inverse_vol | bond | 24 | 1 | 15.4% | 100.0% | 15.7% |
| DYNAMIC | 10 | inverse_vol | bond | 25 | 1 | 14.1% | 100.0% | 3.1% |
| DYNAMIC | 10 | inverse_vol | bond | 26 | 1 | 13.0% | 100.0% | 3.3% |
| DYNAMIC | 10 | inverse_vol | bond | 27 | 1 | 16.4% | 100.0% | 7.8% |
| DYNAMIC | 10 | inverse_vol | bond | 28 | 1 | 21.3% | 100.0% | 6.8% |
| DYNAMIC | 10 | inverse_vol | bond | 29 | 1 | 21.7% | 100.0% | 1.5% |
| DYNAMIC | 10 | inverse_vol | bond | 30 | 1 | 22.4% | 100.0% | 0.8% |
| DYNAMIC | 10 | inverse_vol | bond | 31 | 1 | 22.5% | 100.0% | 2.3% |
| DYNAMIC | 10 | inverse_vol | bond | 32 | 1 | 24.4% | 100.0% | 15.4% |
| DYNAMIC | 10 | inverse_vol | bond | 33 | 1 | 22.6% | 100.0% | 8.1% |
| DYNAMIC | 10 | inverse_vol | bond | 34 | 1 | 24.8% | 100.0% | 9.3% |
| DYNAMIC | 10 | inverse_vol | bond | 35 | 1 | 25.9% | 100.0% | 7.2% |
| DYNAMIC | 10 | inverse_vol | bond | 36 | 1 | 26.9% | 100.0% | 5.0% |
| DYNAMIC | 10 | inverse_vol | commodity | 1 | 5 | -0.3% | 40.0% | 0.9% |
| DYNAMIC | 10 | inverse_vol | commodity | 2 | 5 | 1.8% | 60.0% | -1.2% |
| DYNAMIC | 10 | inverse_vol | commodity | 3 | 5 | -0.1% | 40.0% | -3.2% |
| DYNAMIC | 10 | inverse_vol | commodity | 4 | 5 | 4.0% | 40.0% | -1.4% |
| DYNAMIC | 10 | inverse_vol | commodity | 5 | 5 | 3.8% | 40.0% | -2.0% |
| DYNAMIC | 10 | inverse_vol | commodity | 6 | 5 | 6.6% | 40.0% | 1.6% |
| DYNAMIC | 10 | inverse_vol | commodity | 7 | 5 | 3.1% | 60.0% | -1.4% |
| DYNAMIC | 10 | inverse_vol | commodity | 8 | 5 | 0.6% | 60.0% | -6.3% |
| DYNAMIC | 10 | inverse_vol | commodity | 9 | 5 | 2.8% | 60.0% | -3.5% |
| DYNAMIC | 10 | inverse_vol | commodity | 10 | 5 | 2.1% | 60.0% | -4.1% |
| DYNAMIC | 10 | inverse_vol | commodity | 11 | 5 | -2.4% | 40.0% | -7.3% |
| DYNAMIC | 10 | inverse_vol | commodity | 12 | 5 | -2.5% | 40.0% | -10.7% |
| DYNAMIC | 10 | inverse_vol | commodity | 13 | 5 | -2.7% | 40.0% | -12.3% |
| DYNAMIC | 10 | inverse_vol | commodity | 14 | 5 | -3.0% | 60.0% | -11.4% |
| DYNAMIC | 10 | inverse_vol | commodity | 15 | 5 | -5.2% | 60.0% | -13.1% |
| DYNAMIC | 10 | inverse_vol | commodity | 16 | 5 | -6.5% | 60.0% | -19.2% |
| DYNAMIC | 10 | inverse_vol | commodity | 17 | 5 | -8.2% | 40.0% | -19.3% |
| DYNAMIC | 10 | inverse_vol | commodity | 18 | 5 | -7.6% | 60.0% | -18.9% |
| DYNAMIC | 10 | inverse_vol | commodity | 19 | 5 | -11.9% | 40.0% | -23.1% |
| DYNAMIC | 10 | inverse_vol | commodity | 20 | 5 | -11.5% | 40.0% | -22.8% |
| DYNAMIC | 10 | inverse_vol | commodity | 21 | 5 | -12.0% | 40.0% | -24.5% |
| DYNAMIC | 10 | inverse_vol | commodity | 22 | 5 | -15.6% | 60.0% | -28.5% |
| DYNAMIC | 10 | inverse_vol | commodity | 23 | 5 | 18.3% | 40.0% | 5.3% |
| DYNAMIC | 10 | inverse_vol | commodity | 24 | 5 | 16.0% | 40.0% | 1.1% |
| DYNAMIC | 10 | inverse_vol | commodity | 25 | 5 | 15.7% | 20.0% | 3.8% |
| DYNAMIC | 10 | inverse_vol | commodity | 26 | 5 | 10.6% | 20.0% | -1.7% |
| DYNAMIC | 10 | inverse_vol | commodity | 27 | 5 | 47.2% | 40.0% | 35.4% |
| DYNAMIC | 10 | inverse_vol | commodity | 28 | 5 | 42.9% | 40.0% | 30.2% |
| DYNAMIC | 10 | inverse_vol | commodity | 29 | 5 | 42.3% | 40.0% | 26.7% |
| DYNAMIC | 10 | inverse_vol | commodity | 30 | 5 | 36.2% | 40.0% | 20.8% |
| DYNAMIC | 10 | inverse_vol | commodity | 31 | 5 | 33.3% | 40.0% | 16.2% |
| DYNAMIC | 10 | inverse_vol | commodity | 32 | 5 | 28.3% | 40.0% | 10.9% |
| DYNAMIC | 10 | inverse_vol | commodity | 33 | 5 | 28.2% | 40.0% | 6.7% |
| DYNAMIC | 10 | inverse_vol | commodity | 34 | 5 | 29.7% | 40.0% | 8.0% |
| DYNAMIC | 10 | inverse_vol | commodity | 35 | 5 | 33.1% | 40.0% | 11.6% |
| DYNAMIC | 10 | inverse_vol | commodity | 36 | 5 | 43.4% | 40.0% | 18.6% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 1 | 4 | 0.3% | 50.0% | 6.5% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 2 | 4 | 0.7% | 50.0% | 4.5% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 3 | 4 | 3.1% | 50.0% | 5.5% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 4 | 4 | 5.8% | 50.0% | 10.2% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 5 | 4 | 47.5% | 75.0% | 48.4% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 6 | 4 | -2.6% | 50.0% | -2.0% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 7 | 4 | -3.2% | 50.0% | -5.2% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 8 | 4 | -7.7% | 25.0% | -9.8% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 9 | 4 | -16.1% | 0.0% | -13.4% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 10 | 4 | -16.0% | 0.0% | -17.1% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 11 | 4 | -11.2% | 25.0% | -14.8% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 12 | 4 | -16.7% | 25.0% | -21.2% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 13 | 4 | -15.0% | 25.0% | -22.2% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 14 | 4 | -19.3% | 0.0% | -25.4% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 15 | 4 | 23.6% | 25.0% | 15.4% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 16 | 4 | 23.6% | 25.0% | 14.2% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 17 | 4 | 24.1% | 25.0% | 13.4% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 18 | 4 | -17.8% | 0.0% | -31.3% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 19 | 4 | -15.2% | 0.0% | -31.0% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 20 | 4 | -17.5% | 0.0% | -33.4% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 21 | 4 | -14.1% | 25.0% | -27.0% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 22 | 4 | -14.3% | 50.0% | -29.0% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 23 | 4 | -17.0% | 25.0% | -34.8% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 24 | 4 | -17.4% | 25.0% | -36.9% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 25 | 4 | -15.0% | 50.0% | -36.9% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 26 | 4 | -15.5% | 50.0% | -39.6% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 27 | 4 | -14.4% | 50.0% | -39.7% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 28 | 4 | -13.7% | 25.0% | -37.5% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 29 | 4 | -13.4% | 25.0% | -34.6% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 30 | 4 | -8.7% | 25.0% | -34.8% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 31 | 4 | -8.7% | 25.0% | -35.7% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 32 | 4 | -7.9% | 25.0% | -34.5% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 33 | 4 | -7.5% | 25.0% | -33.6% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 34 | 4 | -6.6% | 25.0% | -34.2% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 35 | 4 | -5.0% | 50.0% | -34.7% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 36 | 4 | -5.1% | 50.0% | -36.3% |
| DYNAMIC | 10 | inverse_vol | geographic | 1 | 8 | -2.9% | 37.5% | -2.9% |
| DYNAMIC | 10 | inverse_vol | geographic | 2 | 8 | -1.0% | 37.5% | -2.5% |
| DYNAMIC | 10 | inverse_vol | geographic | 3 | 8 | 1.0% | 62.5% | -2.9% |
| DYNAMIC | 10 | inverse_vol | geographic | 4 | 8 | 4.2% | 62.5% | -2.5% |
| DYNAMIC | 10 | inverse_vol | geographic | 5 | 8 | 2.4% | 62.5% | -3.0% |
| DYNAMIC | 10 | inverse_vol | geographic | 6 | 8 | 3.0% | 62.5% | -2.0% |
| DYNAMIC | 10 | inverse_vol | geographic | 7 | 8 | -0.1% | 62.5% | -4.4% |
| DYNAMIC | 10 | inverse_vol | geographic | 8 | 8 | -3.2% | 37.5% | -5.6% |
| DYNAMIC | 10 | inverse_vol | geographic | 9 | 8 | -0.1% | 50.0% | -4.8% |
| DYNAMIC | 10 | inverse_vol | geographic | 10 | 8 | 0.6% | 50.0% | -7.3% |
| DYNAMIC | 10 | inverse_vol | geographic | 11 | 8 | 1.6% | 50.0% | -8.2% |
| DYNAMIC | 10 | inverse_vol | geographic | 12 | 8 | 2.1% | 50.0% | -10.7% |
| DYNAMIC | 10 | inverse_vol | geographic | 13 | 8 | -1.7% | 37.5% | -14.3% |
| DYNAMIC | 10 | inverse_vol | geographic | 14 | 8 | -0.7% | 25.0% | -14.5% |
| DYNAMIC | 10 | inverse_vol | geographic | 15 | 8 | -3.0% | 25.0% | -17.3% |
| DYNAMIC | 10 | inverse_vol | geographic | 16 | 8 | -1.7% | 37.5% | -19.8% |
| DYNAMIC | 10 | inverse_vol | geographic | 17 | 8 | -2.3% | 37.5% | -23.8% |
| DYNAMIC | 10 | inverse_vol | geographic | 18 | 8 | -2.6% | 37.5% | -26.3% |
| DYNAMIC | 10 | inverse_vol | geographic | 19 | 8 | -1.8% | 37.5% | -26.8% |
| DYNAMIC | 10 | inverse_vol | geographic | 20 | 8 | -1.9% | 25.0% | -28.0% |
| DYNAMIC | 10 | inverse_vol | geographic | 21 | 8 | -0.5% | 25.0% | -28.6% |
| DYNAMIC | 10 | inverse_vol | geographic | 22 | 8 | 2.0% | 50.0% | -29.5% |
| DYNAMIC | 10 | inverse_vol | geographic | 23 | 8 | 3.3% | 62.5% | -30.9% |
| DYNAMIC | 10 | inverse_vol | geographic | 24 | 8 | 6.6% | 50.0% | -28.5% |
| DYNAMIC | 10 | inverse_vol | geographic | 25 | 8 | 9.0% | 50.0% | -28.2% |
| DYNAMIC | 10 | inverse_vol | geographic | 26 | 8 | 9.8% | 50.0% | -27.9% |
| DYNAMIC | 10 | inverse_vol | geographic | 27 | 8 | 8.7% | 50.0% | -30.6% |
| DYNAMIC | 10 | inverse_vol | geographic | 28 | 8 | 11.7% | 50.0% | -30.1% |
| DYNAMIC | 10 | inverse_vol | geographic | 29 | 8 | 12.3% | 50.0% | -28.5% |
| DYNAMIC | 10 | inverse_vol | geographic | 30 | 8 | 12.8% | 50.0% | -29.0% |
| DYNAMIC | 10 | inverse_vol | geographic | 31 | 8 | 15.0% | 62.5% | -24.7% |
| DYNAMIC | 10 | inverse_vol | geographic | 32 | 8 | 15.5% | 62.5% | -25.5% |
| DYNAMIC | 10 | inverse_vol | geographic | 33 | 8 | 16.3% | 62.5% | -22.9% |
| DYNAMIC | 10 | inverse_vol | geographic | 34 | 8 | 14.9% | 50.0% | -21.7% |
| DYNAMIC | 10 | inverse_vol | geographic | 35 | 8 | 13.4% | 50.0% | -22.5% |
| DYNAMIC | 10 | inverse_vol | geographic | 36 | 8 | 12.7% | 62.5% | -22.1% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 1 | 109 | -0.9% | 41.3% | -1.6% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 2 | 108 | 96.0% | 48.1% | 94.3% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 3 | 107 | 703.3% | 47.7% | 700.4% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 4 | 106 | 372.4% | 49.1% | 368.6% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 5 | 105 | 436.1% | 54.3% | 431.5% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 6 | 104 | 211.1% | 58.7% | 205.2% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 7 | 103 | 301.5% | 64.1% | 294.4% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 8 | 102 | 544.3% | 57.8% | 536.3% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 9 | 101 | 435.2% | 59.4% | 426.3% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 10 | 100 | 459.5% | 60.0% | 449.6% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 11 | 99 | 498.0% | 57.6% | 487.0% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 12 | 98 | 379.2% | 55.1% | 367.1% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 13 | 97 | 370.2% | 57.7% | 357.1% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 14 | 96 | 889.8% | 56.2% | 875.5% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 15 | 95 | 754.6% | 61.1% | 738.8% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 16 | 94 | 690.6% | 58.5% | 673.7% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 17 | 93 | 815.2% | 60.2% | 797.1% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 18 | 92 | 832.8% | 59.8% | 813.5% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 19 | 91 | 872.6% | 59.3% | 851.7% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 20 | 90 | 1709.2% | 62.2% | 1686.9% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 21 | 89 | 2039.9% | 62.9% | 2016.3% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 22 | 88 | 2104.0% | 63.6% | 2079.8% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 23 | 87 | 1581.4% | 65.5% | 1556.5% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 24 | 86 | 1529.6% | 72.1% | 1503.8% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 25 | 85 | 623.0% | 70.6% | 596.4% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 26 | 84 | 584.6% | 67.9% | 557.4% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 27 | 83 | 1386.8% | 66.3% | 1358.9% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 28 | 82 | 1107.9% | 67.1% | 1079.5% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 29 | 81 | 602.1% | 67.9% | 572.9% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 30 | 80 | 476.6% | 67.5% | 446.2% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 31 | 79 | 417.9% | 67.1% | 385.9% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 32 | 78 | 532.1% | 62.8% | 499.2% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 33 | 77 | 379.3% | 59.7% | 345.1% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 34 | 76 | 368.5% | 61.8% | 333.0% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 35 | 75 | 431.2% | 62.7% | 394.8% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 36 | 74 | 516.0% | 66.2% | 478.3% |
| DYNAMIC | 10 | inverse_vol | mixed | 1 | 84 | 37.2% | 54.8% | 35.0% |
| DYNAMIC | 10 | inverse_vol | mixed | 2 | 84 | 9.6% | 54.8% | 6.6% |
| DYNAMIC | 10 | inverse_vol | mixed | 3 | 84 | 9.5% | 53.6% | 5.9% |
| DYNAMIC | 10 | inverse_vol | mixed | 4 | 84 | 8.3% | 51.2% | 3.6% |
| DYNAMIC | 10 | inverse_vol | mixed | 5 | 84 | 8.6% | 48.8% | 2.4% |
| DYNAMIC | 10 | inverse_vol | mixed | 6 | 84 | 7.8% | 47.6% | 0.8% |
| DYNAMIC | 10 | inverse_vol | mixed | 7 | 84 | 8.7% | 47.6% | 0.8% |
| DYNAMIC | 10 | inverse_vol | mixed | 8 | 84 | 10.5% | 54.8% | 1.3% |
| DYNAMIC | 10 | inverse_vol | mixed | 9 | 84 | 11.6% | 58.3% | 1.1% |
| DYNAMIC | 10 | inverse_vol | mixed | 10 | 84 | 39.6% | 59.5% | 28.5% |
| DYNAMIC | 10 | inverse_vol | mixed | 11 | 84 | 13.3% | 59.5% | 1.4% |
| DYNAMIC | 10 | inverse_vol | mixed | 12 | 84 | 43.3% | 59.5% | 30.9% |
| DYNAMIC | 10 | inverse_vol | mixed | 13 | 84 | 41.3% | 60.7% | 27.9% |
| DYNAMIC | 10 | inverse_vol | mixed | 14 | 84 | 11.4% | 54.8% | -3.0% |
| DYNAMIC | 10 | inverse_vol | mixed | 15 | 84 | 18.3% | 50.0% | 3.5% |
| DYNAMIC | 10 | inverse_vol | mixed | 16 | 84 | 18.9% | 48.8% | 3.6% |
| DYNAMIC | 10 | inverse_vol | mixed | 17 | 84 | 16.5% | 46.4% | 0.4% |
| DYNAMIC | 10 | inverse_vol | mixed | 18 | 84 | 20.9% | 48.8% | 4.1% |
| DYNAMIC | 10 | inverse_vol | mixed | 19 | 84 | 19.1% | 44.0% | 1.7% |
| DYNAMIC | 10 | inverse_vol | mixed | 20 | 84 | 20.6% | 40.5% | 2.7% |
| DYNAMIC | 10 | inverse_vol | mixed | 21 | 84 | 20.5% | 45.2% | 2.1% |
| DYNAMIC | 10 | inverse_vol | mixed | 22 | 84 | 23.4% | 50.0% | 3.9% |
| DYNAMIC | 10 | inverse_vol | mixed | 23 | 84 | 25.4% | 52.4% | 4.8% |
| DYNAMIC | 10 | inverse_vol | mixed | 24 | 84 | 28.2% | 52.4% | 6.7% |
| DYNAMIC | 10 | inverse_vol | mixed | 25 | 84 | 26.6% | 51.2% | 4.0% |
| DYNAMIC | 10 | inverse_vol | mixed | 26 | 84 | 33.6% | 54.8% | 9.7% |
| DYNAMIC | 10 | inverse_vol | mixed | 27 | 84 | 33.8% | 54.8% | 9.0% |
| DYNAMIC | 10 | inverse_vol | mixed | 28 | 84 | 63.5% | 53.6% | 37.5% |
| DYNAMIC | 10 | inverse_vol | mixed | 29 | 84 | 33.6% | 53.6% | 6.5% |
| DYNAMIC | 10 | inverse_vol | mixed | 30 | 84 | 34.4% | 48.8% | 6.7% |
| DYNAMIC | 10 | inverse_vol | mixed | 31 | 84 | 67.0% | 52.4% | 38.5% |
| DYNAMIC | 10 | inverse_vol | mixed | 32 | 84 | 110.1% | 52.4% | 80.0% |
| DYNAMIC | 10 | inverse_vol | mixed | 33 | 84 | 72.9% | 52.4% | 42.2% |
| DYNAMIC | 10 | inverse_vol | mixed | 34 | 84 | 75.6% | 56.0% | 43.6% |
| DYNAMIC | 10 | inverse_vol | mixed | 35 | 84 | 72.6% | 57.1% | 39.3% |
| DYNAMIC | 10 | inverse_vol | mixed | 36 | 84 | 65.0% | 58.3% | 31.1% |
| DYNAMIC | 10 | inverse_vol | thematic | 1 | 2 | 0.1% | 50.0% | -3.5% |
| DYNAMIC | 10 | inverse_vol | thematic | 2 | 2 | -0.7% | 0.0% | -7.2% |
| DYNAMIC | 10 | inverse_vol | thematic | 3 | 2 | 1.6% | 50.0% | -6.4% |
| DYNAMIC | 10 | inverse_vol | thematic | 4 | 2 | 3.2% | 100.0% | -5.9% |
| DYNAMIC | 10 | inverse_vol | thematic | 5 | 2 | 1.5% | 50.0% | -9.3% |
| DYNAMIC | 10 | inverse_vol | thematic | 6 | 2 | 0.3% | 50.0% | -9.4% |
| DYNAMIC | 10 | inverse_vol | thematic | 7 | 2 | 2.6% | 50.0% | -7.5% |
| DYNAMIC | 10 | inverse_vol | thematic | 8 | 2 | 5.5% | 100.0% | -6.2% |
| DYNAMIC | 10 | inverse_vol | thematic | 9 | 2 | 8.2% | 100.0% | -4.4% |
| DYNAMIC | 10 | inverse_vol | thematic | 10 | 2 | -0.4% | 50.0% | -12.6% |
| DYNAMIC | 10 | inverse_vol | thematic | 11 | 2 | -5.5% | 0.0% | -13.4% |
| DYNAMIC | 10 | inverse_vol | thematic | 12 | 2 | -5.0% | 0.0% | -12.2% |
| DYNAMIC | 10 | inverse_vol | thematic | 13 | 2 | -9.9% | 0.0% | -13.9% |
| DYNAMIC | 10 | inverse_vol | thematic | 14 | 2 | -15.8% | 0.0% | -15.6% |
| DYNAMIC | 10 | inverse_vol | thematic | 15 | 2 | -20.1% | 0.0% | -16.0% |
| DYNAMIC | 10 | inverse_vol | thematic | 16 | 2 | -19.6% | 0.0% | -14.6% |
| DYNAMIC | 10 | inverse_vol | thematic | 17 | 2 | -16.8% | 0.0% | -13.0% |
| DYNAMIC | 10 | inverse_vol | thematic | 18 | 2 | -21.5% | 0.0% | -11.2% |
| DYNAMIC | 10 | inverse_vol | thematic | 19 | 2 | -25.9% | 0.0% | -13.8% |
| DYNAMIC | 10 | inverse_vol | thematic | 20 | 2 | -26.0% | 0.0% | -20.4% |
| DYNAMIC | 10 | inverse_vol | thematic | 21 | 2 | -27.2% | 0.0% | -23.1% |
| DYNAMIC | 10 | inverse_vol | thematic | 22 | 2 | -24.5% | 0.0% | -21.6% |
| DYNAMIC | 10 | inverse_vol | thematic | 23 | 2 | -20.6% | 0.0% | -19.6% |
| DYNAMIC | 10 | inverse_vol | thematic | 24 | 2 | -20.3% | 0.0% | -19.2% |
| DYNAMIC | 10 | inverse_vol | thematic | 25 | 2 | -19.4% | 0.0% | -20.8% |
| DYNAMIC | 10 | inverse_vol | thematic | 26 | 2 | -17.2% | 0.0% | -18.9% |
| DYNAMIC | 10 | inverse_vol | thematic | 27 | 2 | -13.7% | 0.0% | -17.6% |
| DYNAMIC | 10 | inverse_vol | thematic | 28 | 2 | -10.3% | 0.0% | -19.1% |
| DYNAMIC | 10 | inverse_vol | thematic | 29 | 2 | -11.2% | 0.0% | -20.4% |
| DYNAMIC | 10 | inverse_vol | thematic | 30 | 2 | -16.0% | 0.0% | -21.3% |
| DYNAMIC | 10 | inverse_vol | thematic | 31 | 2 | -20.8% | 0.0% | -22.4% |
| DYNAMIC | 10 | inverse_vol | thematic | 32 | 2 | -19.0% | 0.0% | -23.7% |
| DYNAMIC | 10 | inverse_vol | thematic | 33 | 2 | -13.5% | 0.0% | -25.3% |
| DYNAMIC | 10 | inverse_vol | thematic | 34 | 2 | -12.7% | 0.0% | -27.4% |
| DYNAMIC | 10 | inverse_vol | thematic | 35 | 2 | -8.5% | 0.0% | -25.9% |
| DYNAMIC | 10 | inverse_vol | thematic | 36 | 2 | -3.6% | 0.0% | -25.5% |
| DYNAMIC | 15 | equal | commodity | 1 | 1 | 2.9% | 100.0% | -6.9% |
| DYNAMIC | 15 | equal | commodity | 2 | 1 | 9.0% | 100.0% | -4.9% |
| DYNAMIC | 15 | equal | commodity | 3 | 1 | 23.1% | 100.0% | 11.7% |
| DYNAMIC | 15 | equal | commodity | 4 | 1 | 31.2% | 100.0% | 11.1% |
| DYNAMIC | 15 | equal | commodity | 5 | 1 | 22.7% | 100.0% | 1.3% |
| DYNAMIC | 15 | equal | commodity | 6 | 1 | 37.0% | 100.0% | 11.8% |
| DYNAMIC | 15 | equal | commodity | 7 | 1 | 39.7% | 100.0% | 15.6% |
| DYNAMIC | 15 | equal | commodity | 8 | 1 | 56.0% | 100.0% | 25.9% |
| DYNAMIC | 15 | equal | commodity | 9 | 1 | 40.1% | 100.0% | 12.6% |
| DYNAMIC | 15 | equal | commodity | 10 | 1 | 27.1% | 100.0% | 1.8% |
| DYNAMIC | 15 | equal | commodity | 11 | 1 | 41.2% | 100.0% | 18.8% |
| DYNAMIC | 15 | equal | commodity | 12 | 1 | 50.4% | 100.0% | 37.0% |
| DYNAMIC | 15 | equal | commodity | 13 | 1 | 23.6% | 100.0% | 22.1% |
| DYNAMIC | 15 | equal | commodity | 14 | 1 | 31.5% | 100.0% | 18.5% |
| DYNAMIC | 15 | equal | commodity | 15 | 1 | 30.9% | 100.0% | 19.1% |
| DYNAMIC | 15 | equal | commodity | 16 | 1 | 21.0% | 100.0% | 10.2% |
| DYNAMIC | 15 | equal | commodity | 17 | 1 | 37.4% | 100.0% | 20.6% |
| DYNAMIC | 15 | equal | commodity | 18 | 1 | 38.2% | 100.0% | 15.6% |
| DYNAMIC | 15 | equal | commodity | 19 | 1 | 29.0% | 100.0% | 5.0% |
| DYNAMIC | 15 | equal | commodity | 20 | 1 | 26.4% | 100.0% | 3.9% |
| DYNAMIC | 15 | equal | commodity | 21 | 1 | 21.2% | 100.0% | 10.0% |
| DYNAMIC | 15 | equal | commodity | 22 | 1 | 18.2% | 100.0% | 1.4% |
| DYNAMIC | 15 | equal | commodity | 23 | 1 | 24.6% | 100.0% | 6.8% |
| DYNAMIC | 15 | equal | commodity | 24 | 1 | 29.4% | 100.0% | 8.4% |
| DYNAMIC | 15 | equal | commodity | 25 | 1 | 37.7% | 100.0% | 13.4% |
| DYNAMIC | 15 | equal | commodity | 26 | 1 | 29.6% | 100.0% | 5.9% |
| DYNAMIC | 15 | equal | commodity | 27 | 1 | 33.2% | 100.0% | 7.6% |
| DYNAMIC | 15 | equal | commodity | 28 | 1 | 22.3% | 100.0% | -6.9% |
| DYNAMIC | 15 | equal | commodity | 29 | 1 | 23.7% | 100.0% | -10.4% |
| DYNAMIC | 15 | equal | commodity | 30 | 1 | 19.7% | 100.0% | -14.3% |
| DYNAMIC | 15 | equal | commodity | 31 | 1 | 23.6% | 100.0% | -12.8% |
| DYNAMIC | 15 | equal | commodity | 32 | 1 | 7.5% | 100.0% | -32.8% |
| DYNAMIC | 15 | equal | commodity | 33 | 1 | 2.6% | 100.0% | -37.1% |
| DYNAMIC | 15 | equal | commodity | 34 | 1 | -10.5% | 0.0% | -46.6% |
| DYNAMIC | 15 | equal | commodity | 35 | 1 | -6.6% | 0.0% | -49.0% |
| DYNAMIC | 15 | equal | commodity | 36 | 1 | 2.0% | 100.0% | -37.1% |
| DYNAMIC | 15 | equal | equity_global_sector | 1 | 1 | -1.9% | 0.0% | 4.2% |
| DYNAMIC | 15 | equal | equity_global_sector | 2 | 1 | 1.7% | 100.0% | 1.7% |
| DYNAMIC | 15 | equal | equity_global_sector | 3 | 1 | 6.3% | 100.0% | 6.2% |
| DYNAMIC | 15 | equal | equity_global_sector | 4 | 1 | 7.7% | 100.0% | 9.9% |
| DYNAMIC | 15 | equal | equity_global_sector | 5 | 1 | 12.7% | 100.0% | 12.6% |
| DYNAMIC | 15 | equal | equity_global_sector | 6 | 1 | 12.8% | 100.0% | 9.9% |
| DYNAMIC | 15 | equal | equity_global_sector | 7 | 1 | 17.4% | 100.0% | 12.2% |
| DYNAMIC | 15 | equal | equity_global_sector | 8 | 1 | 17.6% | 100.0% | 8.7% |
| DYNAMIC | 15 | equal | equity_global_sector | 9 | 1 | 27.9% | 100.0% | 20.6% |
| DYNAMIC | 15 | equal | equity_global_sector | 10 | 1 | 25.8% | 100.0% | 26.5% |
| DYNAMIC | 15 | equal | equity_global_sector | 11 | 1 | 12.0% | 100.0% | 26.0% |
| DYNAMIC | 15 | equal | equity_global_sector | 12 | 1 | 11.6% | 100.0% | 17.2% |
| DYNAMIC | 15 | equal | equity_global_sector | 13 | 1 | 10.4% | 100.0% | 11.2% |
| DYNAMIC | 15 | equal | equity_global_sector | 14 | 1 | 8.1% | 100.0% | 6.0% |
| DYNAMIC | 15 | equal | equity_global_sector | 15 | 1 | 8.7% | 100.0% | 1.1% |
| DYNAMIC | 15 | equal | equity_global_sector | 16 | 1 | 11.0% | 100.0% | -3.1% |
| DYNAMIC | 15 | equal | equity_global_sector | 17 | 1 | 12.8% | 100.0% | 2.1% |
| DYNAMIC | 15 | equal | equity_global_sector | 18 | 1 | 10.6% | 100.0% | 2.4% |
| DYNAMIC | 15 | equal | equity_global_sector | 19 | 1 | 15.0% | 100.0% | -5.9% |
| DYNAMIC | 15 | equal | equity_global_sector | 20 | 1 | 13.3% | 100.0% | -13.3% |
| DYNAMIC | 15 | equal | equity_global_sector | 21 | 1 | 14.3% | 100.0% | -11.9% |
| DYNAMIC | 15 | equal | equity_global_sector | 22 | 1 | 15.0% | 100.0% | -14.2% |
| DYNAMIC | 15 | equal | equity_global_sector | 23 | 1 | 28.4% | 100.0% | -4.4% |
| DYNAMIC | 15 | equal | equity_global_sector | 24 | 1 | 34.2% | 100.0% | -4.2% |
| DYNAMIC | 15 | equal | equity_global_sector | 25 | 1 | 29.7% | 100.0% | -10.8% |
| DYNAMIC | 15 | equal | equity_global_sector | 26 | 1 | 34.6% | 100.0% | -7.7% |
| DYNAMIC | 15 | equal | equity_global_sector | 27 | 1 | 36.9% | 100.0% | -6.7% |
| DYNAMIC | 15 | equal | equity_global_sector | 28 | 1 | 37.6% | 100.0% | -9.1% |
| DYNAMIC | 15 | equal | equity_global_sector | 29 | 1 | 27.6% | 100.0% | -12.9% |
| DYNAMIC | 15 | equal | equity_global_sector | 30 | 1 | 33.5% | 100.0% | -14.5% |
| DYNAMIC | 15 | equal | equity_global_sector | 31 | 1 | 33.6% | 100.0% | -11.0% |
| DYNAMIC | 15 | equal | equity_global_sector | 32 | 1 | 43.4% | 100.0% | -6.9% |
| DYNAMIC | 15 | equal | equity_global_sector | 33 | 1 | 40.9% | 100.0% | -2.6% |
| DYNAMIC | 15 | equal | equity_global_sector | 34 | 1 | 40.2% | 100.0% | 1.2% |
| DYNAMIC | 15 | equal | equity_global_sector | 35 | 1 | 47.6% | 100.0% | 5.8% |
| DYNAMIC | 15 | equal | equity_global_sector | 36 | 1 | 50.2% | 100.0% | 19.9% |
| DYNAMIC | 15 | equal | geographic | 1 | 1 | -11.0% | 0.0% | -5.7% |
| DYNAMIC | 15 | equal | geographic | 2 | 1 | -10.1% | 0.0% | -3.6% |
| DYNAMIC | 15 | equal | geographic | 3 | 1 | -0.4% | 0.0% | -0.9% |
| DYNAMIC | 15 | equal | geographic | 4 | 1 | 6.6% | 100.0% | 4.8% |
| DYNAMIC | 15 | equal | geographic | 5 | 1 | 6.0% | 100.0% | 3.8% |
| DYNAMIC | 15 | equal | geographic | 6 | 1 | 13.5% | 100.0% | 11.4% |
| DYNAMIC | 15 | equal | geographic | 7 | 1 | 15.0% | 100.0% | 9.0% |
| DYNAMIC | 15 | equal | geographic | 8 | 1 | 18.7% | 100.0% | 12.4% |
| DYNAMIC | 15 | equal | geographic | 9 | 1 | 22.1% | 100.0% | 14.8% |
| DYNAMIC | 15 | equal | geographic | 10 | 1 | 29.3% | 100.0% | 24.1% |
| DYNAMIC | 15 | equal | geographic | 11 | 1 | 25.4% | 100.0% | 19.1% |
| DYNAMIC | 15 | equal | geographic | 12 | 1 | 28.5% | 100.0% | 20.1% |
| DYNAMIC | 15 | equal | geographic | 13 | 1 | 31.8% | 100.0% | 20.3% |
| DYNAMIC | 15 | equal | geographic | 14 | 1 | 36.8% | 100.0% | 22.4% |
| DYNAMIC | 15 | equal | geographic | 15 | 1 | 33.4% | 100.0% | 17.5% |
| DYNAMIC | 15 | equal | geographic | 16 | 1 | 31.4% | 100.0% | 13.7% |
| DYNAMIC | 15 | equal | geographic | 17 | 1 | 26.6% | 100.0% | 6.2% |
| DYNAMIC | 15 | equal | geographic | 18 | 1 | 22.6% | 100.0% | 1.2% |
| DYNAMIC | 15 | equal | geographic | 19 | 1 | 26.0% | 100.0% | 1.4% |
| DYNAMIC | 15 | equal | geographic | 20 | 1 | 28.3% | 100.0% | 3.2% |
| DYNAMIC | 15 | equal | geographic | 21 | 1 | 31.0% | 100.0% | 3.5% |
| DYNAMIC | 15 | equal | geographic | 22 | 1 | 33.8% | 100.0% | 3.6% |
| DYNAMIC | 15 | equal | geographic | 23 | 1 | 29.3% | 100.0% | -3.5% |
| DYNAMIC | 15 | equal | geographic | 24 | 1 | 36.8% | 100.0% | 2.0% |
| DYNAMIC | 15 | equal | geographic | 25 | 1 | 42.1% | 100.0% | -0.4% |
| DYNAMIC | 15 | equal | geographic | 26 | 1 | 37.7% | 100.0% | 1.6% |
| DYNAMIC | 15 | equal | geographic | 27 | 1 | 32.9% | 100.0% | -1.2% |
| DYNAMIC | 15 | equal | geographic | 28 | 1 | 39.1% | 100.0% | 4.6% |
| DYNAMIC | 15 | equal | geographic | 29 | 1 | 35.7% | 100.0% | 0.5% |
| DYNAMIC | 15 | equal | geographic | 30 | 1 | 30.2% | 100.0% | -4.3% |
| DYNAMIC | 15 | equal | geographic | 31 | 1 | 34.1% | 100.0% | -4.4% |
| DYNAMIC | 15 | equal | geographic | 32 | 1 | 26.8% | 100.0% | -12.7% |
| DYNAMIC | 15 | equal | geographic | 33 | 1 | 31.4% | 100.0% | -9.0% |
| DYNAMIC | 15 | equal | geographic | 34 | 1 | 31.1% | 100.0% | 1.1% |
| DYNAMIC | 15 | equal | geographic | 35 | 1 | 26.7% | 100.0% | -5.3% |
| DYNAMIC | 15 | equal | geographic | 36 | 1 | 17.9% | 100.0% | -4.6% |
| DYNAMIC | 15 | equal | leveraged_short | 1 | 111 | 8.0% | 47.7% | 7.1% |
| DYNAMIC | 15 | equal | leveraged_short | 2 | 110 | 446.8% | 54.5% | 445.0% |
| DYNAMIC | 15 | equal | leveraged_short | 3 | 109 | 1120.4% | 53.2% | 1117.4% |
| DYNAMIC | 15 | equal | leveraged_short | 4 | 108 | 658.9% | 58.3% | 655.1% |
| DYNAMIC | 15 | equal | leveraged_short | 5 | 107 | 644.3% | 61.7% | 639.6% |
| DYNAMIC | 15 | equal | leveraged_short | 6 | 106 | 269.6% | 54.7% | 263.9% |
| DYNAMIC | 15 | equal | leveraged_short | 7 | 105 | 225.7% | 57.1% | 219.1% |
| DYNAMIC | 15 | equal | leveraged_short | 8 | 104 | 304.1% | 56.7% | 296.7% |
| DYNAMIC | 15 | equal | leveraged_short | 9 | 103 | 220.9% | 58.3% | 212.4% |
| DYNAMIC | 15 | equal | leveraged_short | 10 | 102 | 206.6% | 57.8% | 197.1% |
| DYNAMIC | 15 | equal | leveraged_short | 11 | 101 | 246.2% | 58.4% | 235.2% |
| DYNAMIC | 15 | equal | leveraged_short | 12 | 100 | 191.4% | 58.0% | 179.1% |
| DYNAMIC | 15 | equal | leveraged_short | 13 | 99 | 502.0% | 58.6% | 488.7% |
| DYNAMIC | 15 | equal | leveraged_short | 14 | 98 | 1204.9% | 58.2% | 1190.4% |
| DYNAMIC | 15 | equal | leveraged_short | 15 | 97 | 941.6% | 56.7% | 925.9% |
| DYNAMIC | 15 | equal | leveraged_short | 16 | 96 | 887.1% | 56.2% | 870.1% |
| DYNAMIC | 15 | equal | leveraged_short | 17 | 95 | 1057.4% | 55.8% | 1038.9% |
| DYNAMIC | 15 | equal | leveraged_short | 18 | 94 | 1188.6% | 58.5% | 1168.5% |
| DYNAMIC | 15 | equal | leveraged_short | 19 | 93 | 1771.5% | 61.3% | 1749.7% |
| DYNAMIC | 15 | equal | leveraged_short | 20 | 92 | 3240.3% | 62.0% | 3217.2% |
| DYNAMIC | 15 | equal | leveraged_short | 21 | 91 | 3774.4% | 63.7% | 3750.3% |
| DYNAMIC | 15 | equal | leveraged_short | 22 | 90 | 3511.6% | 63.3% | 3486.7% |
| DYNAMIC | 15 | equal | leveraged_short | 23 | 89 | 2717.5% | 60.7% | 2691.5% |
| DYNAMIC | 15 | equal | leveraged_short | 24 | 88 | 2118.7% | 64.8% | 2091.5% |
| DYNAMIC | 15 | equal | leveraged_short | 25 | 87 | 779.9% | 67.8% | 751.7% |
| DYNAMIC | 15 | equal | leveraged_short | 26 | 86 | 1180.9% | 65.1% | 1151.9% |
| DYNAMIC | 15 | equal | leveraged_short | 27 | 85 | 2121.2% | 67.1% | 2091.2% |
| DYNAMIC | 15 | equal | leveraged_short | 28 | 84 | 1384.3% | 67.9% | 1353.4% |
| DYNAMIC | 15 | equal | leveraged_short | 29 | 83 | 543.4% | 66.3% | 511.7% |
| DYNAMIC | 15 | equal | leveraged_short | 30 | 82 | 353.5% | 69.5% | 320.4% |
| DYNAMIC | 15 | equal | leveraged_short | 31 | 81 | 373.5% | 63.0% | 339.3% |
| DYNAMIC | 15 | equal | leveraged_short | 32 | 80 | 413.5% | 63.7% | 378.4% |
| DYNAMIC | 15 | equal | leveraged_short | 33 | 79 | 192.9% | 65.8% | 156.6% |
| DYNAMIC | 15 | equal | leveraged_short | 34 | 78 | 168.6% | 65.4% | 131.3% |
| DYNAMIC | 15 | equal | leveraged_short | 35 | 77 | 180.7% | 66.2% | 141.9% |
| DYNAMIC | 15 | equal | leveraged_short | 36 | 76 | 254.8% | 73.7% | 214.6% |
| DYNAMIC | 15 | equal | mixed | 1 | 99 | 48.0% | 52.5% | 46.6% |
| DYNAMIC | 15 | equal | mixed | 2 | 99 | 46.7% | 56.6% | 44.3% |
| DYNAMIC | 15 | equal | mixed | 3 | 99 | 32.5% | 53.5% | 29.1% |
| DYNAMIC | 15 | equal | mixed | 4 | 99 | 31.6% | 49.5% | 27.1% |
| DYNAMIC | 15 | equal | mixed | 5 | 99 | 39.1% | 51.5% | 33.5% |
| DYNAMIC | 15 | equal | mixed | 6 | 99 | 49.6% | 50.5% | 43.0% |
| DYNAMIC | 15 | equal | mixed | 7 | 99 | 125.7% | 52.5% | 118.1% |
| DYNAMIC | 15 | equal | mixed | 8 | 99 | 151.4% | 58.6% | 142.8% |
| DYNAMIC | 15 | equal | mixed | 9 | 99 | 174.6% | 56.6% | 165.0% |
| DYNAMIC | 15 | equal | mixed | 10 | 99 | 189.6% | 57.6% | 179.2% |
| DYNAMIC | 15 | equal | mixed | 11 | 99 | 143.0% | 59.6% | 131.9% |
| DYNAMIC | 15 | equal | mixed | 12 | 99 | 136.8% | 56.6% | 124.9% |
| DYNAMIC | 15 | equal | mixed | 13 | 99 | 130.0% | 53.5% | 117.2% |
| DYNAMIC | 15 | equal | mixed | 14 | 99 | 130.4% | 52.5% | 117.1% |
| DYNAMIC | 15 | equal | mixed | 15 | 99 | 139.5% | 55.6% | 125.6% |
| DYNAMIC | 15 | equal | mixed | 16 | 99 | 151.8% | 49.5% | 137.2% |
| DYNAMIC | 15 | equal | mixed | 17 | 99 | 169.6% | 47.5% | 154.4% |
| DYNAMIC | 15 | equal | mixed | 18 | 99 | 162.7% | 43.4% | 147.0% |
| DYNAMIC | 15 | equal | mixed | 19 | 99 | 155.0% | 40.4% | 138.9% |
| DYNAMIC | 15 | equal | mixed | 20 | 99 | 160.2% | 42.4% | 143.6% |
| DYNAMIC | 15 | equal | mixed | 21 | 99 | 167.8% | 45.5% | 150.2% |
| DYNAMIC | 15 | equal | mixed | 22 | 99 | 178.2% | 48.5% | 159.6% |
| DYNAMIC | 15 | equal | mixed | 23 | 99 | 164.0% | 50.5% | 144.6% |
| DYNAMIC | 15 | equal | mixed | 24 | 99 | 152.2% | 55.6% | 132.2% |
| DYNAMIC | 15 | equal | mixed | 25 | 99 | 139.4% | 56.6% | 118.8% |
| DYNAMIC | 15 | equal | mixed | 26 | 99 | 151.2% | 56.6% | 129.3% |
| DYNAMIC | 15 | equal | mixed | 27 | 99 | 158.2% | 56.6% | 135.5% |
| DYNAMIC | 15 | equal | mixed | 28 | 99 | 160.9% | 54.5% | 137.3% |
| DYNAMIC | 15 | equal | mixed | 29 | 99 | 178.4% | 54.5% | 153.9% |
| DYNAMIC | 15 | equal | mixed | 30 | 99 | 126.1% | 53.5% | 101.1% |
| DYNAMIC | 15 | equal | mixed | 31 | 99 | 153.0% | 54.5% | 127.1% |
| DYNAMIC | 15 | equal | mixed | 32 | 99 | 170.4% | 56.6% | 143.2% |
| DYNAMIC | 15 | equal | mixed | 33 | 99 | 174.7% | 56.6% | 146.5% |
| DYNAMIC | 15 | equal | mixed | 34 | 99 | 160.8% | 58.6% | 131.3% |
| DYNAMIC | 15 | equal | mixed | 35 | 99 | 156.5% | 61.6% | 126.3% |
| DYNAMIC | 15 | equal | mixed | 36 | 99 | 151.8% | 61.6% | 120.6% |
| DYNAMIC | 15 | inverse_vol | bond | 1 | 1 | -0.3% | 0.0% | 2.3% |
| DYNAMIC | 15 | inverse_vol | bond | 2 | 1 | 0.9% | 100.0% | -1.6% |
| DYNAMIC | 15 | inverse_vol | bond | 3 | 1 | -0.1% | 0.0% | -4.5% |
| DYNAMIC | 15 | inverse_vol | bond | 4 | 1 | 1.1% | 100.0% | 2.2% |
| DYNAMIC | 15 | inverse_vol | bond | 5 | 1 | 2.2% | 100.0% | 1.1% |
| DYNAMIC | 15 | inverse_vol | bond | 6 | 1 | 2.9% | 100.0% | -4.6% |
| DYNAMIC | 15 | inverse_vol | bond | 7 | 1 | 2.6% | 100.0% | -4.6% |
| DYNAMIC | 15 | inverse_vol | bond | 8 | 1 | 6.4% | 100.0% | 9.2% |
| DYNAMIC | 15 | inverse_vol | bond | 9 | 1 | 6.1% | 100.0% | 12.4% |
| DYNAMIC | 15 | inverse_vol | bond | 10 | 1 | 4.9% | 100.0% | 2.4% |
| DYNAMIC | 15 | inverse_vol | bond | 11 | 1 | 8.4% | 100.0% | 10.3% |
| DYNAMIC | 15 | inverse_vol | bond | 12 | 1 | 6.5% | 100.0% | -1.2% |
| DYNAMIC | 15 | inverse_vol | bond | 13 | 1 | 6.0% | 100.0% | -5.8% |
| DYNAMIC | 15 | inverse_vol | bond | 14 | 1 | 5.2% | 100.0% | -4.1% |
| DYNAMIC | 15 | inverse_vol | bond | 15 | 1 | 4.4% | 100.0% | -13.4% |
| DYNAMIC | 15 | inverse_vol | bond | 16 | 1 | 2.6% | 100.0% | -16.4% |
| DYNAMIC | 15 | inverse_vol | bond | 17 | 1 | 3.3% | 100.0% | -19.5% |
| DYNAMIC | 15 | inverse_vol | bond | 18 | 1 | 2.1% | 100.0% | -19.6% |
| DYNAMIC | 15 | inverse_vol | bond | 19 | 1 | 2.0% | 100.0% | -25.6% |
| DYNAMIC | 15 | inverse_vol | bond | 20 | 1 | 3.7% | 100.0% | -21.4% |
| DYNAMIC | 15 | inverse_vol | bond | 21 | 1 | 3.1% | 100.0% | -19.8% |
| DYNAMIC | 15 | inverse_vol | bond | 22 | 1 | 4.4% | 100.0% | -15.6% |
| DYNAMIC | 15 | inverse_vol | bond | 23 | 1 | 9.2% | 100.0% | -2.0% |
| DYNAMIC | 15 | inverse_vol | bond | 24 | 1 | 9.7% | 100.0% | 10.0% |
| DYNAMIC | 15 | inverse_vol | bond | 25 | 1 | 7.9% | 100.0% | -3.0% |
| DYNAMIC | 15 | inverse_vol | bond | 26 | 1 | 6.4% | 100.0% | -3.2% |
| DYNAMIC | 15 | inverse_vol | bond | 27 | 1 | 10.0% | 100.0% | 1.4% |
| DYNAMIC | 15 | inverse_vol | bond | 28 | 1 | 13.2% | 100.0% | -1.4% |
| DYNAMIC | 15 | inverse_vol | bond | 29 | 1 | 14.0% | 100.0% | -6.2% |
| DYNAMIC | 15 | inverse_vol | bond | 30 | 1 | 14.4% | 100.0% | -7.2% |
| DYNAMIC | 15 | inverse_vol | bond | 31 | 1 | 14.3% | 100.0% | -5.9% |
| DYNAMIC | 15 | inverse_vol | bond | 32 | 1 | 16.1% | 100.0% | 7.0% |
| DYNAMIC | 15 | inverse_vol | bond | 33 | 1 | 14.7% | 100.0% | 0.2% |
| DYNAMIC | 15 | inverse_vol | bond | 34 | 1 | 16.6% | 100.0% | 1.1% |
| DYNAMIC | 15 | inverse_vol | bond | 35 | 1 | 17.6% | 100.0% | -1.2% |
| DYNAMIC | 15 | inverse_vol | bond | 36 | 1 | 18.4% | 100.0% | -3.6% |
| DYNAMIC | 15 | inverse_vol | commodity | 1 | 2 | 6.3% | 100.0% | 2.5% |
| DYNAMIC | 15 | inverse_vol | commodity | 2 | 2 | 15.9% | 100.0% | 6.2% |
| DYNAMIC | 15 | inverse_vol | commodity | 3 | 2 | 20.3% | 100.0% | 11.3% |
| DYNAMIC | 15 | inverse_vol | commodity | 4 | 2 | 26.1% | 100.0% | 11.1% |
| DYNAMIC | 15 | inverse_vol | commodity | 5 | 2 | 20.7% | 100.0% | 5.5% |
| DYNAMIC | 15 | inverse_vol | commodity | 6 | 2 | 26.7% | 100.0% | 7.0% |
| DYNAMIC | 15 | inverse_vol | commodity | 7 | 2 | 24.5% | 100.0% | 6.5% |
| DYNAMIC | 15 | inverse_vol | commodity | 8 | 2 | 24.6% | 100.0% | 4.6% |
| DYNAMIC | 15 | inverse_vol | commodity | 9 | 2 | 24.0% | 100.0% | 6.5% |
| DYNAMIC | 15 | inverse_vol | commodity | 10 | 2 | 20.7% | 100.0% | 8.3% |
| DYNAMIC | 15 | inverse_vol | commodity | 11 | 2 | 12.8% | 50.0% | 7.0% |
| DYNAMIC | 15 | inverse_vol | commodity | 12 | 2 | 17.0% | 100.0% | 10.6% |
| DYNAMIC | 15 | inverse_vol | commodity | 13 | 2 | 6.9% | 100.0% | 7.0% |
| DYNAMIC | 15 | inverse_vol | commodity | 14 | 2 | 10.7% | 100.0% | 5.5% |
| DYNAMIC | 15 | inverse_vol | commodity | 15 | 2 | 12.8% | 100.0% | 5.7% |
| DYNAMIC | 15 | inverse_vol | commodity | 16 | 2 | 10.0% | 100.0% | 0.8% |
| DYNAMIC | 15 | inverse_vol | commodity | 17 | 2 | 13.1% | 100.0% | 0.3% |
| DYNAMIC | 15 | inverse_vol | commodity | 18 | 2 | 16.0% | 100.0% | 1.0% |
| DYNAMIC | 15 | inverse_vol | commodity | 19 | 2 | 9.0% | 50.0% | -1.8% |
| DYNAMIC | 15 | inverse_vol | commodity | 20 | 2 | 6.9% | 50.0% | -5.6% |
| DYNAMIC | 15 | inverse_vol | commodity | 21 | 2 | 7.4% | 100.0% | 0.2% |
| DYNAMIC | 15 | inverse_vol | commodity | 22 | 2 | 7.5% | 100.0% | -4.0% |
| DYNAMIC | 15 | inverse_vol | commodity | 23 | 2 | 10.7% | 100.0% | -2.8% |
| DYNAMIC | 15 | inverse_vol | commodity | 24 | 2 | 9.3% | 50.0% | -5.4% |
| DYNAMIC | 15 | inverse_vol | commodity | 25 | 2 | 14.4% | 100.0% | -2.9% |
| DYNAMIC | 15 | inverse_vol | commodity | 26 | 2 | 9.4% | 50.0% | -9.2% |
| DYNAMIC | 15 | inverse_vol | commodity | 27 | 2 | 85.4% | 100.0% | 63.7% |
| DYNAMIC | 15 | inverse_vol | commodity | 28 | 2 | 79.6% | 100.0% | 56.1% |
| DYNAMIC | 15 | inverse_vol | commodity | 29 | 2 | 83.2% | 100.0% | 56.3% |
| DYNAMIC | 15 | inverse_vol | commodity | 30 | 2 | 71.4% | 100.0% | 42.8% |
| DYNAMIC | 15 | inverse_vol | commodity | 31 | 2 | 72.4% | 100.0% | 42.8% |
| DYNAMIC | 15 | inverse_vol | commodity | 32 | 2 | 57.9% | 100.0% | 28.0% |
| DYNAMIC | 15 | inverse_vol | commodity | 33 | 2 | 56.3% | 100.0% | 23.9% |
| DYNAMIC | 15 | inverse_vol | commodity | 34 | 2 | 51.4% | 50.0% | 22.3% |
| DYNAMIC | 15 | inverse_vol | commodity | 35 | 2 | 50.3% | 50.0% | 14.7% |
| DYNAMIC | 15 | inverse_vol | commodity | 36 | 2 | 50.5% | 100.0% | 13.9% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 1 | 6 | -1.6% | 50.0% | 1.6% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 2 | 6 | -2.8% | 33.3% | -3.3% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 3 | 6 | -1.3% | 50.0% | -2.7% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 4 | 6 | -1.3% | 50.0% | -2.7% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 5 | 6 | 11.1% | 66.7% | 6.2% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 6 | 6 | -1.0% | 50.0% | -7.7% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 7 | 6 | 1.5% | 66.7% | -7.2% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 8 | 6 | 1.7% | 66.7% | -8.3% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 9 | 6 | 0.1% | 50.0% | -9.0% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 10 | 6 | -0.9% | 66.7% | -9.5% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 11 | 6 | -0.6% | 66.7% | -6.5% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 12 | 6 | -0.4% | 66.7% | -10.1% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 13 | 6 | -1.1% | 66.7% | -10.6% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 14 | 6 | -3.9% | 50.0% | -14.7% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 15 | 6 | 8.0% | 66.7% | -4.1% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 16 | 6 | 9.5% | 66.7% | -5.6% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 17 | 6 | 10.3% | 66.7% | -5.2% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 18 | 6 | -2.1% | 66.7% | -15.7% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 19 | 6 | 0.0% | 66.7% | -18.6% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 20 | 6 | -1.5% | 66.7% | -23.0% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 21 | 6 | 0.9% | 66.7% | -18.7% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 22 | 6 | 4.1% | 66.7% | -19.2% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 23 | 6 | 6.1% | 66.7% | -18.4% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 24 | 6 | 7.2% | 66.7% | -18.8% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 25 | 6 | 9.4% | 66.7% | -19.3% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 26 | 6 | 11.6% | 66.7% | -17.3% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 27 | 6 | 14.2% | 66.7% | -16.3% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 28 | 6 | 16.7% | 66.7% | -15.0% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 29 | 6 | 15.9% | 66.7% | -11.1% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 30 | 6 | 20.7% | 66.7% | -9.3% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 31 | 6 | 24.2% | 66.7% | -6.4% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 32 | 6 | 28.3% | 66.7% | -3.7% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 33 | 6 | 26.8% | 66.7% | -4.8% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 34 | 6 | 28.8% | 66.7% | -3.6% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 35 | 6 | 30.3% | 66.7% | -3.3% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 36 | 6 | 32.4% | 66.7% | -1.7% |
| DYNAMIC | 15 | inverse_vol | geographic | 1 | 3 | -0.8% | 33.3% | -2.2% |
| DYNAMIC | 15 | inverse_vol | geographic | 2 | 3 | 1.5% | 66.7% | 0.8% |
| DYNAMIC | 15 | inverse_vol | geographic | 3 | 3 | -2.3% | 33.3% | -2.0% |
| DYNAMIC | 15 | inverse_vol | geographic | 4 | 3 | 0.1% | 33.3% | -3.1% |
| DYNAMIC | 15 | inverse_vol | geographic | 5 | 3 | -0.1% | 33.3% | -3.3% |
| DYNAMIC | 15 | inverse_vol | geographic | 6 | 3 | 2.9% | 100.0% | -0.3% |
| DYNAMIC | 15 | inverse_vol | geographic | 7 | 3 | 7.5% | 66.7% | 2.2% |
| DYNAMIC | 15 | inverse_vol | geographic | 8 | 3 | 8.6% | 66.7% | 5.5% |
| DYNAMIC | 15 | inverse_vol | geographic | 9 | 3 | 7.6% | 66.7% | 7.2% |
| DYNAMIC | 15 | inverse_vol | geographic | 10 | 3 | 7.8% | 66.7% | 3.3% |
| DYNAMIC | 15 | inverse_vol | geographic | 11 | 3 | 4.0% | 66.7% | -0.6% |
| DYNAMIC | 15 | inverse_vol | geographic | 12 | 3 | 1.8% | 66.7% | -1.3% |
| DYNAMIC | 15 | inverse_vol | geographic | 13 | 3 | -8.9% | 33.3% | -6.9% |
| DYNAMIC | 15 | inverse_vol | geographic | 14 | 3 | -7.5% | 33.3% | -9.5% |
| DYNAMIC | 15 | inverse_vol | geographic | 15 | 3 | -5.1% | 33.3% | -10.0% |
| DYNAMIC | 15 | inverse_vol | geographic | 16 | 3 | -3.0% | 33.3% | -7.9% |
| DYNAMIC | 15 | inverse_vol | geographic | 17 | 3 | -1.6% | 33.3% | -12.0% |
| DYNAMIC | 15 | inverse_vol | geographic | 18 | 3 | -5.7% | 33.3% | -18.5% |
| DYNAMIC | 15 | inverse_vol | geographic | 19 | 3 | -7.3% | 33.3% | -18.5% |
| DYNAMIC | 15 | inverse_vol | geographic | 20 | 3 | -7.1% | 0.0% | -20.6% |
| DYNAMIC | 15 | inverse_vol | geographic | 21 | 3 | -0.4% | 33.3% | -20.0% |
| DYNAMIC | 15 | inverse_vol | geographic | 22 | 3 | 2.4% | 66.7% | -21.2% |
| DYNAMIC | 15 | inverse_vol | geographic | 23 | 3 | -0.2% | 66.7% | -24.2% |
| DYNAMIC | 15 | inverse_vol | geographic | 24 | 3 | 3.6% | 66.7% | -23.3% |
| DYNAMIC | 15 | inverse_vol | geographic | 25 | 3 | 7.3% | 66.7% | -21.4% |
| DYNAMIC | 15 | inverse_vol | geographic | 26 | 3 | 8.8% | 66.7% | -23.3% |
| DYNAMIC | 15 | inverse_vol | geographic | 27 | 3 | 10.3% | 66.7% | -19.8% |
| DYNAMIC | 15 | inverse_vol | geographic | 28 | 3 | 13.2% | 66.7% | -20.4% |
| DYNAMIC | 15 | inverse_vol | geographic | 29 | 3 | 18.6% | 66.7% | -15.0% |
| DYNAMIC | 15 | inverse_vol | geographic | 30 | 3 | 20.0% | 66.7% | -17.6% |
| DYNAMIC | 15 | inverse_vol | geographic | 31 | 3 | 18.2% | 66.7% | -15.8% |
| DYNAMIC | 15 | inverse_vol | geographic | 32 | 3 | 23.5% | 100.0% | -12.2% |
| DYNAMIC | 15 | inverse_vol | geographic | 33 | 3 | 24.8% | 100.0% | -11.3% |
| DYNAMIC | 15 | inverse_vol | geographic | 34 | 3 | 27.8% | 100.0% | -7.2% |
| DYNAMIC | 15 | inverse_vol | geographic | 35 | 3 | 24.1% | 100.0% | -9.1% |
| DYNAMIC | 15 | inverse_vol | geographic | 36 | 3 | 20.9% | 100.0% | -8.2% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 1 | 84 | -0.3% | 45.2% | -1.0% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 2 | 83 | 250.8% | 55.4% | 248.8% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 3 | 82 | 738.9% | 54.9% | 735.6% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 4 | 81 | 430.6% | 55.6% | 426.4% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 5 | 81 | 437.6% | 65.4% | 432.8% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 6 | 80 | 212.8% | 60.0% | 206.8% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 7 | 79 | 144.7% | 64.6% | 137.1% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 8 | 78 | 244.6% | 59.0% | 236.1% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 9 | 77 | 190.8% | 57.1% | 181.7% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 10 | 76 | 199.9% | 61.8% | 189.9% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 11 | 75 | 222.3% | 61.3% | 210.8% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 12 | 74 | 194.6% | 62.2% | 182.0% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 13 | 73 | 311.4% | 57.5% | 297.2% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 14 | 72 | 761.2% | 55.6% | 745.6% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 15 | 71 | 600.1% | 59.2% | 583.5% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 16 | 70 | 568.9% | 60.0% | 550.9% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 17 | 69 | 671.7% | 60.9% | 652.6% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 18 | 68 | 684.3% | 67.6% | 663.7% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 19 | 67 | 956.2% | 55.2% | 933.9% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 20 | 66 | 1867.1% | 60.6% | 1843.6% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 21 | 65 | 2211.1% | 56.9% | 2186.4% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 22 | 64 | 2145.6% | 64.1% | 2120.1% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 23 | 63 | 1646.9% | 65.1% | 1620.8% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 24 | 62 | 1394.8% | 66.1% | 1367.3% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 25 | 61 | 516.9% | 68.9% | 488.8% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 26 | 60 | 663.7% | 68.3% | 635.0% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 27 | 59 | 1353.0% | 69.5% | 1323.6% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 28 | 58 | 928.7% | 63.8% | 899.1% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 29 | 57 | 385.3% | 61.4% | 354.7% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 30 | 56 | 255.2% | 66.1% | 223.6% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 31 | 55 | 235.9% | 61.8% | 202.9% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 32 | 54 | 305.4% | 63.0% | 272.0% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 33 | 53 | 150.9% | 62.3% | 115.6% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 34 | 52 | 156.4% | 65.4% | 120.1% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 35 | 51 | 225.0% | 66.7% | 187.5% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 36 | 50 | 292.1% | 70.0% | 253.1% |
| DYNAMIC | 15 | inverse_vol | mixed | 1 | 116 | 14.8% | 50.9% | 13.2% |
| DYNAMIC | 15 | inverse_vol | mixed | 2 | 116 | 12.3% | 51.7% | 10.1% |
| DYNAMIC | 15 | inverse_vol | mixed | 3 | 116 | 8.3% | 45.7% | 5.2% |
| DYNAMIC | 15 | inverse_vol | mixed | 4 | 116 | 7.7% | 50.0% | 3.6% |
| DYNAMIC | 15 | inverse_vol | mixed | 5 | 115 | 8.5% | 47.8% | 3.1% |
| DYNAMIC | 15 | inverse_vol | mixed | 6 | 115 | 9.5% | 53.9% | 3.5% |
| DYNAMIC | 15 | inverse_vol | mixed | 7 | 115 | 69.4% | 49.6% | 62.8% |
| DYNAMIC | 15 | inverse_vol | mixed | 8 | 115 | 74.1% | 48.7% | 66.4% |
| DYNAMIC | 15 | inverse_vol | mixed | 9 | 115 | 85.8% | 53.9% | 76.5% |
| DYNAMIC | 15 | inverse_vol | mixed | 10 | 115 | 98.8% | 56.5% | 88.6% |
| DYNAMIC | 15 | inverse_vol | mixed | 11 | 115 | 83.5% | 60.0% | 72.3% |
| DYNAMIC | 15 | inverse_vol | mixed | 12 | 115 | 86.5% | 59.1% | 74.5% |
| DYNAMIC | 15 | inverse_vol | mixed | 13 | 115 | 83.5% | 58.3% | 70.5% |
| DYNAMIC | 15 | inverse_vol | mixed | 14 | 115 | 73.3% | 60.0% | 59.7% |
| DYNAMIC | 15 | inverse_vol | mixed | 15 | 115 | 72.5% | 59.1% | 58.3% |
| DYNAMIC | 15 | inverse_vol | mixed | 16 | 115 | 70.6% | 57.4% | 55.5% |
| DYNAMIC | 15 | inverse_vol | mixed | 17 | 115 | 74.6% | 50.4% | 58.7% |
| DYNAMIC | 15 | inverse_vol | mixed | 18 | 115 | 80.3% | 53.9% | 63.6% |
| DYNAMIC | 15 | inverse_vol | mixed | 19 | 115 | 90.5% | 56.5% | 73.1% |
| DYNAMIC | 15 | inverse_vol | mixed | 20 | 115 | 94.8% | 53.9% | 76.7% |
| DYNAMIC | 15 | inverse_vol | mixed | 21 | 115 | 95.7% | 53.9% | 76.8% |
| DYNAMIC | 15 | inverse_vol | mixed | 22 | 115 | 101.8% | 60.0% | 82.0% |
| DYNAMIC | 15 | inverse_vol | mixed | 23 | 115 | 101.0% | 60.9% | 80.1% |
| DYNAMIC | 15 | inverse_vol | mixed | 24 | 115 | 99.7% | 63.5% | 78.0% |
| DYNAMIC | 15 | inverse_vol | mixed | 25 | 115 | 93.4% | 63.5% | 70.9% |
| DYNAMIC | 15 | inverse_vol | mixed | 26 | 115 | 101.3% | 59.1% | 77.7% |
| DYNAMIC | 15 | inverse_vol | mixed | 27 | 115 | 103.5% | 63.5% | 78.9% |
| DYNAMIC | 15 | inverse_vol | mixed | 28 | 115 | 109.9% | 66.1% | 84.2% |
| DYNAMIC | 15 | inverse_vol | mixed | 29 | 115 | 101.1% | 63.5% | 74.4% |
| DYNAMIC | 15 | inverse_vol | mixed | 30 | 115 | 106.7% | 63.5% | 79.3% |
| DYNAMIC | 15 | inverse_vol | mixed | 31 | 115 | 124.5% | 67.8% | 96.1% |
| DYNAMIC | 15 | inverse_vol | mixed | 32 | 115 | 142.8% | 65.2% | 112.7% |
| DYNAMIC | 15 | inverse_vol | mixed | 33 | 115 | 130.8% | 70.4% | 100.2% |
| DYNAMIC | 15 | inverse_vol | mixed | 34 | 115 | 128.8% | 71.3% | 96.9% |
| DYNAMIC | 15 | inverse_vol | mixed | 35 | 115 | 124.5% | 69.6% | 91.6% |
| DYNAMIC | 15 | inverse_vol | mixed | 36 | 115 | 121.5% | 69.6% | 87.8% |
| DYNAMIC | 15 | inverse_vol | thematic | 1 | 1 | -1.9% | 0.0% | -4.7% |
| DYNAMIC | 15 | inverse_vol | thematic | 2 | 1 | -0.1% | 0.0% | -7.4% |
| DYNAMIC | 15 | inverse_vol | thematic | 3 | 1 | -2.7% | 0.0% | -11.5% |
| DYNAMIC | 15 | inverse_vol | thematic | 4 | 1 | 3.8% | 100.0% | -6.4% |
| DYNAMIC | 15 | inverse_vol | thematic | 5 | 1 | -1.4% | 0.0% | -12.5% |
| DYNAMIC | 15 | inverse_vol | thematic | 6 | 1 | 0.8% | 100.0% | -12.8% |
| DYNAMIC | 15 | inverse_vol | thematic | 7 | 1 | -2.5% | 0.0% | -11.2% |
| DYNAMIC | 15 | inverse_vol | thematic | 8 | 1 | 2.7% | 100.0% | -12.0% |
| DYNAMIC | 15 | inverse_vol | thematic | 9 | 1 | 6.3% | 100.0% | -5.7% |
| DYNAMIC | 15 | inverse_vol | thematic | 10 | 1 | 2.8% | 100.0% | -13.6% |
| DYNAMIC | 15 | inverse_vol | thematic | 11 | 1 | -7.1% | 0.0% | -18.2% |
| DYNAMIC | 15 | inverse_vol | thematic | 12 | 1 | -7.7% | 0.0% | -15.3% |
| DYNAMIC | 15 | inverse_vol | thematic | 13 | 1 | -8.7% | 0.0% | -18.5% |
| DYNAMIC | 15 | inverse_vol | thematic | 14 | 1 | -16.5% | 0.0% | -17.4% |
| DYNAMIC | 15 | inverse_vol | thematic | 15 | 1 | -17.6% | 0.0% | -19.0% |
| DYNAMIC | 15 | inverse_vol | thematic | 16 | 1 | -22.5% | 0.0% | -15.6% |
| DYNAMIC | 15 | inverse_vol | thematic | 17 | 1 | -16.0% | 0.0% | -15.7% |
| DYNAMIC | 15 | inverse_vol | thematic | 18 | 1 | -18.8% | 0.0% | -14.1% |
| DYNAMIC | 15 | inverse_vol | thematic | 19 | 1 | -25.7% | 0.0% | -12.1% |
| DYNAMIC | 15 | inverse_vol | thematic | 20 | 1 | -27.8% | 0.0% | -19.7% |
| DYNAMIC | 15 | inverse_vol | thematic | 21 | 1 | -25.5% | 0.0% | -25.0% |
| DYNAMIC | 15 | inverse_vol | thematic | 22 | 1 | -29.4% | 0.0% | -24.4% |
| DYNAMIC | 15 | inverse_vol | thematic | 23 | 1 | -21.6% | 0.0% | -23.7% |
| DYNAMIC | 15 | inverse_vol | thematic | 24 | 1 | -23.1% | 0.0% | -21.8% |
| DYNAMIC | 15 | inverse_vol | thematic | 25 | 1 | -19.3% | 0.0% | -21.3% |
| DYNAMIC | 15 | inverse_vol | thematic | 26 | 1 | -20.2% | 0.0% | -23.8% |
| DYNAMIC | 15 | inverse_vol | thematic | 27 | 1 | -18.7% | 0.0% | -21.2% |
| DYNAMIC | 15 | inverse_vol | thematic | 28 | 1 | -16.0% | 0.0% | -24.4% |
| DYNAMIC | 15 | inverse_vol | thematic | 29 | 1 | -12.9% | 0.0% | -25.2% |
| DYNAMIC | 15 | inverse_vol | thematic | 30 | 1 | -18.1% | 0.0% | -27.1% |
| DYNAMIC | 15 | inverse_vol | thematic | 31 | 1 | -21.6% | 0.0% | -26.0% |
| DYNAMIC | 15 | inverse_vol | thematic | 32 | 1 | -26.0% | 0.0% | -27.7% |
| DYNAMIC | 15 | inverse_vol | thematic | 33 | 1 | -20.4% | 0.0% | -31.2% |
| DYNAMIC | 15 | inverse_vol | thematic | 34 | 1 | -16.8% | 0.0% | -33.0% |
| DYNAMIC | 15 | inverse_vol | thematic | 35 | 1 | -15.1% | 0.0% | -31.6% |
| DYNAMIC | 15 | inverse_vol | thematic | 36 | 1 | -10.0% | 0.0% | -31.6% |
| DYNAMIC PLUS | 5 | equal | commodity | 1 | 14 | 0.4% | 35.7% | -0.8% |
| DYNAMIC PLUS | 5 | equal | commodity | 2 | 14 | 0.5% | 42.9% | -2.6% |
| DYNAMIC PLUS | 5 | equal | commodity | 3 | 14 | 0.5% | 42.9% | -3.2% |
| DYNAMIC PLUS | 5 | equal | commodity | 4 | 14 | 0.6% | 42.9% | -4.7% |
| DYNAMIC PLUS | 5 | equal | commodity | 5 | 14 | 0.5% | 50.0% | -5.0% |
| DYNAMIC PLUS | 5 | equal | commodity | 6 | 14 | 95.8% | 57.1% | 89.9% |
| DYNAMIC PLUS | 5 | equal | commodity | 7 | 14 | 1.7% | 57.1% | -5.7% |
| DYNAMIC PLUS | 5 | equal | commodity | 8 | 14 | -2.0% | 42.9% | -8.1% |
| DYNAMIC PLUS | 5 | equal | commodity | 9 | 14 | -0.4% | 57.1% | -7.8% |
| DYNAMIC PLUS | 5 | equal | commodity | 10 | 14 | -1.2% | 57.1% | -8.9% |
| DYNAMIC PLUS | 5 | equal | commodity | 11 | 14 | -1.5% | 57.1% | -9.4% |
| DYNAMIC PLUS | 5 | equal | commodity | 12 | 14 | -0.1% | 57.1% | -8.9% |
| DYNAMIC PLUS | 5 | equal | commodity | 13 | 14 | -0.7% | 57.1% | -10.1% |
| DYNAMIC PLUS | 5 | equal | commodity | 14 | 14 | -2.4% | 50.0% | -11.2% |
| DYNAMIC PLUS | 5 | equal | commodity | 15 | 14 | -2.5% | 57.1% | -13.4% |
| DYNAMIC PLUS | 5 | equal | commodity | 16 | 14 | 97.0% | 57.1% | 86.2% |
| DYNAMIC PLUS | 5 | equal | commodity | 17 | 14 | 92.6% | 57.1% | 80.4% |
| DYNAMIC PLUS | 5 | equal | commodity | 18 | 14 | 97.6% | 57.1% | 85.5% |
| DYNAMIC PLUS | 5 | equal | commodity | 19 | 14 | -10.4% | 35.7% | -21.8% |
| DYNAMIC PLUS | 5 | equal | commodity | 20 | 14 | -11.5% | 28.6% | -22.9% |
| DYNAMIC PLUS | 5 | equal | commodity | 21 | 14 | -12.4% | 28.6% | -24.2% |
| DYNAMIC PLUS | 5 | equal | commodity | 22 | 14 | -12.1% | 14.3% | -23.7% |
| DYNAMIC PLUS | 5 | equal | commodity | 23 | 14 | -15.0% | 14.3% | -27.4% |
| DYNAMIC PLUS | 5 | equal | commodity | 24 | 14 | -16.4% | 7.1% | -28.4% |
| DYNAMIC PLUS | 5 | equal | commodity | 25 | 14 | -17.7% | 14.3% | -29.3% |
| DYNAMIC PLUS | 5 | equal | commodity | 26 | 14 | -18.1% | 14.3% | -29.9% |
| DYNAMIC PLUS | 5 | equal | commodity | 27 | 14 | -19.7% | 7.1% | -31.7% |
| DYNAMIC PLUS | 5 | equal | commodity | 28 | 14 | -20.7% | 7.1% | -32.2% |
| DYNAMIC PLUS | 5 | equal | commodity | 29 | 14 | -21.2% | 7.1% | -33.3% |
| DYNAMIC PLUS | 5 | equal | commodity | 30 | 14 | -23.4% | 7.1% | -36.8% |
| DYNAMIC PLUS | 5 | equal | commodity | 31 | 14 | -23.4% | 14.3% | -38.7% |
| DYNAMIC PLUS | 5 | equal | commodity | 32 | 14 | -25.8% | 0.0% | -42.4% |
| DYNAMIC PLUS | 5 | equal | commodity | 33 | 14 | -25.3% | 7.1% | -42.5% |
| DYNAMIC PLUS | 5 | equal | commodity | 34 | 14 | -24.8% | 7.1% | -42.8% |
| DYNAMIC PLUS | 5 | equal | commodity | 35 | 14 | -24.9% | 7.1% | -44.7% |
| DYNAMIC PLUS | 5 | equal | commodity | 36 | 14 | -24.5% | 14.3% | -45.5% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 1 | 4 | -4.2% | 25.0% | -2.2% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 2 | 4 | -7.0% | 25.0% | -4.0% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 3 | 4 | -4.9% | 25.0% | -4.9% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 4 | 4 | -10.0% | 25.0% | -13.7% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 5 | 4 | -8.1% | 25.0% | -16.5% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 6 | 4 | -6.3% | 50.0% | -16.0% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 7 | 4 | -6.8% | 50.0% | -15.6% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 8 | 4 | -3.6% | 75.0% | -17.5% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 9 | 4 | -1.6% | 50.0% | -18.2% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 10 | 4 | -0.7% | 50.0% | -19.0% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 11 | 4 | -5.5% | 50.0% | -25.0% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 12 | 4 | -6.7% | 50.0% | -29.2% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 13 | 4 | -11.0% | 50.0% | -33.1% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 14 | 4 | -12.1% | 50.0% | -32.3% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 15 | 4 | -9.8% | 50.0% | -31.4% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 16 | 4 | -13.7% | 25.0% | -32.1% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 17 | 4 | -17.4% | 25.0% | -36.3% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 18 | 4 | -17.9% | 25.0% | -38.4% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 19 | 4 | -20.8% | 0.0% | -40.0% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 20 | 4 | -22.7% | 0.0% | -44.6% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 21 | 4 | -20.0% | 0.0% | -38.7% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 22 | 4 | -19.0% | 0.0% | -41.7% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 23 | 4 | -19.8% | 0.0% | -40.5% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 24 | 4 | -23.4% | 0.0% | -45.3% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 25 | 4 | -23.4% | 0.0% | -42.3% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 26 | 4 | -21.9% | 0.0% | -37.9% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 27 | 4 | -19.9% | 0.0% | -36.3% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 28 | 4 | -21.8% | 0.0% | -44.2% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 29 | 4 | -22.7% | 0.0% | -43.2% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 30 | 4 | -24.2% | 0.0% | -46.4% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 31 | 4 | -22.2% | 0.0% | -42.8% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 32 | 4 | -20.8% | 0.0% | -42.1% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 33 | 4 | -17.7% | 25.0% | -42.2% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 34 | 4 | -18.2% | 50.0% | -44.5% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 35 | 4 | -18.1% | 50.0% | -46.3% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 36 | 4 | -18.7% | 50.0% | -50.0% |
| DYNAMIC PLUS | 5 | equal | geographic | 1 | 10 | -1.4% | 40.0% | -2.7% |
| DYNAMIC PLUS | 5 | equal | geographic | 2 | 10 | 1.1% | 40.0% | -1.1% |
| DYNAMIC PLUS | 5 | equal | geographic | 3 | 10 | 1.3% | 60.0% | -1.8% |
| DYNAMIC PLUS | 5 | equal | geographic | 4 | 10 | 2.1% | 70.0% | -2.8% |
| DYNAMIC PLUS | 5 | equal | geographic | 5 | 10 | 1232.7% | 70.0% | 1226.8% |
| DYNAMIC PLUS | 5 | equal | geographic | 6 | 10 | 5.5% | 60.0% | -1.8% |
| DYNAMIC PLUS | 5 | equal | geographic | 7 | 10 | 5.2% | 70.0% | -1.8% |
| DYNAMIC PLUS | 5 | equal | geographic | 8 | 10 | 1.7% | 60.0% | -5.8% |
| DYNAMIC PLUS | 5 | equal | geographic | 9 | 10 | 5.4% | 50.0% | -4.4% |
| DYNAMIC PLUS | 5 | equal | geographic | 10 | 10 | 8.1% | 60.0% | -4.1% |
| DYNAMIC PLUS | 5 | equal | geographic | 11 | 10 | 8.9% | 60.0% | -4.6% |
| DYNAMIC PLUS | 5 | equal | geographic | 12 | 10 | 7.0% | 50.0% | -7.7% |
| DYNAMIC PLUS | 5 | equal | geographic | 13 | 10 | 5.7% | 40.0% | -9.9% |
| DYNAMIC PLUS | 5 | equal | geographic | 14 | 10 | 6.3% | 50.0% | -9.6% |
| DYNAMIC PLUS | 5 | equal | geographic | 15 | 10 | 1334.9% | 50.0% | 1319.1% |
| DYNAMIC PLUS | 5 | equal | geographic | 16 | 10 | 1321.9% | 50.0% | 1304.0% |
| DYNAMIC PLUS | 5 | equal | geographic | 17 | 10 | 1390.9% | 50.0% | 1370.6% |
| DYNAMIC PLUS | 5 | equal | geographic | 18 | 10 | 6.6% | 60.0% | -15.7% |
| DYNAMIC PLUS | 5 | equal | geographic | 19 | 10 | 4.2% | 60.0% | -17.5% |
| DYNAMIC PLUS | 5 | equal | geographic | 20 | 10 | 6.0% | 50.0% | -15.5% |
| DYNAMIC PLUS | 5 | equal | geographic | 21 | 10 | 11.5% | 50.0% | -13.2% |
| DYNAMIC PLUS | 5 | equal | geographic | 22 | 10 | 12.4% | 60.0% | -13.8% |
| DYNAMIC PLUS | 5 | equal | geographic | 23 | 10 | 13.0% | 60.0% | -16.4% |
| DYNAMIC PLUS | 5 | equal | geographic | 24 | 10 | 18.9% | 70.0% | -12.8% |
| DYNAMIC PLUS | 5 | equal | geographic | 25 | 10 | 21.6% | 70.0% | -13.1% |
| DYNAMIC PLUS | 5 | equal | geographic | 26 | 10 | 18.0% | 70.0% | -15.2% |
| DYNAMIC PLUS | 5 | equal | geographic | 27 | 10 | 22.9% | 80.0% | -12.7% |
| DYNAMIC PLUS | 5 | equal | geographic | 28 | 10 | 23.0% | 70.0% | -12.0% |
| DYNAMIC PLUS | 5 | equal | geographic | 29 | 10 | 21.0% | 60.0% | -15.7% |
| DYNAMIC PLUS | 5 | equal | geographic | 30 | 10 | 23.8% | 60.0% | -14.2% |
| DYNAMIC PLUS | 5 | equal | geographic | 31 | 10 | 27.6% | 60.0% | -10.3% |
| DYNAMIC PLUS | 5 | equal | geographic | 32 | 10 | 29.4% | 70.0% | -11.5% |
| DYNAMIC PLUS | 5 | equal | geographic | 33 | 10 | 30.0% | 70.0% | -7.8% |
| DYNAMIC PLUS | 5 | equal | geographic | 34 | 10 | 32.4% | 70.0% | -5.9% |
| DYNAMIC PLUS | 5 | equal | geographic | 35 | 10 | 28.8% | 70.0% | -8.3% |
| DYNAMIC PLUS | 5 | equal | geographic | 36 | 10 | 25.3% | 70.0% | -12.2% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 1 | 140 | 1.3% | 48.6% | 0.5% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 2 | 139 | 37.2% | 47.5% | 35.5% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 3 | 138 | 1907.9% | 50.0% | 1905.1% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 4 | 137 | 869.4% | 45.3% | 866.2% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 5 | 136 | 1133.3% | 44.9% | 1129.1% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 6 | 135 | 445.9% | 45.2% | 440.7% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 7 | 134 | 546.7% | 49.3% | 540.7% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 8 | 133 | 1018.0% | 45.9% | 1010.5% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 9 | 132 | 786.4% | 53.0% | 778.2% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 10 | 131 | 809.1% | 48.1% | 800.0% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 11 | 130 | 882.8% | 50.8% | 872.6% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 12 | 129 | 642.8% | 49.6% | 631.8% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 13 | 128 | 609.9% | 51.6% | 597.7% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 14 | 127 | 2221.2% | 48.0% | 2207.8% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 15 | 126 | 1731.8% | 47.6% | 1716.9% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 16 | 125 | 1505.1% | 47.2% | 1488.8% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 17 | 124 | 1871.9% | 46.0% | 1854.6% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 18 | 123 | 1896.6% | 44.7% | 1878.1% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 19 | 122 | 2087.2% | 44.3% | 2067.0% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 20 | 121 | 4622.5% | 49.6% | 4600.7% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 21 | 120 | 5495.6% | 50.0% | 5472.6% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 22 | 119 | 5600.4% | 50.4% | 5576.2% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 23 | 118 | 4032.2% | 50.8% | 4007.4% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 24 | 117 | 3920.3% | 50.4% | 3894.2% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 25 | 116 | 1286.3% | 53.4% | 1259.2% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 26 | 115 | 1228.5% | 52.2% | 1200.3% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 27 | 114 | 3562.6% | 51.8% | 3533.6% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 28 | 113 | 2641.6% | 51.3% | 2611.9% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 29 | 112 | 1167.2% | 51.8% | 1136.6% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 30 | 111 | 888.2% | 51.4% | 856.4% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 31 | 110 | 824.9% | 48.2% | 792.2% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 32 | 109 | 1116.4% | 47.7% | 1082.4% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 33 | 108 | 703.2% | 48.1% | 667.9% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 34 | 107 | 679.3% | 46.7% | 642.8% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 35 | 106 | 751.3% | 50.0% | 713.8% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 36 | 105 | 961.7% | 53.3% | 923.4% |
| DYNAMIC PLUS | 5 | equal | mixed | 1 | 42 | 131.9% | 47.6% | 129.8% |
| DYNAMIC PLUS | 5 | equal | mixed | 2 | 42 | 0.3% | 50.0% | -3.3% |
| DYNAMIC PLUS | 5 | equal | mixed | 3 | 42 | 0.6% | 45.2% | -3.7% |
| DYNAMIC PLUS | 5 | equal | mixed | 4 | 42 | 2.8% | 52.4% | -3.6% |
| DYNAMIC PLUS | 5 | equal | mixed | 5 | 42 | 2.2% | 50.0% | -5.1% |
| DYNAMIC PLUS | 5 | equal | mixed | 6 | 42 | 2.1% | 47.6% | -6.2% |
| DYNAMIC PLUS | 5 | equal | mixed | 7 | 42 | 2.9% | 47.6% | -7.2% |
| DYNAMIC PLUS | 5 | equal | mixed | 8 | 42 | 4.1% | 40.5% | -6.0% |
| DYNAMIC PLUS | 5 | equal | mixed | 9 | 42 | 4.8% | 54.8% | -6.1% |
| DYNAMIC PLUS | 5 | equal | mixed | 10 | 42 | 138.5% | 52.4% | 126.7% |
| DYNAMIC PLUS | 5 | equal | mixed | 11 | 42 | 5.8% | 52.4% | -6.7% |
| DYNAMIC PLUS | 5 | equal | mixed | 12 | 42 | 158.7% | 52.4% | 144.7% |
| DYNAMIC PLUS | 5 | equal | mixed | 13 | 42 | 152.6% | 52.4% | 137.8% |
| DYNAMIC PLUS | 5 | equal | mixed | 14 | 42 | 5.6% | 45.2% | -10.4% |
| DYNAMIC PLUS | 5 | equal | mixed | 15 | 42 | 4.0% | 45.2% | -11.4% |
| DYNAMIC PLUS | 5 | equal | mixed | 16 | 42 | 2.5% | 35.7% | -13.6% |
| DYNAMIC PLUS | 5 | equal | mixed | 17 | 42 | 1.2% | 40.5% | -16.2% |
| DYNAMIC PLUS | 5 | equal | mixed | 18 | 42 | 1.4% | 35.7% | -16.1% |
| DYNAMIC PLUS | 5 | equal | mixed | 19 | 42 | 0.8% | 31.0% | -17.6% |
| DYNAMIC PLUS | 5 | equal | mixed | 20 | 42 | 2.8% | 35.7% | -15.3% |
| DYNAMIC PLUS | 5 | equal | mixed | 21 | 42 | 19.9% | 35.7% | 1.8% |
| DYNAMIC PLUS | 5 | equal | mixed | 22 | 42 | 19.4% | 33.3% | 0.5% |
| DYNAMIC PLUS | 5 | equal | mixed | 23 | 42 | 19.7% | 35.7% | -0.3% |
| DYNAMIC PLUS | 5 | equal | mixed | 24 | 42 | 20.1% | 35.7% | 0.3% |
| DYNAMIC PLUS | 5 | equal | mixed | 25 | 42 | 17.5% | 35.7% | -3.5% |
| DYNAMIC PLUS | 5 | equal | mixed | 26 | 42 | 21.1% | 35.7% | -1.3% |
| DYNAMIC PLUS | 5 | equal | mixed | 27 | 42 | 41.4% | 38.1% | 18.1% |
| DYNAMIC PLUS | 5 | equal | mixed | 28 | 42 | 188.2% | 42.9% | 163.3% |
| DYNAMIC PLUS | 5 | equal | mixed | 29 | 42 | 39.0% | 42.9% | 13.1% |
| DYNAMIC PLUS | 5 | equal | mixed | 30 | 42 | 38.1% | 42.9% | 12.2% |
| DYNAMIC PLUS | 5 | equal | mixed | 31 | 42 | 39.0% | 40.5% | 11.5% |
| DYNAMIC PLUS | 5 | equal | mixed | 32 | 42 | 193.1% | 42.9% | 165.2% |
| DYNAMIC PLUS | 5 | equal | mixed | 33 | 42 | 32.7% | 45.2% | 3.7% |
| DYNAMIC PLUS | 5 | equal | mixed | 34 | 42 | 29.1% | 47.6% | -0.6% |
| DYNAMIC PLUS | 5 | equal | mixed | 35 | 42 | 29.4% | 45.2% | -1.8% |
| DYNAMIC PLUS | 5 | equal | mixed | 36 | 42 | 28.3% | 47.6% | -4.0% |
| DYNAMIC PLUS | 5 | equal | thematic | 1 | 3 | 1.4% | 33.3% | -1.8% |
| DYNAMIC PLUS | 5 | equal | thematic | 2 | 3 | 3.8% | 66.7% | -1.8% |
| DYNAMIC PLUS | 5 | equal | thematic | 3 | 3 | 0.3% | 33.3% | -8.1% |
| DYNAMIC PLUS | 5 | equal | thematic | 4 | 3 | -1.1% | 66.7% | -11.6% |
| DYNAMIC PLUS | 5 | equal | thematic | 5 | 3 | 2.2% | 100.0% | -10.6% |
| DYNAMIC PLUS | 5 | equal | thematic | 6 | 3 | 1.4% | 33.3% | -13.1% |
| DYNAMIC PLUS | 5 | equal | thematic | 7 | 3 | 3.5% | 100.0% | -10.7% |
| DYNAMIC PLUS | 5 | equal | thematic | 8 | 3 | 6.4% | 66.7% | -8.5% |
| DYNAMIC PLUS | 5 | equal | thematic | 9 | 3 | 10.2% | 100.0% | -6.6% |
| DYNAMIC PLUS | 5 | equal | thematic | 10 | 3 | 7.6% | 100.0% | -8.0% |
| DYNAMIC PLUS | 5 | equal | thematic | 11 | 3 | 2.3% | 66.7% | -15.2% |
| DYNAMIC PLUS | 5 | equal | thematic | 12 | 3 | -1.8% | 33.3% | -15.4% |
| DYNAMIC PLUS | 5 | equal | thematic | 13 | 3 | -2.8% | 33.3% | -17.5% |
| DYNAMIC PLUS | 5 | equal | thematic | 14 | 3 | -10.4% | 0.0% | -21.0% |
| DYNAMIC PLUS | 5 | equal | thematic | 15 | 3 | -16.6% | 0.0% | -23.1% |
| DYNAMIC PLUS | 5 | equal | thematic | 16 | 3 | -21.0% | 0.0% | -25.6% |
| DYNAMIC PLUS | 5 | equal | thematic | 17 | 3 | -21.8% | 0.0% | -22.7% |
| DYNAMIC PLUS | 5 | equal | thematic | 18 | 3 | -20.5% | 0.0% | -22.4% |
| DYNAMIC PLUS | 5 | equal | thematic | 19 | 3 | -24.5% | 0.0% | -19.0% |
| DYNAMIC PLUS | 5 | equal | thematic | 20 | 3 | -25.7% | 0.0% | -21.3% |
| DYNAMIC PLUS | 5 | equal | thematic | 21 | 3 | -26.9% | 0.0% | -25.4% |
| DYNAMIC PLUS | 5 | equal | thematic | 22 | 3 | -30.3% | 0.0% | -26.6% |
| DYNAMIC PLUS | 5 | equal | thematic | 23 | 3 | -30.3% | 0.0% | -29.4% |
| DYNAMIC PLUS | 5 | equal | thematic | 24 | 3 | -29.2% | 0.0% | -32.3% |
| DYNAMIC PLUS | 5 | equal | thematic | 25 | 3 | -30.7% | 0.0% | -32.2% |
| DYNAMIC PLUS | 5 | equal | thematic | 26 | 3 | -30.6% | 0.0% | -36.3% |
| DYNAMIC PLUS | 5 | equal | thematic | 27 | 3 | -30.3% | 0.0% | -34.9% |
| DYNAMIC PLUS | 5 | equal | thematic | 28 | 3 | -27.1% | 0.0% | -34.5% |
| DYNAMIC PLUS | 5 | equal | thematic | 29 | 3 | -26.2% | 0.0% | -37.5% |
| DYNAMIC PLUS | 5 | equal | thematic | 30 | 3 | -25.7% | 0.0% | -36.8% |
| DYNAMIC PLUS | 5 | equal | thematic | 31 | 3 | -29.1% | 0.0% | -39.6% |
| DYNAMIC PLUS | 5 | equal | thematic | 32 | 3 | -31.2% | 0.0% | -40.7% |
| DYNAMIC PLUS | 5 | equal | thematic | 33 | 3 | -31.9% | 0.0% | -42.3% |
| DYNAMIC PLUS | 5 | equal | thematic | 34 | 3 | -27.9% | 0.0% | -41.5% |
| DYNAMIC PLUS | 5 | equal | thematic | 35 | 3 | -27.5% | 0.0% | -42.2% |
| DYNAMIC PLUS | 5 | equal | thematic | 36 | 3 | -24.9% | 0.0% | -44.6% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 1 | 14 | 0.4% | 35.7% | -0.8% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 2 | 14 | 0.5% | 42.9% | -2.6% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 3 | 14 | 0.5% | 42.9% | -3.2% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 4 | 14 | 0.6% | 42.9% | -4.7% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 5 | 14 | 0.5% | 50.0% | -5.0% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 6 | 14 | 95.8% | 57.1% | 89.9% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 7 | 14 | 1.7% | 57.1% | -5.7% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 8 | 14 | -2.0% | 42.9% | -8.1% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 9 | 14 | -0.4% | 57.1% | -7.8% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 10 | 14 | -1.2% | 57.1% | -8.9% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 11 | 14 | -1.5% | 57.1% | -9.4% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 12 | 14 | -0.1% | 57.1% | -8.9% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 13 | 14 | -0.7% | 57.1% | -10.1% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 14 | 14 | -2.4% | 50.0% | -11.2% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 15 | 14 | -2.5% | 57.1% | -13.4% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 16 | 14 | 97.0% | 57.1% | 86.2% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 17 | 14 | 92.6% | 57.1% | 80.4% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 18 | 14 | 97.6% | 57.1% | 85.5% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 19 | 14 | -10.4% | 35.7% | -21.8% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 20 | 14 | -11.5% | 28.6% | -22.9% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 21 | 14 | -12.4% | 28.6% | -24.2% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 22 | 14 | -12.1% | 14.3% | -23.7% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 23 | 14 | -15.0% | 14.3% | -27.4% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 24 | 14 | -16.4% | 7.1% | -28.4% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 25 | 14 | -17.7% | 14.3% | -29.3% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 26 | 14 | -18.1% | 14.3% | -29.9% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 27 | 14 | -19.7% | 7.1% | -31.7% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 28 | 14 | -20.7% | 7.1% | -32.2% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 29 | 14 | -21.2% | 7.1% | -33.3% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 30 | 14 | -23.4% | 7.1% | -36.8% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 31 | 14 | -23.4% | 14.3% | -38.7% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 32 | 14 | -25.8% | 0.0% | -42.4% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 33 | 14 | -25.3% | 7.1% | -42.5% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 34 | 14 | -24.8% | 7.1% | -42.8% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 35 | 14 | -24.9% | 7.1% | -44.7% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 36 | 14 | -24.5% | 14.3% | -45.5% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 1 | 4 | -4.2% | 25.0% | -2.2% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 2 | 4 | -7.0% | 25.0% | -4.0% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 3 | 4 | -4.9% | 25.0% | -4.9% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 4 | 4 | -10.0% | 25.0% | -13.7% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 5 | 4 | -8.1% | 25.0% | -16.5% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 6 | 4 | -6.3% | 50.0% | -16.0% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 7 | 4 | -6.8% | 50.0% | -15.6% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 8 | 4 | -3.6% | 75.0% | -17.5% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 9 | 4 | -1.6% | 50.0% | -18.2% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 10 | 4 | -0.7% | 50.0% | -19.0% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 11 | 4 | -5.5% | 50.0% | -25.0% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 12 | 4 | -6.7% | 50.0% | -29.2% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 13 | 4 | -11.0% | 50.0% | -33.1% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 14 | 4 | -12.1% | 50.0% | -32.3% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 15 | 4 | -9.8% | 50.0% | -31.4% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 16 | 4 | -13.7% | 25.0% | -32.1% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 17 | 4 | -17.4% | 25.0% | -36.3% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 18 | 4 | -17.9% | 25.0% | -38.4% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 19 | 4 | -20.8% | 0.0% | -40.0% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 20 | 4 | -22.7% | 0.0% | -44.6% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 21 | 4 | -20.0% | 0.0% | -38.7% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 22 | 4 | -19.0% | 0.0% | -41.7% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 23 | 4 | -19.8% | 0.0% | -40.5% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 24 | 4 | -23.4% | 0.0% | -45.3% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 25 | 4 | -23.4% | 0.0% | -42.3% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 26 | 4 | -21.9% | 0.0% | -37.9% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 27 | 4 | -19.9% | 0.0% | -36.3% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 28 | 4 | -21.8% | 0.0% | -44.2% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 29 | 4 | -22.7% | 0.0% | -43.2% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 30 | 4 | -24.2% | 0.0% | -46.4% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 31 | 4 | -22.2% | 0.0% | -42.8% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 32 | 4 | -20.8% | 0.0% | -42.1% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 33 | 4 | -17.7% | 25.0% | -42.2% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 34 | 4 | -18.2% | 50.0% | -44.5% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 35 | 4 | -18.1% | 50.0% | -46.3% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 36 | 4 | -18.7% | 50.0% | -50.0% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 1 | 10 | -1.4% | 40.0% | -2.7% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 2 | 10 | 1.1% | 40.0% | -1.1% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 3 | 10 | 1.3% | 60.0% | -1.8% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 4 | 10 | 2.1% | 70.0% | -2.8% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 5 | 10 | 1232.7% | 70.0% | 1226.8% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 6 | 10 | 5.5% | 60.0% | -1.8% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 7 | 10 | 5.2% | 70.0% | -1.8% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 8 | 10 | 1.7% | 60.0% | -5.8% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 9 | 10 | 5.4% | 50.0% | -4.4% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 10 | 10 | 8.1% | 60.0% | -4.1% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 11 | 10 | 8.9% | 60.0% | -4.6% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 12 | 10 | 7.0% | 50.0% | -7.7% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 13 | 10 | 5.7% | 40.0% | -9.9% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 14 | 10 | 6.3% | 50.0% | -9.6% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 15 | 10 | 1334.9% | 50.0% | 1319.1% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 16 | 10 | 1321.9% | 50.0% | 1304.0% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 17 | 10 | 1390.9% | 50.0% | 1370.6% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 18 | 10 | 6.6% | 60.0% | -15.7% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 19 | 10 | 4.2% | 60.0% | -17.5% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 20 | 10 | 6.0% | 50.0% | -15.5% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 21 | 10 | 11.5% | 50.0% | -13.2% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 22 | 10 | 12.4% | 60.0% | -13.8% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 23 | 10 | 13.0% | 60.0% | -16.4% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 24 | 10 | 18.9% | 70.0% | -12.8% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 25 | 10 | 21.6% | 70.0% | -13.1% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 26 | 10 | 18.0% | 70.0% | -15.2% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 27 | 10 | 22.9% | 80.0% | -12.7% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 28 | 10 | 23.0% | 70.0% | -12.0% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 29 | 10 | 21.0% | 60.0% | -15.7% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 30 | 10 | 23.8% | 60.0% | -14.2% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 31 | 10 | 27.6% | 60.0% | -10.3% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 32 | 10 | 29.4% | 70.0% | -11.5% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 33 | 10 | 30.0% | 70.0% | -7.8% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 34 | 10 | 32.4% | 70.0% | -5.9% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 35 | 10 | 28.8% | 70.0% | -8.3% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 36 | 10 | 25.3% | 70.0% | -12.2% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 1 | 140 | 1.3% | 48.6% | 0.5% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 2 | 139 | 37.2% | 47.5% | 35.5% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 3 | 138 | 1907.9% | 50.0% | 1905.1% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 4 | 137 | 869.4% | 45.3% | 866.2% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 5 | 136 | 1133.3% | 44.9% | 1129.1% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 6 | 135 | 445.9% | 45.2% | 440.7% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 7 | 134 | 546.7% | 49.3% | 540.7% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 8 | 133 | 1018.0% | 45.9% | 1010.5% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 9 | 132 | 786.4% | 53.0% | 778.2% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 10 | 131 | 809.1% | 48.1% | 800.0% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 11 | 130 | 882.8% | 50.8% | 872.6% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 12 | 129 | 642.8% | 49.6% | 631.8% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 13 | 128 | 609.9% | 51.6% | 597.7% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 14 | 127 | 2221.2% | 48.0% | 2207.8% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 15 | 126 | 1731.8% | 47.6% | 1716.9% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 16 | 125 | 1505.1% | 47.2% | 1488.8% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 17 | 124 | 1871.9% | 46.0% | 1854.6% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 18 | 123 | 1896.6% | 44.7% | 1878.1% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 19 | 122 | 2087.2% | 44.3% | 2067.0% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 20 | 121 | 4622.5% | 49.6% | 4600.7% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 21 | 120 | 5495.6% | 50.0% | 5472.6% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 22 | 119 | 5600.4% | 50.4% | 5576.2% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 23 | 118 | 4032.2% | 50.8% | 4007.4% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 24 | 117 | 3920.3% | 50.4% | 3894.2% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 25 | 116 | 1286.3% | 53.4% | 1259.2% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 26 | 115 | 1228.5% | 52.2% | 1200.3% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 27 | 114 | 3562.6% | 51.8% | 3533.6% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 28 | 113 | 2641.6% | 51.3% | 2611.9% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 29 | 112 | 1167.2% | 51.8% | 1136.6% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 30 | 111 | 888.2% | 51.4% | 856.4% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 31 | 110 | 824.9% | 48.2% | 792.2% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 32 | 109 | 1116.4% | 47.7% | 1082.4% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 33 | 108 | 703.2% | 48.1% | 667.9% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 34 | 107 | 679.3% | 46.7% | 642.8% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 35 | 106 | 751.3% | 50.0% | 713.8% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 36 | 105 | 961.7% | 53.3% | 923.4% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 1 | 42 | 131.9% | 47.6% | 129.8% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 2 | 42 | 0.3% | 50.0% | -3.3% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 3 | 42 | 0.6% | 45.2% | -3.7% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 4 | 42 | 2.8% | 52.4% | -3.6% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 5 | 42 | 2.2% | 50.0% | -5.1% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 6 | 42 | 2.1% | 47.6% | -6.2% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 7 | 42 | 2.9% | 47.6% | -7.2% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 8 | 42 | 4.1% | 40.5% | -6.0% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 9 | 42 | 4.8% | 54.8% | -6.1% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 10 | 42 | 138.5% | 52.4% | 126.7% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 11 | 42 | 5.8% | 52.4% | -6.7% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 12 | 42 | 158.7% | 52.4% | 144.7% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 13 | 42 | 152.6% | 52.4% | 137.8% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 14 | 42 | 5.6% | 45.2% | -10.4% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 15 | 42 | 4.0% | 45.2% | -11.4% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 16 | 42 | 2.5% | 35.7% | -13.6% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 17 | 42 | 1.2% | 40.5% | -16.2% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 18 | 42 | 1.4% | 35.7% | -16.1% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 19 | 42 | 0.8% | 31.0% | -17.6% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 20 | 42 | 2.8% | 35.7% | -15.3% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 21 | 42 | 19.9% | 35.7% | 1.8% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 22 | 42 | 19.4% | 33.3% | 0.5% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 23 | 42 | 19.7% | 35.7% | -0.3% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 24 | 42 | 20.1% | 35.7% | 0.3% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 25 | 42 | 17.5% | 35.7% | -3.5% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 26 | 42 | 21.1% | 35.7% | -1.3% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 27 | 42 | 41.4% | 38.1% | 18.1% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 28 | 42 | 188.2% | 42.9% | 163.3% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 29 | 42 | 39.0% | 42.9% | 13.1% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 30 | 42 | 38.1% | 42.9% | 12.2% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 31 | 42 | 39.0% | 40.5% | 11.5% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 32 | 42 | 193.1% | 42.9% | 165.2% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 33 | 42 | 32.7% | 45.2% | 3.7% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 34 | 42 | 29.1% | 47.6% | -0.6% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 35 | 42 | 29.4% | 45.2% | -1.8% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 36 | 42 | 28.3% | 47.6% | -4.0% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 1 | 3 | 1.4% | 33.3% | -1.8% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 2 | 3 | 3.8% | 66.7% | -1.8% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 3 | 3 | 0.3% | 33.3% | -8.1% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 4 | 3 | -1.1% | 66.7% | -11.6% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 5 | 3 | 2.2% | 100.0% | -10.6% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 6 | 3 | 1.4% | 33.3% | -13.1% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 7 | 3 | 3.5% | 100.0% | -10.7% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 8 | 3 | 6.4% | 66.7% | -8.5% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 9 | 3 | 10.2% | 100.0% | -6.6% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 10 | 3 | 7.6% | 100.0% | -8.0% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 11 | 3 | 2.3% | 66.7% | -15.2% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 12 | 3 | -1.8% | 33.3% | -15.4% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 13 | 3 | -2.8% | 33.3% | -17.5% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 14 | 3 | -10.4% | 0.0% | -21.0% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 15 | 3 | -16.6% | 0.0% | -23.1% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 16 | 3 | -21.0% | 0.0% | -25.6% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 17 | 3 | -21.8% | 0.0% | -22.7% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 18 | 3 | -20.5% | 0.0% | -22.4% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 19 | 3 | -24.5% | 0.0% | -19.0% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 20 | 3 | -25.7% | 0.0% | -21.3% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 21 | 3 | -26.9% | 0.0% | -25.4% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 22 | 3 | -30.3% | 0.0% | -26.6% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 23 | 3 | -30.3% | 0.0% | -29.4% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 24 | 3 | -29.2% | 0.0% | -32.3% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 25 | 3 | -30.7% | 0.0% | -32.2% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 26 | 3 | -30.6% | 0.0% | -36.3% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 27 | 3 | -30.3% | 0.0% | -34.9% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 28 | 3 | -27.1% | 0.0% | -34.5% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 29 | 3 | -26.2% | 0.0% | -37.5% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 30 | 3 | -25.7% | 0.0% | -36.8% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 31 | 3 | -29.1% | 0.0% | -39.6% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 32 | 3 | -31.2% | 0.0% | -40.7% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 33 | 3 | -31.9% | 0.0% | -42.3% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 34 | 3 | -27.9% | 0.0% | -41.5% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 35 | 3 | -27.5% | 0.0% | -42.2% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 36 | 3 | -24.9% | 0.0% | -44.6% |
| DYNAMIC PLUS | 10 | equal | bond | 1 | 1 | -0.1% | 0.0% | 2.6% |
| DYNAMIC PLUS | 10 | equal | bond | 2 | 1 | 1.8% | 100.0% | -0.7% |
| DYNAMIC PLUS | 10 | equal | bond | 3 | 1 | 0.6% | 100.0% | -3.9% |
| DYNAMIC PLUS | 10 | equal | bond | 4 | 1 | 2.3% | 100.0% | 3.3% |
| DYNAMIC PLUS | 10 | equal | bond | 5 | 1 | 3.4% | 100.0% | 2.3% |
| DYNAMIC PLUS | 10 | equal | bond | 6 | 1 | 4.6% | 100.0% | -2.9% |
| DYNAMIC PLUS | 10 | equal | bond | 7 | 1 | 4.8% | 100.0% | -2.4% |
| DYNAMIC PLUS | 10 | equal | bond | 8 | 1 | 9.6% | 100.0% | 12.4% |
| DYNAMIC PLUS | 10 | equal | bond | 9 | 1 | 9.3% | 100.0% | 15.6% |
| DYNAMIC PLUS | 10 | equal | bond | 10 | 1 | 7.2% | 100.0% | 4.7% |
| DYNAMIC PLUS | 10 | equal | bond | 11 | 1 | 11.6% | 100.0% | 13.5% |
| DYNAMIC PLUS | 10 | equal | bond | 12 | 1 | 9.7% | 100.0% | 2.0% |
| DYNAMIC PLUS | 10 | equal | bond | 13 | 1 | 9.3% | 100.0% | -2.4% |
| DYNAMIC PLUS | 10 | equal | bond | 14 | 1 | 9.5% | 100.0% | 0.2% |
| DYNAMIC PLUS | 10 | equal | bond | 15 | 1 | 8.8% | 100.0% | -9.0% |
| DYNAMIC PLUS | 10 | equal | bond | 16 | 1 | 6.3% | 100.0% | -12.8% |
| DYNAMIC PLUS | 10 | equal | bond | 17 | 1 | 7.6% | 100.0% | -15.2% |
| DYNAMIC PLUS | 10 | equal | bond | 18 | 1 | 5.9% | 100.0% | -15.8% |
| DYNAMIC PLUS | 10 | equal | bond | 19 | 1 | 5.9% | 100.0% | -21.7% |
| DYNAMIC PLUS | 10 | equal | bond | 20 | 1 | 7.8% | 100.0% | -17.3% |
| DYNAMIC PLUS | 10 | equal | bond | 21 | 1 | 7.1% | 100.0% | -15.8% |
| DYNAMIC PLUS | 10 | equal | bond | 22 | 1 | 9.4% | 100.0% | -10.7% |
| DYNAMIC PLUS | 10 | equal | bond | 23 | 1 | 15.4% | 100.0% | 4.2% |
| DYNAMIC PLUS | 10 | equal | bond | 24 | 1 | 15.4% | 100.0% | 15.7% |
| DYNAMIC PLUS | 10 | equal | bond | 25 | 1 | 14.1% | 100.0% | 3.1% |
| DYNAMIC PLUS | 10 | equal | bond | 26 | 1 | 13.0% | 100.0% | 3.3% |
| DYNAMIC PLUS | 10 | equal | bond | 27 | 1 | 16.4% | 100.0% | 7.8% |
| DYNAMIC PLUS | 10 | equal | bond | 28 | 1 | 21.3% | 100.0% | 6.8% |
| DYNAMIC PLUS | 10 | equal | bond | 29 | 1 | 21.7% | 100.0% | 1.5% |
| DYNAMIC PLUS | 10 | equal | bond | 30 | 1 | 22.4% | 100.0% | 0.8% |
| DYNAMIC PLUS | 10 | equal | bond | 31 | 1 | 22.5% | 100.0% | 2.3% |
| DYNAMIC PLUS | 10 | equal | bond | 32 | 1 | 24.4% | 100.0% | 15.4% |
| DYNAMIC PLUS | 10 | equal | bond | 33 | 1 | 22.6% | 100.0% | 8.1% |
| DYNAMIC PLUS | 10 | equal | bond | 34 | 1 | 24.8% | 100.0% | 9.3% |
| DYNAMIC PLUS | 10 | equal | bond | 35 | 1 | 25.9% | 100.0% | 7.2% |
| DYNAMIC PLUS | 10 | equal | bond | 36 | 1 | 26.9% | 100.0% | 5.0% |
| DYNAMIC PLUS | 10 | equal | commodity | 1 | 5 | -0.3% | 40.0% | 0.9% |
| DYNAMIC PLUS | 10 | equal | commodity | 2 | 5 | 1.8% | 60.0% | -1.2% |
| DYNAMIC PLUS | 10 | equal | commodity | 3 | 5 | -0.1% | 40.0% | -3.2% |
| DYNAMIC PLUS | 10 | equal | commodity | 4 | 5 | 4.0% | 40.0% | -1.4% |
| DYNAMIC PLUS | 10 | equal | commodity | 5 | 5 | 3.8% | 40.0% | -2.0% |
| DYNAMIC PLUS | 10 | equal | commodity | 6 | 5 | 6.6% | 40.0% | 1.6% |
| DYNAMIC PLUS | 10 | equal | commodity | 7 | 5 | 3.1% | 60.0% | -1.4% |
| DYNAMIC PLUS | 10 | equal | commodity | 8 | 5 | 0.6% | 60.0% | -6.3% |
| DYNAMIC PLUS | 10 | equal | commodity | 9 | 5 | 2.8% | 60.0% | -3.5% |
| DYNAMIC PLUS | 10 | equal | commodity | 10 | 5 | 2.1% | 60.0% | -4.1% |
| DYNAMIC PLUS | 10 | equal | commodity | 11 | 5 | -2.4% | 40.0% | -7.3% |
| DYNAMIC PLUS | 10 | equal | commodity | 12 | 5 | -2.5% | 40.0% | -10.7% |
| DYNAMIC PLUS | 10 | equal | commodity | 13 | 5 | -2.7% | 40.0% | -12.3% |
| DYNAMIC PLUS | 10 | equal | commodity | 14 | 5 | -3.0% | 60.0% | -11.4% |
| DYNAMIC PLUS | 10 | equal | commodity | 15 | 5 | -5.2% | 60.0% | -13.1% |
| DYNAMIC PLUS | 10 | equal | commodity | 16 | 5 | -6.5% | 60.0% | -19.2% |
| DYNAMIC PLUS | 10 | equal | commodity | 17 | 5 | -8.2% | 40.0% | -19.3% |
| DYNAMIC PLUS | 10 | equal | commodity | 18 | 5 | -7.6% | 60.0% | -18.9% |
| DYNAMIC PLUS | 10 | equal | commodity | 19 | 5 | -11.9% | 40.0% | -23.1% |
| DYNAMIC PLUS | 10 | equal | commodity | 20 | 5 | -11.5% | 40.0% | -22.8% |
| DYNAMIC PLUS | 10 | equal | commodity | 21 | 5 | -12.0% | 40.0% | -24.5% |
| DYNAMIC PLUS | 10 | equal | commodity | 22 | 5 | -15.6% | 60.0% | -28.5% |
| DYNAMIC PLUS | 10 | equal | commodity | 23 | 5 | 18.3% | 40.0% | 5.3% |
| DYNAMIC PLUS | 10 | equal | commodity | 24 | 5 | 16.0% | 40.0% | 1.1% |
| DYNAMIC PLUS | 10 | equal | commodity | 25 | 5 | 15.7% | 20.0% | 3.8% |
| DYNAMIC PLUS | 10 | equal | commodity | 26 | 5 | 10.6% | 20.0% | -1.7% |
| DYNAMIC PLUS | 10 | equal | commodity | 27 | 5 | 47.2% | 40.0% | 35.4% |
| DYNAMIC PLUS | 10 | equal | commodity | 28 | 5 | 42.9% | 40.0% | 30.2% |
| DYNAMIC PLUS | 10 | equal | commodity | 29 | 5 | 42.3% | 40.0% | 26.7% |
| DYNAMIC PLUS | 10 | equal | commodity | 30 | 5 | 36.2% | 40.0% | 20.8% |
| DYNAMIC PLUS | 10 | equal | commodity | 31 | 5 | 33.3% | 40.0% | 16.2% |
| DYNAMIC PLUS | 10 | equal | commodity | 32 | 5 | 28.3% | 40.0% | 10.9% |
| DYNAMIC PLUS | 10 | equal | commodity | 33 | 5 | 28.2% | 40.0% | 6.7% |
| DYNAMIC PLUS | 10 | equal | commodity | 34 | 5 | 29.7% | 40.0% | 8.0% |
| DYNAMIC PLUS | 10 | equal | commodity | 35 | 5 | 33.1% | 40.0% | 11.6% |
| DYNAMIC PLUS | 10 | equal | commodity | 36 | 5 | 43.4% | 40.0% | 18.6% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 1 | 4 | 0.3% | 50.0% | 6.5% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 2 | 4 | 0.7% | 50.0% | 4.5% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 3 | 4 | 3.1% | 50.0% | 5.5% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 4 | 4 | 5.8% | 50.0% | 10.2% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 5 | 4 | 47.5% | 75.0% | 48.4% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 6 | 4 | -2.6% | 50.0% | -2.0% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 7 | 4 | -3.2% | 50.0% | -5.2% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 8 | 4 | -7.7% | 25.0% | -9.8% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 9 | 4 | -16.1% | 0.0% | -13.4% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 10 | 4 | -16.0% | 0.0% | -17.1% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 11 | 4 | -11.2% | 25.0% | -14.8% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 12 | 4 | -16.7% | 25.0% | -21.2% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 13 | 4 | -15.0% | 25.0% | -22.2% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 14 | 4 | -19.3% | 0.0% | -25.4% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 15 | 4 | 23.6% | 25.0% | 15.4% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 16 | 4 | 23.6% | 25.0% | 14.2% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 17 | 4 | 24.1% | 25.0% | 13.4% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 18 | 4 | -17.8% | 0.0% | -31.3% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 19 | 4 | -15.2% | 0.0% | -31.0% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 20 | 4 | -17.5% | 0.0% | -33.4% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 21 | 4 | -14.1% | 25.0% | -27.0% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 22 | 4 | -14.3% | 50.0% | -29.0% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 23 | 4 | -17.0% | 25.0% | -34.8% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 24 | 4 | -17.4% | 25.0% | -36.9% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 25 | 4 | -15.0% | 50.0% | -36.9% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 26 | 4 | -15.5% | 50.0% | -39.6% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 27 | 4 | -14.4% | 50.0% | -39.7% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 28 | 4 | -13.7% | 25.0% | -37.5% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 29 | 4 | -13.4% | 25.0% | -34.6% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 30 | 4 | -8.7% | 25.0% | -34.8% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 31 | 4 | -8.7% | 25.0% | -35.7% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 32 | 4 | -7.9% | 25.0% | -34.5% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 33 | 4 | -7.5% | 25.0% | -33.6% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 34 | 4 | -6.6% | 25.0% | -34.2% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 35 | 4 | -5.0% | 50.0% | -34.7% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 36 | 4 | -5.1% | 50.0% | -36.3% |
| DYNAMIC PLUS | 10 | equal | geographic | 1 | 8 | -2.9% | 37.5% | -2.9% |
| DYNAMIC PLUS | 10 | equal | geographic | 2 | 8 | -1.0% | 37.5% | -2.5% |
| DYNAMIC PLUS | 10 | equal | geographic | 3 | 8 | 1.0% | 62.5% | -2.9% |
| DYNAMIC PLUS | 10 | equal | geographic | 4 | 8 | 4.2% | 62.5% | -2.5% |
| DYNAMIC PLUS | 10 | equal | geographic | 5 | 8 | 2.4% | 62.5% | -3.0% |
| DYNAMIC PLUS | 10 | equal | geographic | 6 | 8 | 3.0% | 62.5% | -2.0% |
| DYNAMIC PLUS | 10 | equal | geographic | 7 | 8 | -0.1% | 62.5% | -4.4% |
| DYNAMIC PLUS | 10 | equal | geographic | 8 | 8 | -3.2% | 37.5% | -5.6% |
| DYNAMIC PLUS | 10 | equal | geographic | 9 | 8 | -0.1% | 50.0% | -4.8% |
| DYNAMIC PLUS | 10 | equal | geographic | 10 | 8 | 0.6% | 50.0% | -7.3% |
| DYNAMIC PLUS | 10 | equal | geographic | 11 | 8 | 1.6% | 50.0% | -8.2% |
| DYNAMIC PLUS | 10 | equal | geographic | 12 | 8 | 2.1% | 50.0% | -10.7% |
| DYNAMIC PLUS | 10 | equal | geographic | 13 | 8 | -1.7% | 37.5% | -14.3% |
| DYNAMIC PLUS | 10 | equal | geographic | 14 | 8 | -0.7% | 25.0% | -14.5% |
| DYNAMIC PLUS | 10 | equal | geographic | 15 | 8 | -3.0% | 25.0% | -17.3% |
| DYNAMIC PLUS | 10 | equal | geographic | 16 | 8 | -1.7% | 37.5% | -19.8% |
| DYNAMIC PLUS | 10 | equal | geographic | 17 | 8 | -2.3% | 37.5% | -23.8% |
| DYNAMIC PLUS | 10 | equal | geographic | 18 | 8 | -2.6% | 37.5% | -26.3% |
| DYNAMIC PLUS | 10 | equal | geographic | 19 | 8 | -1.8% | 37.5% | -26.8% |
| DYNAMIC PLUS | 10 | equal | geographic | 20 | 8 | -1.9% | 25.0% | -28.0% |
| DYNAMIC PLUS | 10 | equal | geographic | 21 | 8 | -0.5% | 25.0% | -28.6% |
| DYNAMIC PLUS | 10 | equal | geographic | 22 | 8 | 2.0% | 50.0% | -29.5% |
| DYNAMIC PLUS | 10 | equal | geographic | 23 | 8 | 3.3% | 62.5% | -30.9% |
| DYNAMIC PLUS | 10 | equal | geographic | 24 | 8 | 6.6% | 50.0% | -28.5% |
| DYNAMIC PLUS | 10 | equal | geographic | 25 | 8 | 9.0% | 50.0% | -28.2% |
| DYNAMIC PLUS | 10 | equal | geographic | 26 | 8 | 9.8% | 50.0% | -27.9% |
| DYNAMIC PLUS | 10 | equal | geographic | 27 | 8 | 8.7% | 50.0% | -30.6% |
| DYNAMIC PLUS | 10 | equal | geographic | 28 | 8 | 11.7% | 50.0% | -30.1% |
| DYNAMIC PLUS | 10 | equal | geographic | 29 | 8 | 12.3% | 50.0% | -28.5% |
| DYNAMIC PLUS | 10 | equal | geographic | 30 | 8 | 12.8% | 50.0% | -29.0% |
| DYNAMIC PLUS | 10 | equal | geographic | 31 | 8 | 15.0% | 62.5% | -24.7% |
| DYNAMIC PLUS | 10 | equal | geographic | 32 | 8 | 15.5% | 62.5% | -25.5% |
| DYNAMIC PLUS | 10 | equal | geographic | 33 | 8 | 16.3% | 62.5% | -22.9% |
| DYNAMIC PLUS | 10 | equal | geographic | 34 | 8 | 14.9% | 50.0% | -21.7% |
| DYNAMIC PLUS | 10 | equal | geographic | 35 | 8 | 13.4% | 50.0% | -22.5% |
| DYNAMIC PLUS | 10 | equal | geographic | 36 | 8 | 12.7% | 62.5% | -22.1% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 1 | 109 | -0.9% | 41.3% | -1.6% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 2 | 108 | 96.0% | 48.1% | 94.3% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 3 | 107 | 703.3% | 47.7% | 700.4% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 4 | 106 | 372.4% | 49.1% | 368.6% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 5 | 105 | 436.1% | 54.3% | 431.5% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 6 | 104 | 211.1% | 58.7% | 205.2% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 7 | 103 | 301.5% | 64.1% | 294.4% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 8 | 102 | 544.3% | 57.8% | 536.3% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 9 | 101 | 435.2% | 59.4% | 426.3% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 10 | 100 | 459.5% | 60.0% | 449.6% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 11 | 99 | 498.0% | 57.6% | 487.0% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 12 | 98 | 379.2% | 55.1% | 367.1% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 13 | 97 | 370.2% | 57.7% | 357.1% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 14 | 96 | 889.8% | 56.2% | 875.5% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 15 | 95 | 754.6% | 61.1% | 738.8% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 16 | 94 | 690.6% | 58.5% | 673.7% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 17 | 93 | 815.2% | 60.2% | 797.1% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 18 | 92 | 832.8% | 59.8% | 813.5% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 19 | 91 | 872.6% | 59.3% | 851.7% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 20 | 90 | 1709.2% | 62.2% | 1686.9% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 21 | 89 | 2039.9% | 62.9% | 2016.3% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 22 | 88 | 2104.0% | 63.6% | 2079.8% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 23 | 87 | 1581.4% | 65.5% | 1556.5% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 24 | 86 | 1529.6% | 72.1% | 1503.8% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 25 | 85 | 623.0% | 70.6% | 596.4% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 26 | 84 | 584.6% | 67.9% | 557.4% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 27 | 83 | 1386.8% | 66.3% | 1358.9% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 28 | 82 | 1107.9% | 67.1% | 1079.5% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 29 | 81 | 602.1% | 67.9% | 572.9% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 30 | 80 | 476.6% | 67.5% | 446.2% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 31 | 79 | 417.9% | 67.1% | 385.9% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 32 | 78 | 532.1% | 62.8% | 499.2% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 33 | 77 | 379.3% | 59.7% | 345.1% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 34 | 76 | 368.5% | 61.8% | 333.0% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 35 | 75 | 431.2% | 62.7% | 394.8% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 36 | 74 | 516.0% | 66.2% | 478.3% |
| DYNAMIC PLUS | 10 | equal | mixed | 1 | 84 | 37.2% | 54.8% | 35.0% |
| DYNAMIC PLUS | 10 | equal | mixed | 2 | 84 | 9.6% | 54.8% | 6.6% |
| DYNAMIC PLUS | 10 | equal | mixed | 3 | 84 | 9.5% | 53.6% | 5.9% |
| DYNAMIC PLUS | 10 | equal | mixed | 4 | 84 | 8.3% | 51.2% | 3.6% |
| DYNAMIC PLUS | 10 | equal | mixed | 5 | 84 | 8.6% | 48.8% | 2.4% |
| DYNAMIC PLUS | 10 | equal | mixed | 6 | 84 | 7.8% | 47.6% | 0.8% |
| DYNAMIC PLUS | 10 | equal | mixed | 7 | 84 | 8.7% | 47.6% | 0.8% |
| DYNAMIC PLUS | 10 | equal | mixed | 8 | 84 | 10.5% | 54.8% | 1.3% |
| DYNAMIC PLUS | 10 | equal | mixed | 9 | 84 | 11.6% | 58.3% | 1.1% |
| DYNAMIC PLUS | 10 | equal | mixed | 10 | 84 | 39.6% | 59.5% | 28.5% |
| DYNAMIC PLUS | 10 | equal | mixed | 11 | 84 | 13.3% | 59.5% | 1.4% |
| DYNAMIC PLUS | 10 | equal | mixed | 12 | 84 | 43.3% | 59.5% | 30.9% |
| DYNAMIC PLUS | 10 | equal | mixed | 13 | 84 | 41.3% | 60.7% | 27.9% |
| DYNAMIC PLUS | 10 | equal | mixed | 14 | 84 | 11.4% | 54.8% | -3.0% |
| DYNAMIC PLUS | 10 | equal | mixed | 15 | 84 | 18.3% | 50.0% | 3.5% |
| DYNAMIC PLUS | 10 | equal | mixed | 16 | 84 | 18.9% | 48.8% | 3.6% |
| DYNAMIC PLUS | 10 | equal | mixed | 17 | 84 | 16.5% | 46.4% | 0.4% |
| DYNAMIC PLUS | 10 | equal | mixed | 18 | 84 | 20.9% | 48.8% | 4.1% |
| DYNAMIC PLUS | 10 | equal | mixed | 19 | 84 | 19.1% | 44.0% | 1.7% |
| DYNAMIC PLUS | 10 | equal | mixed | 20 | 84 | 20.6% | 40.5% | 2.7% |
| DYNAMIC PLUS | 10 | equal | mixed | 21 | 84 | 20.5% | 45.2% | 2.1% |
| DYNAMIC PLUS | 10 | equal | mixed | 22 | 84 | 23.4% | 50.0% | 3.9% |
| DYNAMIC PLUS | 10 | equal | mixed | 23 | 84 | 25.4% | 52.4% | 4.8% |
| DYNAMIC PLUS | 10 | equal | mixed | 24 | 84 | 28.2% | 52.4% | 6.7% |
| DYNAMIC PLUS | 10 | equal | mixed | 25 | 84 | 26.6% | 51.2% | 4.0% |
| DYNAMIC PLUS | 10 | equal | mixed | 26 | 84 | 33.6% | 54.8% | 9.7% |
| DYNAMIC PLUS | 10 | equal | mixed | 27 | 84 | 33.8% | 54.8% | 9.0% |
| DYNAMIC PLUS | 10 | equal | mixed | 28 | 84 | 63.5% | 53.6% | 37.5% |
| DYNAMIC PLUS | 10 | equal | mixed | 29 | 84 | 33.6% | 53.6% | 6.5% |
| DYNAMIC PLUS | 10 | equal | mixed | 30 | 84 | 34.4% | 48.8% | 6.7% |
| DYNAMIC PLUS | 10 | equal | mixed | 31 | 84 | 67.0% | 52.4% | 38.5% |
| DYNAMIC PLUS | 10 | equal | mixed | 32 | 84 | 110.1% | 52.4% | 80.0% |
| DYNAMIC PLUS | 10 | equal | mixed | 33 | 84 | 72.9% | 52.4% | 42.2% |
| DYNAMIC PLUS | 10 | equal | mixed | 34 | 84 | 75.6% | 56.0% | 43.6% |
| DYNAMIC PLUS | 10 | equal | mixed | 35 | 84 | 72.6% | 57.1% | 39.3% |
| DYNAMIC PLUS | 10 | equal | mixed | 36 | 84 | 65.0% | 58.3% | 31.1% |
| DYNAMIC PLUS | 10 | equal | thematic | 1 | 2 | 0.1% | 50.0% | -3.5% |
| DYNAMIC PLUS | 10 | equal | thematic | 2 | 2 | -0.7% | 0.0% | -7.2% |
| DYNAMIC PLUS | 10 | equal | thematic | 3 | 2 | 1.6% | 50.0% | -6.4% |
| DYNAMIC PLUS | 10 | equal | thematic | 4 | 2 | 3.2% | 100.0% | -5.9% |
| DYNAMIC PLUS | 10 | equal | thematic | 5 | 2 | 1.5% | 50.0% | -9.3% |
| DYNAMIC PLUS | 10 | equal | thematic | 6 | 2 | 0.3% | 50.0% | -9.4% |
| DYNAMIC PLUS | 10 | equal | thematic | 7 | 2 | 2.6% | 50.0% | -7.5% |
| DYNAMIC PLUS | 10 | equal | thematic | 8 | 2 | 5.5% | 100.0% | -6.2% |
| DYNAMIC PLUS | 10 | equal | thematic | 9 | 2 | 8.2% | 100.0% | -4.4% |
| DYNAMIC PLUS | 10 | equal | thematic | 10 | 2 | -0.4% | 50.0% | -12.6% |
| DYNAMIC PLUS | 10 | equal | thematic | 11 | 2 | -5.5% | 0.0% | -13.4% |
| DYNAMIC PLUS | 10 | equal | thematic | 12 | 2 | -5.0% | 0.0% | -12.2% |
| DYNAMIC PLUS | 10 | equal | thematic | 13 | 2 | -9.9% | 0.0% | -13.9% |
| DYNAMIC PLUS | 10 | equal | thematic | 14 | 2 | -15.8% | 0.0% | -15.6% |
| DYNAMIC PLUS | 10 | equal | thematic | 15 | 2 | -20.1% | 0.0% | -16.0% |
| DYNAMIC PLUS | 10 | equal | thematic | 16 | 2 | -19.6% | 0.0% | -14.6% |
| DYNAMIC PLUS | 10 | equal | thematic | 17 | 2 | -16.8% | 0.0% | -13.0% |
| DYNAMIC PLUS | 10 | equal | thematic | 18 | 2 | -21.5% | 0.0% | -11.2% |
| DYNAMIC PLUS | 10 | equal | thematic | 19 | 2 | -25.9% | 0.0% | -13.8% |
| DYNAMIC PLUS | 10 | equal | thematic | 20 | 2 | -26.0% | 0.0% | -20.4% |
| DYNAMIC PLUS | 10 | equal | thematic | 21 | 2 | -27.2% | 0.0% | -23.1% |
| DYNAMIC PLUS | 10 | equal | thematic | 22 | 2 | -24.5% | 0.0% | -21.6% |
| DYNAMIC PLUS | 10 | equal | thematic | 23 | 2 | -20.6% | 0.0% | -19.6% |
| DYNAMIC PLUS | 10 | equal | thematic | 24 | 2 | -20.3% | 0.0% | -19.2% |
| DYNAMIC PLUS | 10 | equal | thematic | 25 | 2 | -19.4% | 0.0% | -20.8% |
| DYNAMIC PLUS | 10 | equal | thematic | 26 | 2 | -17.2% | 0.0% | -18.9% |
| DYNAMIC PLUS | 10 | equal | thematic | 27 | 2 | -13.7% | 0.0% | -17.6% |
| DYNAMIC PLUS | 10 | equal | thematic | 28 | 2 | -10.3% | 0.0% | -19.1% |
| DYNAMIC PLUS | 10 | equal | thematic | 29 | 2 | -11.2% | 0.0% | -20.4% |
| DYNAMIC PLUS | 10 | equal | thematic | 30 | 2 | -16.0% | 0.0% | -21.3% |
| DYNAMIC PLUS | 10 | equal | thematic | 31 | 2 | -20.8% | 0.0% | -22.4% |
| DYNAMIC PLUS | 10 | equal | thematic | 32 | 2 | -19.0% | 0.0% | -23.7% |
| DYNAMIC PLUS | 10 | equal | thematic | 33 | 2 | -13.5% | 0.0% | -25.3% |
| DYNAMIC PLUS | 10 | equal | thematic | 34 | 2 | -12.7% | 0.0% | -27.4% |
| DYNAMIC PLUS | 10 | equal | thematic | 35 | 2 | -8.5% | 0.0% | -25.9% |
| DYNAMIC PLUS | 10 | equal | thematic | 36 | 2 | -3.6% | 0.0% | -25.5% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 1 | 1 | -0.1% | 0.0% | 2.6% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 2 | 1 | 1.8% | 100.0% | -0.7% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 3 | 1 | 0.6% | 100.0% | -3.9% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 4 | 1 | 2.3% | 100.0% | 3.3% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 5 | 1 | 3.4% | 100.0% | 2.3% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 6 | 1 | 4.6% | 100.0% | -2.9% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 7 | 1 | 4.8% | 100.0% | -2.4% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 8 | 1 | 9.6% | 100.0% | 12.4% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 9 | 1 | 9.3% | 100.0% | 15.6% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 10 | 1 | 7.2% | 100.0% | 4.7% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 11 | 1 | 11.6% | 100.0% | 13.5% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 12 | 1 | 9.7% | 100.0% | 2.0% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 13 | 1 | 9.3% | 100.0% | -2.4% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 14 | 1 | 9.5% | 100.0% | 0.2% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 15 | 1 | 8.8% | 100.0% | -9.0% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 16 | 1 | 6.3% | 100.0% | -12.8% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 17 | 1 | 7.6% | 100.0% | -15.2% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 18 | 1 | 5.9% | 100.0% | -15.8% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 19 | 1 | 5.9% | 100.0% | -21.7% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 20 | 1 | 7.8% | 100.0% | -17.3% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 21 | 1 | 7.1% | 100.0% | -15.8% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 22 | 1 | 9.4% | 100.0% | -10.7% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 23 | 1 | 15.4% | 100.0% | 4.2% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 24 | 1 | 15.4% | 100.0% | 15.7% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 25 | 1 | 14.1% | 100.0% | 3.1% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 26 | 1 | 13.0% | 100.0% | 3.3% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 27 | 1 | 16.4% | 100.0% | 7.8% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 28 | 1 | 21.3% | 100.0% | 6.8% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 29 | 1 | 21.7% | 100.0% | 1.5% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 30 | 1 | 22.4% | 100.0% | 0.8% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 31 | 1 | 22.5% | 100.0% | 2.3% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 32 | 1 | 24.4% | 100.0% | 15.4% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 33 | 1 | 22.6% | 100.0% | 8.1% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 34 | 1 | 24.8% | 100.0% | 9.3% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 35 | 1 | 25.9% | 100.0% | 7.2% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 36 | 1 | 26.9% | 100.0% | 5.0% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 1 | 5 | -0.3% | 40.0% | 0.9% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 2 | 5 | 1.8% | 60.0% | -1.2% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 3 | 5 | -0.1% | 40.0% | -3.2% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 4 | 5 | 4.0% | 40.0% | -1.4% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 5 | 5 | 3.8% | 40.0% | -2.0% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 6 | 5 | 6.6% | 40.0% | 1.6% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 7 | 5 | 3.1% | 60.0% | -1.4% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 8 | 5 | 0.6% | 60.0% | -6.3% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 9 | 5 | 2.8% | 60.0% | -3.5% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 10 | 5 | 2.1% | 60.0% | -4.1% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 11 | 5 | -2.4% | 40.0% | -7.3% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 12 | 5 | -2.5% | 40.0% | -10.7% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 13 | 5 | -2.7% | 40.0% | -12.3% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 14 | 5 | -3.0% | 60.0% | -11.4% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 15 | 5 | -5.2% | 60.0% | -13.1% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 16 | 5 | -6.5% | 60.0% | -19.2% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 17 | 5 | -8.2% | 40.0% | -19.3% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 18 | 5 | -7.6% | 60.0% | -18.9% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 19 | 5 | -11.9% | 40.0% | -23.1% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 20 | 5 | -11.5% | 40.0% | -22.8% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 21 | 5 | -12.0% | 40.0% | -24.5% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 22 | 5 | -15.6% | 60.0% | -28.5% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 23 | 5 | 18.3% | 40.0% | 5.3% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 24 | 5 | 16.0% | 40.0% | 1.1% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 25 | 5 | 15.7% | 20.0% | 3.8% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 26 | 5 | 10.6% | 20.0% | -1.7% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 27 | 5 | 47.2% | 40.0% | 35.4% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 28 | 5 | 42.9% | 40.0% | 30.2% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 29 | 5 | 42.3% | 40.0% | 26.7% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 30 | 5 | 36.2% | 40.0% | 20.8% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 31 | 5 | 33.3% | 40.0% | 16.2% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 32 | 5 | 28.3% | 40.0% | 10.9% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 33 | 5 | 28.2% | 40.0% | 6.7% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 34 | 5 | 29.7% | 40.0% | 8.0% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 35 | 5 | 33.1% | 40.0% | 11.6% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 36 | 5 | 43.4% | 40.0% | 18.6% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 1 | 4 | 0.3% | 50.0% | 6.5% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 2 | 4 | 0.7% | 50.0% | 4.5% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 3 | 4 | 3.1% | 50.0% | 5.5% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 4 | 4 | 5.8% | 50.0% | 10.2% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 5 | 4 | 47.5% | 75.0% | 48.4% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 6 | 4 | -2.6% | 50.0% | -2.0% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 7 | 4 | -3.2% | 50.0% | -5.2% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 8 | 4 | -7.7% | 25.0% | -9.8% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 9 | 4 | -16.1% | 0.0% | -13.4% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 10 | 4 | -16.0% | 0.0% | -17.1% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 11 | 4 | -11.2% | 25.0% | -14.8% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 12 | 4 | -16.7% | 25.0% | -21.2% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 13 | 4 | -15.0% | 25.0% | -22.2% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 14 | 4 | -19.3% | 0.0% | -25.4% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 15 | 4 | 23.6% | 25.0% | 15.4% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 16 | 4 | 23.6% | 25.0% | 14.2% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 17 | 4 | 24.1% | 25.0% | 13.4% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 18 | 4 | -17.8% | 0.0% | -31.3% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 19 | 4 | -15.2% | 0.0% | -31.0% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 20 | 4 | -17.5% | 0.0% | -33.4% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 21 | 4 | -14.1% | 25.0% | -27.0% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 22 | 4 | -14.3% | 50.0% | -29.0% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 23 | 4 | -17.0% | 25.0% | -34.8% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 24 | 4 | -17.4% | 25.0% | -36.9% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 25 | 4 | -15.0% | 50.0% | -36.9% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 26 | 4 | -15.5% | 50.0% | -39.6% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 27 | 4 | -14.4% | 50.0% | -39.7% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 28 | 4 | -13.7% | 25.0% | -37.5% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 29 | 4 | -13.4% | 25.0% | -34.6% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 30 | 4 | -8.7% | 25.0% | -34.8% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 31 | 4 | -8.7% | 25.0% | -35.7% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 32 | 4 | -7.9% | 25.0% | -34.5% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 33 | 4 | -7.5% | 25.0% | -33.6% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 34 | 4 | -6.6% | 25.0% | -34.2% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 35 | 4 | -5.0% | 50.0% | -34.7% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 36 | 4 | -5.1% | 50.0% | -36.3% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 1 | 8 | -2.9% | 37.5% | -2.9% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 2 | 8 | -1.0% | 37.5% | -2.5% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 3 | 8 | 1.0% | 62.5% | -2.9% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 4 | 8 | 4.2% | 62.5% | -2.5% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 5 | 8 | 2.4% | 62.5% | -3.0% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 6 | 8 | 3.0% | 62.5% | -2.0% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 7 | 8 | -0.1% | 62.5% | -4.4% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 8 | 8 | -3.2% | 37.5% | -5.6% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 9 | 8 | -0.1% | 50.0% | -4.8% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 10 | 8 | 0.6% | 50.0% | -7.3% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 11 | 8 | 1.6% | 50.0% | -8.2% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 12 | 8 | 2.1% | 50.0% | -10.7% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 13 | 8 | -1.7% | 37.5% | -14.3% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 14 | 8 | -0.7% | 25.0% | -14.5% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 15 | 8 | -3.0% | 25.0% | -17.3% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 16 | 8 | -1.7% | 37.5% | -19.8% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 17 | 8 | -2.3% | 37.5% | -23.8% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 18 | 8 | -2.6% | 37.5% | -26.3% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 19 | 8 | -1.8% | 37.5% | -26.8% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 20 | 8 | -1.9% | 25.0% | -28.0% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 21 | 8 | -0.5% | 25.0% | -28.6% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 22 | 8 | 2.0% | 50.0% | -29.5% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 23 | 8 | 3.3% | 62.5% | -30.9% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 24 | 8 | 6.6% | 50.0% | -28.5% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 25 | 8 | 9.0% | 50.0% | -28.2% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 26 | 8 | 9.8% | 50.0% | -27.9% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 27 | 8 | 8.7% | 50.0% | -30.6% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 28 | 8 | 11.7% | 50.0% | -30.1% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 29 | 8 | 12.3% | 50.0% | -28.5% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 30 | 8 | 12.8% | 50.0% | -29.0% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 31 | 8 | 15.0% | 62.5% | -24.7% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 32 | 8 | 15.5% | 62.5% | -25.5% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 33 | 8 | 16.3% | 62.5% | -22.9% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 34 | 8 | 14.9% | 50.0% | -21.7% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 35 | 8 | 13.4% | 50.0% | -22.5% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 36 | 8 | 12.7% | 62.5% | -22.1% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 1 | 109 | -0.9% | 41.3% | -1.6% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 2 | 108 | 96.0% | 48.1% | 94.3% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 3 | 107 | 703.3% | 47.7% | 700.4% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 4 | 106 | 372.4% | 49.1% | 368.6% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 5 | 105 | 436.1% | 54.3% | 431.5% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 6 | 104 | 211.1% | 58.7% | 205.2% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 7 | 103 | 301.5% | 64.1% | 294.4% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 8 | 102 | 544.3% | 57.8% | 536.3% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 9 | 101 | 435.2% | 59.4% | 426.3% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 10 | 100 | 459.5% | 60.0% | 449.6% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 11 | 99 | 498.0% | 57.6% | 487.0% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 12 | 98 | 379.2% | 55.1% | 367.1% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 13 | 97 | 370.2% | 57.7% | 357.1% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 14 | 96 | 889.8% | 56.2% | 875.5% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 15 | 95 | 754.6% | 61.1% | 738.8% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 16 | 94 | 690.6% | 58.5% | 673.7% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 17 | 93 | 815.2% | 60.2% | 797.1% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 18 | 92 | 832.8% | 59.8% | 813.5% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 19 | 91 | 872.6% | 59.3% | 851.7% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 20 | 90 | 1709.2% | 62.2% | 1686.9% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 21 | 89 | 2039.9% | 62.9% | 2016.3% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 22 | 88 | 2104.0% | 63.6% | 2079.8% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 23 | 87 | 1581.4% | 65.5% | 1556.5% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 24 | 86 | 1529.6% | 72.1% | 1503.8% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 25 | 85 | 623.0% | 70.6% | 596.4% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 26 | 84 | 584.6% | 67.9% | 557.4% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 27 | 83 | 1386.8% | 66.3% | 1358.9% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 28 | 82 | 1107.9% | 67.1% | 1079.5% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 29 | 81 | 602.1% | 67.9% | 572.9% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 30 | 80 | 476.6% | 67.5% | 446.2% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 31 | 79 | 417.9% | 67.1% | 385.9% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 32 | 78 | 532.1% | 62.8% | 499.2% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 33 | 77 | 379.3% | 59.7% | 345.1% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 34 | 76 | 368.5% | 61.8% | 333.0% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 35 | 75 | 431.2% | 62.7% | 394.8% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 36 | 74 | 516.0% | 66.2% | 478.3% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 1 | 84 | 37.2% | 54.8% | 35.0% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 2 | 84 | 9.6% | 54.8% | 6.6% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 3 | 84 | 9.5% | 53.6% | 5.9% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 4 | 84 | 8.3% | 51.2% | 3.6% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 5 | 84 | 8.6% | 48.8% | 2.4% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 6 | 84 | 7.8% | 47.6% | 0.8% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 7 | 84 | 8.7% | 47.6% | 0.8% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 8 | 84 | 10.5% | 54.8% | 1.3% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 9 | 84 | 11.6% | 58.3% | 1.1% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 10 | 84 | 39.6% | 59.5% | 28.5% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 11 | 84 | 13.3% | 59.5% | 1.4% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 12 | 84 | 43.3% | 59.5% | 30.9% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 13 | 84 | 41.3% | 60.7% | 27.9% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 14 | 84 | 11.4% | 54.8% | -3.0% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 15 | 84 | 18.3% | 50.0% | 3.5% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 16 | 84 | 18.9% | 48.8% | 3.6% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 17 | 84 | 16.5% | 46.4% | 0.4% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 18 | 84 | 20.9% | 48.8% | 4.1% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 19 | 84 | 19.1% | 44.0% | 1.7% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 20 | 84 | 20.6% | 40.5% | 2.7% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 21 | 84 | 20.5% | 45.2% | 2.1% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 22 | 84 | 23.4% | 50.0% | 3.9% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 23 | 84 | 25.4% | 52.4% | 4.8% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 24 | 84 | 28.2% | 52.4% | 6.7% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 25 | 84 | 26.6% | 51.2% | 4.0% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 26 | 84 | 33.6% | 54.8% | 9.7% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 27 | 84 | 33.8% | 54.8% | 9.0% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 28 | 84 | 63.5% | 53.6% | 37.5% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 29 | 84 | 33.6% | 53.6% | 6.5% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 30 | 84 | 34.4% | 48.8% | 6.7% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 31 | 84 | 67.0% | 52.4% | 38.5% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 32 | 84 | 110.1% | 52.4% | 80.0% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 33 | 84 | 72.9% | 52.4% | 42.2% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 34 | 84 | 75.6% | 56.0% | 43.6% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 35 | 84 | 72.6% | 57.1% | 39.3% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 36 | 84 | 65.0% | 58.3% | 31.1% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 1 | 2 | 0.1% | 50.0% | -3.5% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 2 | 2 | -0.7% | 0.0% | -7.2% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 3 | 2 | 1.6% | 50.0% | -6.4% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 4 | 2 | 3.2% | 100.0% | -5.9% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 5 | 2 | 1.5% | 50.0% | -9.3% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 6 | 2 | 0.3% | 50.0% | -9.4% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 7 | 2 | 2.6% | 50.0% | -7.5% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 8 | 2 | 5.5% | 100.0% | -6.2% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 9 | 2 | 8.2% | 100.0% | -4.4% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 10 | 2 | -0.4% | 50.0% | -12.6% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 11 | 2 | -5.5% | 0.0% | -13.4% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 12 | 2 | -5.0% | 0.0% | -12.2% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 13 | 2 | -9.9% | 0.0% | -13.9% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 14 | 2 | -15.8% | 0.0% | -15.6% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 15 | 2 | -20.1% | 0.0% | -16.0% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 16 | 2 | -19.6% | 0.0% | -14.6% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 17 | 2 | -16.8% | 0.0% | -13.0% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 18 | 2 | -21.5% | 0.0% | -11.2% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 19 | 2 | -25.9% | 0.0% | -13.8% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 20 | 2 | -26.0% | 0.0% | -20.4% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 21 | 2 | -27.2% | 0.0% | -23.1% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 22 | 2 | -24.5% | 0.0% | -21.6% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 23 | 2 | -20.6% | 0.0% | -19.6% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 24 | 2 | -20.3% | 0.0% | -19.2% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 25 | 2 | -19.4% | 0.0% | -20.8% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 26 | 2 | -17.2% | 0.0% | -18.9% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 27 | 2 | -13.7% | 0.0% | -17.6% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 28 | 2 | -10.3% | 0.0% | -19.1% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 29 | 2 | -11.2% | 0.0% | -20.4% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 30 | 2 | -16.0% | 0.0% | -21.3% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 31 | 2 | -20.8% | 0.0% | -22.4% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 32 | 2 | -19.0% | 0.0% | -23.7% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 33 | 2 | -13.5% | 0.0% | -25.3% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 34 | 2 | -12.7% | 0.0% | -27.4% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 35 | 2 | -8.5% | 0.0% | -25.9% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 36 | 2 | -3.6% | 0.0% | -25.5% |
| DYNAMIC PLUS | 15 | equal | bond | 1 | 1 | -0.3% | 0.0% | 2.3% |
| DYNAMIC PLUS | 15 | equal | bond | 2 | 1 | 0.9% | 100.0% | -1.6% |
| DYNAMIC PLUS | 15 | equal | bond | 3 | 1 | -0.1% | 0.0% | -4.5% |
| DYNAMIC PLUS | 15 | equal | bond | 4 | 1 | 1.1% | 100.0% | 2.2% |
| DYNAMIC PLUS | 15 | equal | bond | 5 | 1 | 2.2% | 100.0% | 1.1% |
| DYNAMIC PLUS | 15 | equal | bond | 6 | 1 | 2.9% | 100.0% | -4.6% |
| DYNAMIC PLUS | 15 | equal | bond | 7 | 1 | 2.6% | 100.0% | -4.6% |
| DYNAMIC PLUS | 15 | equal | bond | 8 | 1 | 6.4% | 100.0% | 9.2% |
| DYNAMIC PLUS | 15 | equal | bond | 9 | 1 | 6.1% | 100.0% | 12.4% |
| DYNAMIC PLUS | 15 | equal | bond | 10 | 1 | 4.9% | 100.0% | 2.4% |
| DYNAMIC PLUS | 15 | equal | bond | 11 | 1 | 8.4% | 100.0% | 10.3% |
| DYNAMIC PLUS | 15 | equal | bond | 12 | 1 | 6.5% | 100.0% | -1.2% |
| DYNAMIC PLUS | 15 | equal | bond | 13 | 1 | 6.0% | 100.0% | -5.8% |
| DYNAMIC PLUS | 15 | equal | bond | 14 | 1 | 5.2% | 100.0% | -4.1% |
| DYNAMIC PLUS | 15 | equal | bond | 15 | 1 | 4.4% | 100.0% | -13.4% |
| DYNAMIC PLUS | 15 | equal | bond | 16 | 1 | 2.6% | 100.0% | -16.4% |
| DYNAMIC PLUS | 15 | equal | bond | 17 | 1 | 3.3% | 100.0% | -19.5% |
| DYNAMIC PLUS | 15 | equal | bond | 18 | 1 | 2.1% | 100.0% | -19.6% |
| DYNAMIC PLUS | 15 | equal | bond | 19 | 1 | 2.0% | 100.0% | -25.6% |
| DYNAMIC PLUS | 15 | equal | bond | 20 | 1 | 3.7% | 100.0% | -21.4% |
| DYNAMIC PLUS | 15 | equal | bond | 21 | 1 | 3.1% | 100.0% | -19.8% |
| DYNAMIC PLUS | 15 | equal | bond | 22 | 1 | 4.4% | 100.0% | -15.6% |
| DYNAMIC PLUS | 15 | equal | bond | 23 | 1 | 9.2% | 100.0% | -2.0% |
| DYNAMIC PLUS | 15 | equal | bond | 24 | 1 | 9.7% | 100.0% | 10.0% |
| DYNAMIC PLUS | 15 | equal | bond | 25 | 1 | 7.9% | 100.0% | -3.0% |
| DYNAMIC PLUS | 15 | equal | bond | 26 | 1 | 6.4% | 100.0% | -3.2% |
| DYNAMIC PLUS | 15 | equal | bond | 27 | 1 | 10.0% | 100.0% | 1.4% |
| DYNAMIC PLUS | 15 | equal | bond | 28 | 1 | 13.2% | 100.0% | -1.4% |
| DYNAMIC PLUS | 15 | equal | bond | 29 | 1 | 14.0% | 100.0% | -6.2% |
| DYNAMIC PLUS | 15 | equal | bond | 30 | 1 | 14.4% | 100.0% | -7.2% |
| DYNAMIC PLUS | 15 | equal | bond | 31 | 1 | 14.3% | 100.0% | -5.9% |
| DYNAMIC PLUS | 15 | equal | bond | 32 | 1 | 16.1% | 100.0% | 7.0% |
| DYNAMIC PLUS | 15 | equal | bond | 33 | 1 | 14.7% | 100.0% | 0.2% |
| DYNAMIC PLUS | 15 | equal | bond | 34 | 1 | 16.6% | 100.0% | 1.1% |
| DYNAMIC PLUS | 15 | equal | bond | 35 | 1 | 17.6% | 100.0% | -1.2% |
| DYNAMIC PLUS | 15 | equal | bond | 36 | 1 | 18.4% | 100.0% | -3.6% |
| DYNAMIC PLUS | 15 | equal | commodity | 1 | 2 | 6.3% | 100.0% | 2.5% |
| DYNAMIC PLUS | 15 | equal | commodity | 2 | 2 | 15.9% | 100.0% | 6.2% |
| DYNAMIC PLUS | 15 | equal | commodity | 3 | 2 | 20.3% | 100.0% | 11.3% |
| DYNAMIC PLUS | 15 | equal | commodity | 4 | 2 | 26.1% | 100.0% | 11.1% |
| DYNAMIC PLUS | 15 | equal | commodity | 5 | 2 | 20.7% | 100.0% | 5.5% |
| DYNAMIC PLUS | 15 | equal | commodity | 6 | 2 | 26.7% | 100.0% | 7.0% |
| DYNAMIC PLUS | 15 | equal | commodity | 7 | 2 | 24.5% | 100.0% | 6.5% |
| DYNAMIC PLUS | 15 | equal | commodity | 8 | 2 | 24.6% | 100.0% | 4.6% |
| DYNAMIC PLUS | 15 | equal | commodity | 9 | 2 | 24.0% | 100.0% | 6.5% |
| DYNAMIC PLUS | 15 | equal | commodity | 10 | 2 | 20.7% | 100.0% | 8.3% |
| DYNAMIC PLUS | 15 | equal | commodity | 11 | 2 | 12.8% | 50.0% | 7.0% |
| DYNAMIC PLUS | 15 | equal | commodity | 12 | 2 | 17.0% | 100.0% | 10.6% |
| DYNAMIC PLUS | 15 | equal | commodity | 13 | 2 | 6.9% | 100.0% | 7.0% |
| DYNAMIC PLUS | 15 | equal | commodity | 14 | 2 | 10.7% | 100.0% | 5.5% |
| DYNAMIC PLUS | 15 | equal | commodity | 15 | 2 | 12.8% | 100.0% | 5.7% |
| DYNAMIC PLUS | 15 | equal | commodity | 16 | 2 | 10.0% | 100.0% | 0.8% |
| DYNAMIC PLUS | 15 | equal | commodity | 17 | 2 | 13.1% | 100.0% | 0.3% |
| DYNAMIC PLUS | 15 | equal | commodity | 18 | 2 | 16.0% | 100.0% | 1.0% |
| DYNAMIC PLUS | 15 | equal | commodity | 19 | 2 | 9.0% | 50.0% | -1.8% |
| DYNAMIC PLUS | 15 | equal | commodity | 20 | 2 | 6.9% | 50.0% | -5.6% |
| DYNAMIC PLUS | 15 | equal | commodity | 21 | 2 | 7.4% | 100.0% | 0.2% |
| DYNAMIC PLUS | 15 | equal | commodity | 22 | 2 | 7.5% | 100.0% | -4.0% |
| DYNAMIC PLUS | 15 | equal | commodity | 23 | 2 | 10.7% | 100.0% | -2.8% |
| DYNAMIC PLUS | 15 | equal | commodity | 24 | 2 | 9.3% | 50.0% | -5.4% |
| DYNAMIC PLUS | 15 | equal | commodity | 25 | 2 | 14.4% | 100.0% | -2.9% |
| DYNAMIC PLUS | 15 | equal | commodity | 26 | 2 | 9.4% | 50.0% | -9.2% |
| DYNAMIC PLUS | 15 | equal | commodity | 27 | 2 | 85.4% | 100.0% | 63.7% |
| DYNAMIC PLUS | 15 | equal | commodity | 28 | 2 | 79.6% | 100.0% | 56.1% |
| DYNAMIC PLUS | 15 | equal | commodity | 29 | 2 | 83.2% | 100.0% | 56.3% |
| DYNAMIC PLUS | 15 | equal | commodity | 30 | 2 | 71.4% | 100.0% | 42.8% |
| DYNAMIC PLUS | 15 | equal | commodity | 31 | 2 | 72.4% | 100.0% | 42.8% |
| DYNAMIC PLUS | 15 | equal | commodity | 32 | 2 | 57.9% | 100.0% | 28.0% |
| DYNAMIC PLUS | 15 | equal | commodity | 33 | 2 | 56.3% | 100.0% | 23.9% |
| DYNAMIC PLUS | 15 | equal | commodity | 34 | 2 | 51.4% | 50.0% | 22.3% |
| DYNAMIC PLUS | 15 | equal | commodity | 35 | 2 | 50.3% | 50.0% | 14.7% |
| DYNAMIC PLUS | 15 | equal | commodity | 36 | 2 | 50.5% | 100.0% | 13.9% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 1 | 6 | -1.6% | 50.0% | 1.6% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 2 | 6 | -2.8% | 33.3% | -3.3% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 3 | 6 | -1.3% | 50.0% | -2.7% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 4 | 6 | -1.3% | 50.0% | -2.7% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 5 | 6 | 11.1% | 66.7% | 6.2% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 6 | 6 | -1.0% | 50.0% | -7.7% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 7 | 6 | 1.5% | 66.7% | -7.2% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 8 | 6 | 1.7% | 66.7% | -8.3% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 9 | 6 | 0.1% | 50.0% | -9.0% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 10 | 6 | -0.9% | 66.7% | -9.5% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 11 | 6 | -0.6% | 66.7% | -6.5% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 12 | 6 | -0.4% | 66.7% | -10.1% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 13 | 6 | -1.1% | 66.7% | -10.6% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 14 | 6 | -3.9% | 50.0% | -14.7% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 15 | 6 | 8.0% | 66.7% | -4.1% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 16 | 6 | 9.5% | 66.7% | -5.6% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 17 | 6 | 10.3% | 66.7% | -5.2% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 18 | 6 | -2.1% | 66.7% | -15.7% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 19 | 6 | 0.0% | 66.7% | -18.6% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 20 | 6 | -1.5% | 66.7% | -23.0% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 21 | 6 | 0.9% | 66.7% | -18.7% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 22 | 6 | 4.1% | 66.7% | -19.2% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 23 | 6 | 6.1% | 66.7% | -18.4% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 24 | 6 | 7.2% | 66.7% | -18.8% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 25 | 6 | 9.4% | 66.7% | -19.3% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 26 | 6 | 11.6% | 66.7% | -17.3% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 27 | 6 | 14.2% | 66.7% | -16.3% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 28 | 6 | 16.7% | 66.7% | -15.0% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 29 | 6 | 15.9% | 66.7% | -11.1% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 30 | 6 | 20.7% | 66.7% | -9.3% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 31 | 6 | 24.2% | 66.7% | -6.4% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 32 | 6 | 28.3% | 66.7% | -3.7% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 33 | 6 | 26.8% | 66.7% | -4.8% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 34 | 6 | 28.8% | 66.7% | -3.6% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 35 | 6 | 30.3% | 66.7% | -3.3% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 36 | 6 | 32.4% | 66.7% | -1.7% |
| DYNAMIC PLUS | 15 | equal | geographic | 1 | 3 | -0.8% | 33.3% | -2.2% |
| DYNAMIC PLUS | 15 | equal | geographic | 2 | 3 | 1.5% | 66.7% | 0.8% |
| DYNAMIC PLUS | 15 | equal | geographic | 3 | 3 | -2.3% | 33.3% | -2.0% |
| DYNAMIC PLUS | 15 | equal | geographic | 4 | 3 | 0.1% | 33.3% | -3.1% |
| DYNAMIC PLUS | 15 | equal | geographic | 5 | 3 | -0.1% | 33.3% | -3.3% |
| DYNAMIC PLUS | 15 | equal | geographic | 6 | 3 | 2.9% | 100.0% | -0.3% |
| DYNAMIC PLUS | 15 | equal | geographic | 7 | 3 | 7.5% | 66.7% | 2.2% |
| DYNAMIC PLUS | 15 | equal | geographic | 8 | 3 | 8.6% | 66.7% | 5.5% |
| DYNAMIC PLUS | 15 | equal | geographic | 9 | 3 | 7.6% | 66.7% | 7.2% |
| DYNAMIC PLUS | 15 | equal | geographic | 10 | 3 | 7.8% | 66.7% | 3.3% |
| DYNAMIC PLUS | 15 | equal | geographic | 11 | 3 | 4.0% | 66.7% | -0.6% |
| DYNAMIC PLUS | 15 | equal | geographic | 12 | 3 | 1.8% | 66.7% | -1.3% |
| DYNAMIC PLUS | 15 | equal | geographic | 13 | 3 | -8.9% | 33.3% | -6.9% |
| DYNAMIC PLUS | 15 | equal | geographic | 14 | 3 | -7.5% | 33.3% | -9.5% |
| DYNAMIC PLUS | 15 | equal | geographic | 15 | 3 | -5.1% | 33.3% | -10.0% |
| DYNAMIC PLUS | 15 | equal | geographic | 16 | 3 | -3.0% | 33.3% | -7.9% |
| DYNAMIC PLUS | 15 | equal | geographic | 17 | 3 | -1.6% | 33.3% | -12.0% |
| DYNAMIC PLUS | 15 | equal | geographic | 18 | 3 | -5.7% | 33.3% | -18.5% |
| DYNAMIC PLUS | 15 | equal | geographic | 19 | 3 | -7.3% | 33.3% | -18.5% |
| DYNAMIC PLUS | 15 | equal | geographic | 20 | 3 | -7.1% | 0.0% | -20.6% |
| DYNAMIC PLUS | 15 | equal | geographic | 21 | 3 | -0.4% | 33.3% | -20.0% |
| DYNAMIC PLUS | 15 | equal | geographic | 22 | 3 | 2.4% | 66.7% | -21.2% |
| DYNAMIC PLUS | 15 | equal | geographic | 23 | 3 | -0.2% | 66.7% | -24.2% |
| DYNAMIC PLUS | 15 | equal | geographic | 24 | 3 | 3.6% | 66.7% | -23.3% |
| DYNAMIC PLUS | 15 | equal | geographic | 25 | 3 | 7.3% | 66.7% | -21.4% |
| DYNAMIC PLUS | 15 | equal | geographic | 26 | 3 | 8.8% | 66.7% | -23.3% |
| DYNAMIC PLUS | 15 | equal | geographic | 27 | 3 | 10.3% | 66.7% | -19.8% |
| DYNAMIC PLUS | 15 | equal | geographic | 28 | 3 | 13.2% | 66.7% | -20.4% |
| DYNAMIC PLUS | 15 | equal | geographic | 29 | 3 | 18.6% | 66.7% | -15.0% |
| DYNAMIC PLUS | 15 | equal | geographic | 30 | 3 | 20.0% | 66.7% | -17.6% |
| DYNAMIC PLUS | 15 | equal | geographic | 31 | 3 | 18.2% | 66.7% | -15.8% |
| DYNAMIC PLUS | 15 | equal | geographic | 32 | 3 | 23.5% | 100.0% | -12.2% |
| DYNAMIC PLUS | 15 | equal | geographic | 33 | 3 | 24.8% | 100.0% | -11.3% |
| DYNAMIC PLUS | 15 | equal | geographic | 34 | 3 | 27.8% | 100.0% | -7.2% |
| DYNAMIC PLUS | 15 | equal | geographic | 35 | 3 | 24.1% | 100.0% | -9.1% |
| DYNAMIC PLUS | 15 | equal | geographic | 36 | 3 | 20.9% | 100.0% | -8.2% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 1 | 84 | -0.3% | 45.2% | -1.0% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 2 | 83 | 250.8% | 55.4% | 248.8% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 3 | 82 | 738.9% | 54.9% | 735.6% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 4 | 81 | 430.6% | 55.6% | 426.4% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 5 | 81 | 437.6% | 65.4% | 432.8% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 6 | 80 | 212.8% | 60.0% | 206.8% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 7 | 79 | 144.7% | 64.6% | 137.1% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 8 | 78 | 244.6% | 59.0% | 236.1% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 9 | 77 | 190.8% | 57.1% | 181.7% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 10 | 76 | 199.9% | 61.8% | 189.9% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 11 | 75 | 222.3% | 61.3% | 210.8% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 12 | 74 | 194.6% | 62.2% | 182.0% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 13 | 73 | 311.4% | 57.5% | 297.2% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 14 | 72 | 761.2% | 55.6% | 745.6% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 15 | 71 | 600.1% | 59.2% | 583.5% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 16 | 70 | 568.9% | 60.0% | 550.9% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 17 | 69 | 671.7% | 60.9% | 652.6% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 18 | 68 | 684.3% | 67.6% | 663.7% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 19 | 67 | 956.2% | 55.2% | 933.9% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 20 | 66 | 1867.1% | 60.6% | 1843.6% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 21 | 65 | 2211.1% | 56.9% | 2186.4% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 22 | 64 | 2145.6% | 64.1% | 2120.1% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 23 | 63 | 1646.9% | 65.1% | 1620.8% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 24 | 62 | 1394.8% | 66.1% | 1367.3% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 25 | 61 | 516.9% | 68.9% | 488.8% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 26 | 60 | 663.7% | 68.3% | 635.0% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 27 | 59 | 1353.0% | 69.5% | 1323.6% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 28 | 58 | 928.7% | 63.8% | 899.1% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 29 | 57 | 385.3% | 61.4% | 354.7% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 30 | 56 | 255.2% | 66.1% | 223.6% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 31 | 55 | 235.9% | 61.8% | 202.9% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 32 | 54 | 305.4% | 63.0% | 272.0% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 33 | 53 | 150.9% | 62.3% | 115.6% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 34 | 52 | 156.4% | 65.4% | 120.1% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 35 | 51 | 225.0% | 66.7% | 187.5% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 36 | 50 | 292.1% | 70.0% | 253.1% |
| DYNAMIC PLUS | 15 | equal | mixed | 1 | 116 | 14.8% | 50.9% | 13.2% |
| DYNAMIC PLUS | 15 | equal | mixed | 2 | 116 | 12.3% | 51.7% | 10.1% |
| DYNAMIC PLUS | 15 | equal | mixed | 3 | 116 | 8.3% | 45.7% | 5.2% |
| DYNAMIC PLUS | 15 | equal | mixed | 4 | 116 | 7.7% | 50.0% | 3.6% |
| DYNAMIC PLUS | 15 | equal | mixed | 5 | 115 | 8.5% | 47.8% | 3.1% |
| DYNAMIC PLUS | 15 | equal | mixed | 6 | 115 | 9.5% | 53.9% | 3.5% |
| DYNAMIC PLUS | 15 | equal | mixed | 7 | 115 | 69.4% | 49.6% | 62.8% |
| DYNAMIC PLUS | 15 | equal | mixed | 8 | 115 | 74.1% | 48.7% | 66.4% |
| DYNAMIC PLUS | 15 | equal | mixed | 9 | 115 | 85.8% | 53.9% | 76.5% |
| DYNAMIC PLUS | 15 | equal | mixed | 10 | 115 | 98.8% | 56.5% | 88.6% |
| DYNAMIC PLUS | 15 | equal | mixed | 11 | 115 | 83.5% | 60.0% | 72.3% |
| DYNAMIC PLUS | 15 | equal | mixed | 12 | 115 | 86.5% | 59.1% | 74.5% |
| DYNAMIC PLUS | 15 | equal | mixed | 13 | 115 | 83.5% | 58.3% | 70.5% |
| DYNAMIC PLUS | 15 | equal | mixed | 14 | 115 | 73.3% | 60.0% | 59.7% |
| DYNAMIC PLUS | 15 | equal | mixed | 15 | 115 | 72.5% | 59.1% | 58.3% |
| DYNAMIC PLUS | 15 | equal | mixed | 16 | 115 | 70.6% | 57.4% | 55.5% |
| DYNAMIC PLUS | 15 | equal | mixed | 17 | 115 | 74.6% | 50.4% | 58.7% |
| DYNAMIC PLUS | 15 | equal | mixed | 18 | 115 | 80.3% | 53.9% | 63.6% |
| DYNAMIC PLUS | 15 | equal | mixed | 19 | 115 | 90.5% | 56.5% | 73.1% |
| DYNAMIC PLUS | 15 | equal | mixed | 20 | 115 | 94.8% | 53.9% | 76.7% |
| DYNAMIC PLUS | 15 | equal | mixed | 21 | 115 | 95.7% | 53.9% | 76.8% |
| DYNAMIC PLUS | 15 | equal | mixed | 22 | 115 | 101.8% | 60.0% | 82.0% |
| DYNAMIC PLUS | 15 | equal | mixed | 23 | 115 | 101.0% | 60.9% | 80.1% |
| DYNAMIC PLUS | 15 | equal | mixed | 24 | 115 | 99.7% | 63.5% | 78.0% |
| DYNAMIC PLUS | 15 | equal | mixed | 25 | 115 | 93.4% | 63.5% | 70.9% |
| DYNAMIC PLUS | 15 | equal | mixed | 26 | 115 | 101.3% | 59.1% | 77.7% |
| DYNAMIC PLUS | 15 | equal | mixed | 27 | 115 | 103.5% | 63.5% | 78.9% |
| DYNAMIC PLUS | 15 | equal | mixed | 28 | 115 | 109.9% | 66.1% | 84.2% |
| DYNAMIC PLUS | 15 | equal | mixed | 29 | 115 | 101.1% | 63.5% | 74.4% |
| DYNAMIC PLUS | 15 | equal | mixed | 30 | 115 | 106.7% | 63.5% | 79.3% |
| DYNAMIC PLUS | 15 | equal | mixed | 31 | 115 | 124.5% | 67.8% | 96.1% |
| DYNAMIC PLUS | 15 | equal | mixed | 32 | 115 | 142.8% | 65.2% | 112.7% |
| DYNAMIC PLUS | 15 | equal | mixed | 33 | 115 | 130.8% | 70.4% | 100.2% |
| DYNAMIC PLUS | 15 | equal | mixed | 34 | 115 | 128.8% | 71.3% | 96.9% |
| DYNAMIC PLUS | 15 | equal | mixed | 35 | 115 | 124.5% | 69.6% | 91.6% |
| DYNAMIC PLUS | 15 | equal | mixed | 36 | 115 | 121.5% | 69.6% | 87.8% |
| DYNAMIC PLUS | 15 | equal | thematic | 1 | 1 | -1.9% | 0.0% | -4.7% |
| DYNAMIC PLUS | 15 | equal | thematic | 2 | 1 | -0.1% | 0.0% | -7.4% |
| DYNAMIC PLUS | 15 | equal | thematic | 3 | 1 | -2.7% | 0.0% | -11.5% |
| DYNAMIC PLUS | 15 | equal | thematic | 4 | 1 | 3.8% | 100.0% | -6.4% |
| DYNAMIC PLUS | 15 | equal | thematic | 5 | 1 | -1.4% | 0.0% | -12.5% |
| DYNAMIC PLUS | 15 | equal | thematic | 6 | 1 | 0.8% | 100.0% | -12.8% |
| DYNAMIC PLUS | 15 | equal | thematic | 7 | 1 | -2.5% | 0.0% | -11.2% |
| DYNAMIC PLUS | 15 | equal | thematic | 8 | 1 | 2.7% | 100.0% | -12.0% |
| DYNAMIC PLUS | 15 | equal | thematic | 9 | 1 | 6.3% | 100.0% | -5.7% |
| DYNAMIC PLUS | 15 | equal | thematic | 10 | 1 | 2.8% | 100.0% | -13.6% |
| DYNAMIC PLUS | 15 | equal | thematic | 11 | 1 | -7.1% | 0.0% | -18.2% |
| DYNAMIC PLUS | 15 | equal | thematic | 12 | 1 | -7.7% | 0.0% | -15.3% |
| DYNAMIC PLUS | 15 | equal | thematic | 13 | 1 | -8.7% | 0.0% | -18.5% |
| DYNAMIC PLUS | 15 | equal | thematic | 14 | 1 | -16.5% | 0.0% | -17.4% |
| DYNAMIC PLUS | 15 | equal | thematic | 15 | 1 | -17.6% | 0.0% | -19.0% |
| DYNAMIC PLUS | 15 | equal | thematic | 16 | 1 | -22.5% | 0.0% | -15.6% |
| DYNAMIC PLUS | 15 | equal | thematic | 17 | 1 | -16.0% | 0.0% | -15.7% |
| DYNAMIC PLUS | 15 | equal | thematic | 18 | 1 | -18.8% | 0.0% | -14.1% |
| DYNAMIC PLUS | 15 | equal | thematic | 19 | 1 | -25.7% | 0.0% | -12.1% |
| DYNAMIC PLUS | 15 | equal | thematic | 20 | 1 | -27.8% | 0.0% | -19.7% |
| DYNAMIC PLUS | 15 | equal | thematic | 21 | 1 | -25.5% | 0.0% | -25.0% |
| DYNAMIC PLUS | 15 | equal | thematic | 22 | 1 | -29.4% | 0.0% | -24.4% |
| DYNAMIC PLUS | 15 | equal | thematic | 23 | 1 | -21.6% | 0.0% | -23.7% |
| DYNAMIC PLUS | 15 | equal | thematic | 24 | 1 | -23.1% | 0.0% | -21.8% |
| DYNAMIC PLUS | 15 | equal | thematic | 25 | 1 | -19.3% | 0.0% | -21.3% |
| DYNAMIC PLUS | 15 | equal | thematic | 26 | 1 | -20.2% | 0.0% | -23.8% |
| DYNAMIC PLUS | 15 | equal | thematic | 27 | 1 | -18.7% | 0.0% | -21.2% |
| DYNAMIC PLUS | 15 | equal | thematic | 28 | 1 | -16.0% | 0.0% | -24.4% |
| DYNAMIC PLUS | 15 | equal | thematic | 29 | 1 | -12.9% | 0.0% | -25.2% |
| DYNAMIC PLUS | 15 | equal | thematic | 30 | 1 | -18.1% | 0.0% | -27.1% |
| DYNAMIC PLUS | 15 | equal | thematic | 31 | 1 | -21.6% | 0.0% | -26.0% |
| DYNAMIC PLUS | 15 | equal | thematic | 32 | 1 | -26.0% | 0.0% | -27.7% |
| DYNAMIC PLUS | 15 | equal | thematic | 33 | 1 | -20.4% | 0.0% | -31.2% |
| DYNAMIC PLUS | 15 | equal | thematic | 34 | 1 | -16.8% | 0.0% | -33.0% |
| DYNAMIC PLUS | 15 | equal | thematic | 35 | 1 | -15.1% | 0.0% | -31.6% |
| DYNAMIC PLUS | 15 | equal | thematic | 36 | 1 | -10.0% | 0.0% | -31.6% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 1 | 1 | -0.3% | 0.0% | 2.3% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 2 | 1 | 0.9% | 100.0% | -1.6% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 3 | 1 | -0.1% | 0.0% | -4.5% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 4 | 1 | 1.1% | 100.0% | 2.2% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 5 | 1 | 2.2% | 100.0% | 1.1% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 6 | 1 | 2.9% | 100.0% | -4.6% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 7 | 1 | 2.6% | 100.0% | -4.6% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 8 | 1 | 6.4% | 100.0% | 9.2% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 9 | 1 | 6.1% | 100.0% | 12.4% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 10 | 1 | 4.9% | 100.0% | 2.4% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 11 | 1 | 8.4% | 100.0% | 10.3% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 12 | 1 | 6.5% | 100.0% | -1.2% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 13 | 1 | 6.0% | 100.0% | -5.8% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 14 | 1 | 5.2% | 100.0% | -4.1% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 15 | 1 | 4.4% | 100.0% | -13.4% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 16 | 1 | 2.6% | 100.0% | -16.4% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 17 | 1 | 3.3% | 100.0% | -19.5% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 18 | 1 | 2.1% | 100.0% | -19.6% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 19 | 1 | 2.0% | 100.0% | -25.6% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 20 | 1 | 3.7% | 100.0% | -21.4% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 21 | 1 | 3.1% | 100.0% | -19.8% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 22 | 1 | 4.4% | 100.0% | -15.6% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 23 | 1 | 9.2% | 100.0% | -2.0% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 24 | 1 | 9.7% | 100.0% | 10.0% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 25 | 1 | 7.9% | 100.0% | -3.0% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 26 | 1 | 6.4% | 100.0% | -3.2% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 27 | 1 | 10.0% | 100.0% | 1.4% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 28 | 1 | 13.2% | 100.0% | -1.4% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 29 | 1 | 14.0% | 100.0% | -6.2% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 30 | 1 | 14.4% | 100.0% | -7.2% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 31 | 1 | 14.3% | 100.0% | -5.9% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 32 | 1 | 16.1% | 100.0% | 7.0% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 33 | 1 | 14.7% | 100.0% | 0.2% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 34 | 1 | 16.6% | 100.0% | 1.1% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 35 | 1 | 17.6% | 100.0% | -1.2% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 36 | 1 | 18.4% | 100.0% | -3.6% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 1 | 2 | 6.3% | 100.0% | 2.5% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 2 | 2 | 15.9% | 100.0% | 6.2% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 3 | 2 | 20.3% | 100.0% | 11.3% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 4 | 2 | 26.1% | 100.0% | 11.1% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 5 | 2 | 20.7% | 100.0% | 5.5% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 6 | 2 | 26.7% | 100.0% | 7.0% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 7 | 2 | 24.5% | 100.0% | 6.5% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 8 | 2 | 24.6% | 100.0% | 4.6% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 9 | 2 | 24.0% | 100.0% | 6.5% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 10 | 2 | 20.7% | 100.0% | 8.3% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 11 | 2 | 12.8% | 50.0% | 7.0% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 12 | 2 | 17.0% | 100.0% | 10.6% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 13 | 2 | 6.9% | 100.0% | 7.0% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 14 | 2 | 10.7% | 100.0% | 5.5% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 15 | 2 | 12.8% | 100.0% | 5.7% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 16 | 2 | 10.0% | 100.0% | 0.8% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 17 | 2 | 13.1% | 100.0% | 0.3% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 18 | 2 | 16.0% | 100.0% | 1.0% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 19 | 2 | 9.0% | 50.0% | -1.8% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 20 | 2 | 6.9% | 50.0% | -5.6% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 21 | 2 | 7.4% | 100.0% | 0.2% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 22 | 2 | 7.5% | 100.0% | -4.0% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 23 | 2 | 10.7% | 100.0% | -2.8% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 24 | 2 | 9.3% | 50.0% | -5.4% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 25 | 2 | 14.4% | 100.0% | -2.9% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 26 | 2 | 9.4% | 50.0% | -9.2% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 27 | 2 | 85.4% | 100.0% | 63.7% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 28 | 2 | 79.6% | 100.0% | 56.1% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 29 | 2 | 83.2% | 100.0% | 56.3% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 30 | 2 | 71.4% | 100.0% | 42.8% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 31 | 2 | 72.4% | 100.0% | 42.8% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 32 | 2 | 57.9% | 100.0% | 28.0% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 33 | 2 | 56.3% | 100.0% | 23.9% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 34 | 2 | 51.4% | 50.0% | 22.3% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 35 | 2 | 50.3% | 50.0% | 14.7% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 36 | 2 | 50.5% | 100.0% | 13.9% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 1 | 6 | -1.6% | 50.0% | 1.6% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 2 | 6 | -2.8% | 33.3% | -3.3% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 3 | 6 | -1.3% | 50.0% | -2.7% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 4 | 6 | -1.3% | 50.0% | -2.7% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 5 | 6 | 11.1% | 66.7% | 6.2% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 6 | 6 | -1.0% | 50.0% | -7.7% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 7 | 6 | 1.5% | 66.7% | -7.2% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 8 | 6 | 1.7% | 66.7% | -8.3% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 9 | 6 | 0.1% | 50.0% | -9.0% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 10 | 6 | -0.9% | 66.7% | -9.5% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 11 | 6 | -0.6% | 66.7% | -6.5% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 12 | 6 | -0.4% | 66.7% | -10.1% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 13 | 6 | -1.1% | 66.7% | -10.6% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 14 | 6 | -3.9% | 50.0% | -14.7% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 15 | 6 | 8.0% | 66.7% | -4.1% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 16 | 6 | 9.5% | 66.7% | -5.6% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 17 | 6 | 10.3% | 66.7% | -5.2% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 18 | 6 | -2.1% | 66.7% | -15.7% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 19 | 6 | 0.0% | 66.7% | -18.6% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 20 | 6 | -1.5% | 66.7% | -23.0% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 21 | 6 | 0.9% | 66.7% | -18.7% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 22 | 6 | 4.1% | 66.7% | -19.2% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 23 | 6 | 6.1% | 66.7% | -18.4% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 24 | 6 | 7.2% | 66.7% | -18.8% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 25 | 6 | 9.4% | 66.7% | -19.3% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 26 | 6 | 11.6% | 66.7% | -17.3% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 27 | 6 | 14.2% | 66.7% | -16.3% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 28 | 6 | 16.7% | 66.7% | -15.0% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 29 | 6 | 15.9% | 66.7% | -11.1% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 30 | 6 | 20.7% | 66.7% | -9.3% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 31 | 6 | 24.2% | 66.7% | -6.4% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 32 | 6 | 28.3% | 66.7% | -3.7% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 33 | 6 | 26.8% | 66.7% | -4.8% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 34 | 6 | 28.8% | 66.7% | -3.6% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 35 | 6 | 30.3% | 66.7% | -3.3% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 36 | 6 | 32.4% | 66.7% | -1.7% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 1 | 3 | -0.8% | 33.3% | -2.2% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 2 | 3 | 1.5% | 66.7% | 0.8% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 3 | 3 | -2.3% | 33.3% | -2.0% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 4 | 3 | 0.1% | 33.3% | -3.1% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 5 | 3 | -0.1% | 33.3% | -3.3% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 6 | 3 | 2.9% | 100.0% | -0.3% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 7 | 3 | 7.5% | 66.7% | 2.2% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 8 | 3 | 8.6% | 66.7% | 5.5% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 9 | 3 | 7.6% | 66.7% | 7.2% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 10 | 3 | 7.8% | 66.7% | 3.3% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 11 | 3 | 4.0% | 66.7% | -0.6% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 12 | 3 | 1.8% | 66.7% | -1.3% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 13 | 3 | -8.9% | 33.3% | -6.9% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 14 | 3 | -7.5% | 33.3% | -9.5% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 15 | 3 | -5.1% | 33.3% | -10.0% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 16 | 3 | -3.0% | 33.3% | -7.9% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 17 | 3 | -1.6% | 33.3% | -12.0% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 18 | 3 | -5.7% | 33.3% | -18.5% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 19 | 3 | -7.3% | 33.3% | -18.5% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 20 | 3 | -7.1% | 0.0% | -20.6% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 21 | 3 | -0.4% | 33.3% | -20.0% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 22 | 3 | 2.4% | 66.7% | -21.2% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 23 | 3 | -0.2% | 66.7% | -24.2% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 24 | 3 | 3.6% | 66.7% | -23.3% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 25 | 3 | 7.3% | 66.7% | -21.4% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 26 | 3 | 8.8% | 66.7% | -23.3% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 27 | 3 | 10.3% | 66.7% | -19.8% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 28 | 3 | 13.2% | 66.7% | -20.4% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 29 | 3 | 18.6% | 66.7% | -15.0% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 30 | 3 | 20.0% | 66.7% | -17.6% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 31 | 3 | 18.2% | 66.7% | -15.8% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 32 | 3 | 23.5% | 100.0% | -12.2% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 33 | 3 | 24.8% | 100.0% | -11.3% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 34 | 3 | 27.8% | 100.0% | -7.2% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 35 | 3 | 24.1% | 100.0% | -9.1% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 36 | 3 | 20.9% | 100.0% | -8.2% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 1 | 84 | -0.3% | 45.2% | -1.0% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 2 | 83 | 250.8% | 55.4% | 248.8% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 3 | 82 | 738.9% | 54.9% | 735.6% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 4 | 81 | 430.6% | 55.6% | 426.4% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 5 | 81 | 437.6% | 65.4% | 432.8% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 6 | 80 | 212.8% | 60.0% | 206.8% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 7 | 79 | 144.7% | 64.6% | 137.1% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 8 | 78 | 244.6% | 59.0% | 236.1% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 9 | 77 | 190.8% | 57.1% | 181.7% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 10 | 76 | 199.9% | 61.8% | 189.9% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 11 | 75 | 222.3% | 61.3% | 210.8% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 12 | 74 | 194.6% | 62.2% | 182.0% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 13 | 73 | 311.4% | 57.5% | 297.2% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 14 | 72 | 761.2% | 55.6% | 745.6% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 15 | 71 | 600.1% | 59.2% | 583.5% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 16 | 70 | 568.9% | 60.0% | 550.9% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 17 | 69 | 671.7% | 60.9% | 652.6% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 18 | 68 | 684.3% | 67.6% | 663.7% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 19 | 67 | 956.2% | 55.2% | 933.9% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 20 | 66 | 1867.1% | 60.6% | 1843.6% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 21 | 65 | 2211.1% | 56.9% | 2186.4% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 22 | 64 | 2145.6% | 64.1% | 2120.1% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 23 | 63 | 1646.9% | 65.1% | 1620.8% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 24 | 62 | 1394.8% | 66.1% | 1367.3% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 25 | 61 | 516.9% | 68.9% | 488.8% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 26 | 60 | 663.7% | 68.3% | 635.0% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 27 | 59 | 1353.0% | 69.5% | 1323.6% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 28 | 58 | 928.7% | 63.8% | 899.1% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 29 | 57 | 385.3% | 61.4% | 354.7% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 30 | 56 | 255.2% | 66.1% | 223.6% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 31 | 55 | 235.9% | 61.8% | 202.9% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 32 | 54 | 305.4% | 63.0% | 272.0% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 33 | 53 | 150.9% | 62.3% | 115.6% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 34 | 52 | 156.4% | 65.4% | 120.1% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 35 | 51 | 225.0% | 66.7% | 187.5% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 36 | 50 | 292.1% | 70.0% | 253.1% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 1 | 116 | 14.8% | 50.9% | 13.2% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 2 | 116 | 12.3% | 51.7% | 10.1% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 3 | 116 | 8.3% | 45.7% | 5.2% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 4 | 116 | 7.7% | 50.0% | 3.6% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 5 | 115 | 8.5% | 47.8% | 3.1% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 6 | 115 | 9.5% | 53.9% | 3.5% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 7 | 115 | 69.4% | 49.6% | 62.8% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 8 | 115 | 74.1% | 48.7% | 66.4% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 9 | 115 | 85.8% | 53.9% | 76.5% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 10 | 115 | 98.8% | 56.5% | 88.6% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 11 | 115 | 83.5% | 60.0% | 72.3% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 12 | 115 | 86.5% | 59.1% | 74.5% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 13 | 115 | 83.5% | 58.3% | 70.5% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 14 | 115 | 73.3% | 60.0% | 59.7% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 15 | 115 | 72.5% | 59.1% | 58.3% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 16 | 115 | 70.6% | 57.4% | 55.5% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 17 | 115 | 74.6% | 50.4% | 58.7% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 18 | 115 | 80.3% | 53.9% | 63.6% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 19 | 115 | 90.5% | 56.5% | 73.1% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 20 | 115 | 94.8% | 53.9% | 76.7% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 21 | 115 | 95.7% | 53.9% | 76.8% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 22 | 115 | 101.8% | 60.0% | 82.0% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 23 | 115 | 101.0% | 60.9% | 80.1% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 24 | 115 | 99.7% | 63.5% | 78.0% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 25 | 115 | 93.4% | 63.5% | 70.9% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 26 | 115 | 101.3% | 59.1% | 77.7% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 27 | 115 | 103.5% | 63.5% | 78.9% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 28 | 115 | 109.9% | 66.1% | 84.2% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 29 | 115 | 101.1% | 63.5% | 74.4% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 30 | 115 | 106.7% | 63.5% | 79.3% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 31 | 115 | 124.5% | 67.8% | 96.1% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 32 | 115 | 142.8% | 65.2% | 112.7% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 33 | 115 | 130.8% | 70.4% | 100.2% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 34 | 115 | 128.8% | 71.3% | 96.9% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 35 | 115 | 124.5% | 69.6% | 91.6% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 36 | 115 | 121.5% | 69.6% | 87.8% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 1 | 1 | -1.9% | 0.0% | -4.7% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 2 | 1 | -0.1% | 0.0% | -7.4% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 3 | 1 | -2.7% | 0.0% | -11.5% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 4 | 1 | 3.8% | 100.0% | -6.4% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 5 | 1 | -1.4% | 0.0% | -12.5% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 6 | 1 | 0.8% | 100.0% | -12.8% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 7 | 1 | -2.5% | 0.0% | -11.2% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 8 | 1 | 2.7% | 100.0% | -12.0% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 9 | 1 | 6.3% | 100.0% | -5.7% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 10 | 1 | 2.8% | 100.0% | -13.6% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 11 | 1 | -7.1% | 0.0% | -18.2% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 12 | 1 | -7.7% | 0.0% | -15.3% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 13 | 1 | -8.7% | 0.0% | -18.5% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 14 | 1 | -16.5% | 0.0% | -17.4% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 15 | 1 | -17.6% | 0.0% | -19.0% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 16 | 1 | -22.5% | 0.0% | -15.6% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 17 | 1 | -16.0% | 0.0% | -15.7% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 18 | 1 | -18.8% | 0.0% | -14.1% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 19 | 1 | -25.7% | 0.0% | -12.1% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 20 | 1 | -27.8% | 0.0% | -19.7% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 21 | 1 | -25.5% | 0.0% | -25.0% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 22 | 1 | -29.4% | 0.0% | -24.4% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 23 | 1 | -21.6% | 0.0% | -23.7% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 24 | 1 | -23.1% | 0.0% | -21.8% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 25 | 1 | -19.3% | 0.0% | -21.3% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 26 | 1 | -20.2% | 0.0% | -23.8% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 27 | 1 | -18.7% | 0.0% | -21.2% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 28 | 1 | -16.0% | 0.0% | -24.4% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 29 | 1 | -12.9% | 0.0% | -25.2% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 30 | 1 | -18.1% | 0.0% | -27.1% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 31 | 1 | -21.6% | 0.0% | -26.0% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 32 | 1 | -26.0% | 0.0% | -27.7% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 33 | 1 | -20.4% | 0.0% | -31.2% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 34 | 1 | -16.8% | 0.0% | -33.0% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 35 | 1 | -15.1% | 0.0% | -31.6% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 36 | 1 | -10.0% | 0.0% | -31.6% |
| MOMENTUM | 5 | equal | bond | 1 | 1 | -2.9% | 0.0% | -12.1% |
| MOMENTUM | 5 | equal | bond | 2 | 1 | -8.6% | 0.0% | -31.8% |
| MOMENTUM | 5 | equal | bond | 3 | 1 | -13.7% | 0.0% | -49.8% |
| MOMENTUM | 5 | equal | bond | 4 | 1 | -12.7% | 0.0% | -46.7% |
| MOMENTUM | 5 | equal | bond | 5 | 1 | -13.8% | 0.0% | -60.5% |
| MOMENTUM | 5 | equal | bond | 6 | 1 | -14.4% | 0.0% | -65.4% |
| MOMENTUM | 5 | equal | bond | 7 | 1 | -15.2% | 0.0% | -73.5% |
| MOMENTUM | 5 | equal | bond | 8 | 1 | -15.6% | 0.0% | -69.6% |
| MOMENTUM | 5 | equal | bond | 9 | 1 | -15.4% | 0.0% | -77.7% |
| MOMENTUM | 5 | equal | bond | 10 | 1 | -17.5% | 0.0% | -82.9% |
| MOMENTUM | 5 | equal | bond | 11 | 1 | -14.7% | 0.0% | -71.4% |
| MOMENTUM | 5 | equal | bond | 12 | 1 | -13.4% | 0.0% | -73.5% |
| MOMENTUM | 5 | equal | bond | 13 | 1 | -15.0% | 0.0% | -85.2% |
| MOMENTUM | 5 | equal | bond | 14 | 1 | -14.4% | 0.0% | -84.2% |
| MOMENTUM | 5 | equal | bond | 15 | 1 | -10.8% | 0.0% | -64.7% |
| MOMENTUM | 5 | equal | bond | 16 | 1 | -10.6% | 0.0% | -59.0% |
| MOMENTUM | 5 | equal | bond | 17 | 1 | -12.5% | 0.0% | -74.7% |
| MOMENTUM | 5 | equal | bond | 18 | 1 | -6.0% | 0.0% | -61.4% |
| MOMENTUM | 5 | equal | bond | 19 | 1 | -10.4% | 0.0% | -80.9% |
| MOMENTUM | 5 | equal | bond | 20 | 1 | -12.7% | 0.0% | -89.6% |
| MOMENTUM | 5 | equal | bond | 21 | 1 | -13.3% | 0.0% | -86.4% |
| MOMENTUM | 5 | equal | bond | 22 | 1 | -16.6% | 0.0% | -103.2% |
| MOMENTUM | 5 | equal | bond | 23 | 1 | -18.4% | 0.0% | -107.0% |
| MOMENTUM | 5 | equal | bond | 24 | 1 | -19.4% | 0.0% | -113.9% |
| MOMENTUM | 5 | equal | bond | 25 | 1 | -19.8% | 0.0% | -112.6% |
| MOMENTUM | 5 | equal | bond | 26 | 1 | -21.4% | 0.0% | -123.5% |
| MOMENTUM | 5 | equal | bond | 27 | 1 | -18.7% | 0.0% | -116.8% |
| MOMENTUM | 5 | equal | bond | 28 | 1 | -20.0% | 0.0% | -114.6% |
| MOMENTUM | 5 | equal | bond | 29 | 1 | -18.5% | 0.0% | -108.7% |
| MOMENTUM | 5 | equal | bond | 30 | 1 | -11.1% | 0.0% | -87.2% |
| MOMENTUM | 5 | equal | bond | 31 | 1 | -7.9% | 0.0% | -65.7% |
| MOMENTUM | 5 | equal | bond | 32 | 1 | -13.7% | 0.0% | -89.4% |
| MOMENTUM | 5 | equal | bond | 33 | 1 | -14.2% | 0.0% | -87.8% |
| MOMENTUM | 5 | equal | bond | 34 | 1 | -9.2% | 0.0% | -81.2% |
| MOMENTUM | 5 | equal | bond | 35 | 1 | -10.6% | 0.0% | -92.0% |
| MOMENTUM | 5 | equal | bond | 36 | 1 | -11.3% | 0.0% | -101.7% |
| MOMENTUM | 5 | equal | commodity | 1 | 13 | 1.0% | 38.5% | -0.5% |
| MOMENTUM | 5 | equal | commodity | 2 | 13 | 0.9% | 38.5% | -1.4% |
| MOMENTUM | 5 | equal | commodity | 3 | 13 | 2.6% | 38.5% | -1.4% |
| MOMENTUM | 5 | equal | commodity | 4 | 13 | 0.9% | 46.2% | -4.6% |
| MOMENTUM | 5 | equal | commodity | 5 | 13 | 206.1% | 46.2% | 199.2% |
| MOMENTUM | 5 | equal | commodity | 6 | 13 | 216.5% | 53.8% | 208.1% |
| MOMENTUM | 5 | equal | commodity | 7 | 13 | 2.0% | 53.8% | -7.1% |
| MOMENTUM | 5 | equal | commodity | 8 | 13 | 212.2% | 61.5% | 203.1% |
| MOMENTUM | 5 | equal | commodity | 9 | 13 | 209.8% | 61.5% | 199.2% |
| MOMENTUM | 5 | equal | commodity | 10 | 13 | 220.8% | 69.2% | 209.6% |
| MOMENTUM | 5 | equal | commodity | 11 | 13 | -0.7% | 61.5% | -12.8% |
| MOMENTUM | 5 | equal | commodity | 12 | 13 | -0.9% | 53.8% | -13.6% |
| MOMENTUM | 5 | equal | commodity | 13 | 13 | -1.8% | 46.2% | -15.6% |
| MOMENTUM | 5 | equal | commodity | 14 | 13 | -3.1% | 38.5% | -17.6% |
| MOMENTUM | 5 | equal | commodity | 15 | 13 | 218.4% | 53.8% | 203.3% |
| MOMENTUM | 5 | equal | commodity | 16 | 13 | 446.3% | 38.5% | 431.6% |
| MOMENTUM | 5 | equal | commodity | 17 | 13 | 452.6% | 38.5% | 436.8% |
| MOMENTUM | 5 | equal | commodity | 18 | 13 | 231.9% | 15.4% | 216.4% |
| MOMENTUM | 5 | equal | commodity | 19 | 13 | -11.0% | 7.7% | -26.2% |
| MOMENTUM | 5 | equal | commodity | 20 | 13 | -12.1% | 7.7% | -27.0% |
| MOMENTUM | 5 | equal | commodity | 21 | 13 | -14.1% | 7.7% | -28.9% |
| MOMENTUM | 5 | equal | commodity | 22 | 13 | -14.9% | 7.7% | -29.8% |
| MOMENTUM | 5 | equal | commodity | 23 | 13 | -16.9% | 7.7% | -32.3% |
| MOMENTUM | 5 | equal | commodity | 24 | 13 | -17.5% | 7.7% | -32.2% |
| MOMENTUM | 5 | equal | commodity | 25 | 13 | -19.5% | 7.7% | -33.3% |
| MOMENTUM | 5 | equal | commodity | 26 | 13 | -20.3% | 7.7% | -32.9% |
| MOMENTUM | 5 | equal | commodity | 27 | 13 | -22.8% | 0.0% | -35.2% |
| MOMENTUM | 5 | equal | commodity | 28 | 13 | -23.8% | 0.0% | -35.2% |
| MOMENTUM | 5 | equal | commodity | 29 | 13 | -24.9% | 0.0% | -36.4% |
| MOMENTUM | 5 | equal | commodity | 30 | 13 | -25.6% | 0.0% | -38.2% |
| MOMENTUM | 5 | equal | commodity | 31 | 13 | -25.9% | 0.0% | -39.4% |
| MOMENTUM | 5 | equal | commodity | 32 | 13 | -27.4% | 0.0% | -42.1% |
| MOMENTUM | 5 | equal | commodity | 33 | 13 | -27.9% | 0.0% | -42.6% |
| MOMENTUM | 5 | equal | commodity | 34 | 13 | -28.4% | 0.0% | -44.4% |
| MOMENTUM | 5 | equal | commodity | 35 | 13 | -29.1% | 0.0% | -46.5% |
| MOMENTUM | 5 | equal | commodity | 36 | 13 | -29.1% | 0.0% | -47.3% |
| MOMENTUM | 5 | equal | equity_global_sector | 1 | 1 | -15.5% | 0.0% | -6.1% |
| MOMENTUM | 5 | equal | equity_global_sector | 2 | 1 | -16.8% | 0.0% | -4.2% |
| MOMENTUM | 5 | equal | equity_global_sector | 3 | 1 | -3.6% | 0.0% | 0.8% |
| MOMENTUM | 5 | equal | equity_global_sector | 4 | 1 | -4.9% | 0.0% | 3.7% |
| MOMENTUM | 5 | equal | equity_global_sector | 5 | 1 | 16.2% | 100.0% | 15.8% |
| MOMENTUM | 5 | equal | equity_global_sector | 6 | 1 | 41.1% | 100.0% | 36.8% |
| MOMENTUM | 5 | equal | equity_global_sector | 7 | 1 | 33.0% | 100.0% | 31.0% |
| MOMENTUM | 5 | equal | equity_global_sector | 8 | 1 | 49.1% | 100.0% | 39.2% |
| MOMENTUM | 5 | equal | equity_global_sector | 9 | 1 | 70.1% | 100.0% | 59.1% |
| MOMENTUM | 5 | equal | equity_global_sector | 10 | 1 | 60.5% | 100.0% | 46.0% |
| MOMENTUM | 5 | equal | equity_global_sector | 11 | 1 | 40.0% | 100.0% | 26.5% |
| MOMENTUM | 5 | equal | equity_global_sector | 12 | 1 | 23.9% | 100.0% | 4.9% |
| MOMENTUM | 5 | equal | equity_global_sector | 13 | 1 | 20.5% | 100.0% | 3.9% |
| MOMENTUM | 5 | equal | equity_global_sector | 14 | 1 | 36.3% | 100.0% | 21.7% |
| MOMENTUM | 5 | equal | equity_global_sector | 15 | 1 | 54.9% | 100.0% | 42.9% |
| MOMENTUM | 5 | equal | equity_global_sector | 16 | 1 | 40.8% | 100.0% | 37.0% |
| MOMENTUM | 5 | equal | equity_global_sector | 17 | 1 | 16.2% | 100.0% | 23.3% |
| MOMENTUM | 5 | equal | equity_global_sector | 18 | 1 | 22.6% | 100.0% | 19.1% |
| MOMENTUM | 5 | equal | equity_global_sector | 19 | 1 | 7.8% | 100.0% | 5.6% |
| MOMENTUM | 5 | equal | equity_global_sector | 20 | 1 | 8.6% | 100.0% | 7.3% |
| MOMENTUM | 5 | equal | equity_global_sector | 21 | 1 | 2.6% | 100.0% | -4.2% |
| MOMENTUM | 5 | equal | equity_global_sector | 22 | 1 | 23.0% | 100.0% | 10.9% |
| MOMENTUM | 5 | equal | equity_global_sector | 23 | 1 | 3.9% | 100.0% | -9.5% |
| MOMENTUM | 5 | equal | equity_global_sector | 24 | 1 | -5.0% | 0.0% | -17.0% |
| MOMENTUM | 5 | equal | equity_global_sector | 25 | 1 | -12.1% | 0.0% | -13.8% |
| MOMENTUM | 5 | equal | equity_global_sector | 26 | 1 | -8.1% | 0.0% | -14.9% |
| MOMENTUM | 5 | equal | equity_global_sector | 27 | 1 | 4.3% | 100.0% | -3.4% |
| MOMENTUM | 5 | equal | equity_global_sector | 28 | 1 | -7.9% | 0.0% | -18.6% |
| MOMENTUM | 5 | equal | equity_global_sector | 29 | 1 | -7.5% | 0.0% | -21.2% |
| MOMENTUM | 5 | equal | equity_global_sector | 30 | 1 | -13.8% | 0.0% | -26.9% |
| MOMENTUM | 5 | equal | equity_global_sector | 31 | 1 | -12.9% | 0.0% | -27.8% |
| MOMENTUM | 5 | equal | equity_global_sector | 32 | 1 | -12.4% | 0.0% | -30.6% |
| MOMENTUM | 5 | equal | equity_global_sector | 33 | 1 | -11.7% | 0.0% | -34.4% |
| MOMENTUM | 5 | equal | equity_global_sector | 34 | 1 | -10.0% | 0.0% | -32.6% |
| MOMENTUM | 5 | equal | equity_global_sector | 35 | 1 | -7.4% | 0.0% | -32.2% |
| MOMENTUM | 5 | equal | equity_global_sector | 36 | 1 | -11.6% | 0.0% | -39.9% |
| MOMENTUM | 5 | equal | leveraged_short | 1 | 174 | 70.3% | 51.7% | 69.3% |
| MOMENTUM | 5 | equal | leveraged_short | 2 | 173 | 60.3% | 48.0% | 58.4% |
| MOMENTUM | 5 | equal | leveraged_short | 3 | 172 | 2029.7% | 48.3% | 2026.9% |
| MOMENTUM | 5 | equal | leveraged_short | 4 | 171 | 794.3% | 42.1% | 790.5% |
| MOMENTUM | 5 | equal | leveraged_short | 5 | 170 | 1014.4% | 41.8% | 1009.8% |
| MOMENTUM | 5 | equal | leveraged_short | 6 | 169 | 372.9% | 42.0% | 367.3% |
| MOMENTUM | 5 | equal | leveraged_short | 7 | 168 | 122.6% | 43.5% | 116.0% |
| MOMENTUM | 5 | equal | leveraged_short | 8 | 167 | 46.7% | 43.7% | 38.8% |
| MOMENTUM | 5 | equal | leveraged_short | 9 | 166 | 78.1% | 48.8% | 69.4% |
| MOMENTUM | 5 | equal | leveraged_short | 10 | 165 | 56.5% | 46.7% | 47.0% |
| MOMENTUM | 5 | equal | leveraged_short | 11 | 164 | 81.8% | 41.5% | 71.3% |
| MOMENTUM | 5 | equal | leveraged_short | 12 | 163 | 60.6% | 43.6% | 49.2% |
| MOMENTUM | 5 | equal | leveraged_short | 13 | 162 | 56.4% | 43.8% | 44.0% |
| MOMENTUM | 5 | equal | leveraged_short | 14 | 161 | 1756.3% | 42.9% | 1742.7% |
| MOMENTUM | 5 | equal | leveraged_short | 15 | 160 | 1250.7% | 37.5% | 1235.9% |
| MOMENTUM | 5 | equal | leveraged_short | 16 | 159 | 965.9% | 34.0% | 949.7% |
| MOMENTUM | 5 | equal | leveraged_short | 17 | 158 | 1375.4% | 34.8% | 1358.1% |
| MOMENTUM | 5 | equal | leveraged_short | 18 | 157 | 1359.3% | 35.7% | 1340.9% |
| MOMENTUM | 5 | equal | leveraged_short | 19 | 156 | 1590.5% | 34.0% | 1570.7% |
| MOMENTUM | 5 | equal | leveraged_short | 20 | 155 | 4370.1% | 37.4% | 4349.2% |
| MOMENTUM | 5 | equal | leveraged_short | 21 | 154 | 5320.3% | 37.7% | 5298.2% |
| MOMENTUM | 5 | equal | leveraged_short | 22 | 153 | 5394.3% | 37.9% | 5371.2% |
| MOMENTUM | 5 | equal | leveraged_short | 23 | 152 | 3751.5% | 36.2% | 3727.4% |
| MOMENTUM | 5 | equal | leveraged_short | 24 | 151 | 3637.4% | 37.7% | 3612.2% |
| MOMENTUM | 5 | equal | leveraged_short | 25 | 150 | 951.0% | 36.7% | 924.8% |
| MOMENTUM | 5 | equal | leveraged_short | 26 | 149 | 858.7% | 36.9% | 831.6% |
| MOMENTUM | 5 | equal | leveraged_short | 27 | 148 | 3229.2% | 37.2% | 3201.2% |
| MOMENTUM | 5 | equal | leveraged_short | 28 | 147 | 2018.1% | 37.4% | 1989.1% |
| MOMENTUM | 5 | equal | leveraged_short | 29 | 146 | 523.8% | 38.4% | 494.0% |
| MOMENTUM | 5 | equal | leveraged_short | 30 | 145 | 184.2% | 33.8% | 153.2% |
| MOMENTUM | 5 | equal | leveraged_short | 31 | 144 | 216.1% | 36.1% | 183.8% |
| MOMENTUM | 5 | equal | leveraged_short | 32 | 143 | 438.4% | 35.7% | 405.1% |
| MOMENTUM | 5 | equal | leveraged_short | 33 | 142 | 46.4% | 38.7% | 11.8% |
| MOMENTUM | 5 | equal | leveraged_short | 34 | 141 | 63.4% | 37.6% | 28.0% |
| MOMENTUM | 5 | equal | leveraged_short | 35 | 140 | 73.9% | 40.0% | 37.5% |
| MOMENTUM | 5 | equal | leveraged_short | 36 | 139 | 109.4% | 41.0% | 72.0% |
| MOMENTUM | 5 | equal | mixed | 1 | 21 | 136.5% | 38.1% | 135.7% |
| MOMENTUM | 5 | equal | mixed | 2 | 21 | -2.9% | 52.4% | -6.0% |
| MOMENTUM | 5 | equal | mixed | 3 | 21 | -4.3% | 47.6% | -8.2% |
| MOMENTUM | 5 | equal | mixed | 4 | 21 | 100.6% | 38.1% | 95.6% |
| MOMENTUM | 5 | equal | mixed | 5 | 21 | 99.1% | 47.6% | 93.1% |
| MOMENTUM | 5 | equal | mixed | 6 | 21 | -6.8% | 28.6% | -13.2% |
| MOMENTUM | 5 | equal | mixed | 7 | 21 | -4.9% | 28.6% | -11.7% |
| MOMENTUM | 5 | equal | mixed | 8 | 21 | -3.5% | 47.6% | -9.7% |
| MOMENTUM | 5 | equal | mixed | 9 | 21 | -5.0% | 33.3% | -12.2% |
| MOMENTUM | 5 | equal | mixed | 10 | 21 | 132.3% | 38.1% | 123.0% |
| MOMENTUM | 5 | equal | mixed | 11 | 21 | -4.1% | 33.3% | -15.2% |
| MOMENTUM | 5 | equal | mixed | 12 | 21 | 154.7% | 42.9% | 141.9% |
| MOMENTUM | 5 | equal | mixed | 13 | 21 | 148.1% | 38.1% | 135.3% |
| MOMENTUM | 5 | equal | mixed | 14 | 21 | -5.8% | 33.3% | -18.4% |
| MOMENTUM | 5 | equal | mixed | 15 | 21 | -11.7% | 23.8% | -25.7% |
| MOMENTUM | 5 | equal | mixed | 16 | 21 | -13.6% | 28.6% | -28.1% |
| MOMENTUM | 5 | equal | mixed | 17 | 21 | -15.3% | 23.8% | -31.1% |
| MOMENTUM | 5 | equal | mixed | 18 | 21 | -17.0% | 23.8% | -33.1% |
| MOMENTUM | 5 | equal | mixed | 19 | 21 | -16.6% | 23.8% | -32.7% |
| MOMENTUM | 5 | equal | mixed | 20 | 21 | -14.9% | 28.6% | -31.4% |
| MOMENTUM | 5 | equal | mixed | 21 | 21 | -12.7% | 28.6% | -29.0% |
| MOMENTUM | 5 | equal | mixed | 22 | 21 | -14.0% | 19.0% | -30.7% |
| MOMENTUM | 5 | equal | mixed | 23 | 21 | -12.7% | 23.8% | -29.8% |
| MOMENTUM | 5 | equal | mixed | 24 | 21 | -12.7% | 23.8% | -29.8% |
| MOMENTUM | 5 | equal | mixed | 25 | 21 | -13.2% | 28.6% | -32.8% |
| MOMENTUM | 5 | equal | mixed | 26 | 21 | -12.8% | 19.0% | -33.0% |
| MOMENTUM | 5 | equal | mixed | 27 | 21 | -9.4% | 19.0% | -31.8% |
| MOMENTUM | 5 | equal | mixed | 28 | 21 | 145.2% | 23.8% | 121.3% |
| MOMENTUM | 5 | equal | mixed | 29 | 21 | -10.1% | 19.0% | -35.3% |
| MOMENTUM | 5 | equal | mixed | 30 | 21 | -10.5% | 23.8% | -35.3% |
| MOMENTUM | 5 | equal | mixed | 31 | 21 | -7.0% | 23.8% | -32.0% |
| MOMENTUM | 5 | equal | mixed | 32 | 21 | 155.3% | 28.6% | 129.1% |
| MOMENTUM | 5 | equal | mixed | 33 | 21 | -5.3% | 23.8% | -32.0% |
| MOMENTUM | 5 | equal | mixed | 34 | 21 | -7.1% | 23.8% | -36.0% |
| MOMENTUM | 5 | equal | mixed | 35 | 21 | -6.3% | 19.0% | -36.1% |
| MOMENTUM | 5 | equal | mixed | 36 | 21 | -9.4% | 28.6% | -39.3% |
| MOMENTUM | 5 | equal | thematic | 1 | 3 | 2.8% | 66.7% | -0.5% |
| MOMENTUM | 5 | equal | thematic | 2 | 3 | 7.8% | 100.0% | 2.2% |
| MOMENTUM | 5 | equal | thematic | 3 | 3 | 5.3% | 100.0% | -3.1% |
| MOMENTUM | 5 | equal | thematic | 4 | 3 | 2.9% | 66.7% | -7.5% |
| MOMENTUM | 5 | equal | thematic | 5 | 3 | 8.8% | 100.0% | -4.0% |
| MOMENTUM | 5 | equal | thematic | 6 | 3 | 8.6% | 100.0% | -5.9% |
| MOMENTUM | 5 | equal | thematic | 7 | 3 | 11.4% | 100.0% | -2.8% |
| MOMENTUM | 5 | equal | thematic | 8 | 3 | 14.7% | 100.0% | -0.1% |
| MOMENTUM | 5 | equal | thematic | 9 | 3 | 21.8% | 100.0% | 4.9% |
| MOMENTUM | 5 | equal | thematic | 10 | 3 | 20.1% | 100.0% | 4.4% |
| MOMENTUM | 5 | equal | thematic | 11 | 3 | 15.1% | 66.7% | -2.4% |
| MOMENTUM | 5 | equal | thematic | 12 | 3 | 9.4% | 33.3% | -4.2% |
| MOMENTUM | 5 | equal | thematic | 13 | 3 | 10.1% | 66.7% | -4.6% |
| MOMENTUM | 5 | equal | thematic | 14 | 3 | -1.4% | 66.7% | -12.0% |
| MOMENTUM | 5 | equal | thematic | 15 | 3 | -11.1% | 0.0% | -17.6% |
| MOMENTUM | 5 | equal | thematic | 16 | 3 | -17.1% | 33.3% | -21.8% |
| MOMENTUM | 5 | equal | thematic | 17 | 3 | -21.6% | 0.0% | -22.5% |
| MOMENTUM | 5 | equal | thematic | 18 | 3 | -20.8% | 0.0% | -22.7% |
| MOMENTUM | 5 | equal | thematic | 19 | 3 | -26.4% | 0.0% | -20.9% |
| MOMENTUM | 5 | equal | thematic | 20 | 3 | -26.9% | 0.0% | -22.5% |
| MOMENTUM | 5 | equal | thematic | 21 | 3 | -28.1% | 0.0% | -26.6% |
| MOMENTUM | 5 | equal | thematic | 22 | 3 | -32.8% | 0.0% | -29.2% |
| MOMENTUM | 5 | equal | thematic | 23 | 3 | -32.3% | 0.0% | -31.4% |
| MOMENTUM | 5 | equal | thematic | 24 | 3 | -30.8% | 0.0% | -34.0% |
| MOMENTUM | 5 | equal | thematic | 25 | 3 | -32.5% | 0.0% | -34.0% |
| MOMENTUM | 5 | equal | thematic | 26 | 3 | -31.7% | 0.0% | -37.3% |
| MOMENTUM | 5 | equal | thematic | 27 | 3 | -31.3% | 0.0% | -35.9% |
| MOMENTUM | 5 | equal | thematic | 28 | 3 | -26.1% | 0.0% | -33.5% |
| MOMENTUM | 5 | equal | thematic | 29 | 3 | -23.9% | 0.0% | -35.2% |
| MOMENTUM | 5 | equal | thematic | 30 | 3 | -22.1% | 0.0% | -33.2% |
| MOMENTUM | 5 | equal | thematic | 31 | 3 | -25.0% | 0.0% | -35.6% |
| MOMENTUM | 5 | equal | thematic | 32 | 3 | -27.2% | 0.0% | -36.7% |
| MOMENTUM | 5 | equal | thematic | 33 | 3 | -27.4% | 0.0% | -37.9% |
| MOMENTUM | 5 | equal | thematic | 34 | 3 | -23.1% | 0.0% | -36.7% |
| MOMENTUM | 5 | equal | thematic | 35 | 3 | -21.6% | 0.0% | -36.2% |
| MOMENTUM | 5 | equal | thematic | 36 | 3 | -17.1% | 0.0% | -36.8% |
| MOMENTUM | 5 | inverse_vol | commodity | 1 | 14 | 0.4% | 35.7% | -0.8% |
| MOMENTUM | 5 | inverse_vol | commodity | 2 | 14 | 0.5% | 42.9% | -2.6% |
| MOMENTUM | 5 | inverse_vol | commodity | 3 | 14 | 0.5% | 42.9% | -3.2% |
| MOMENTUM | 5 | inverse_vol | commodity | 4 | 14 | 0.6% | 42.9% | -4.7% |
| MOMENTUM | 5 | inverse_vol | commodity | 5 | 14 | 0.5% | 50.0% | -5.0% |
| MOMENTUM | 5 | inverse_vol | commodity | 6 | 14 | 95.8% | 57.1% | 89.9% |
| MOMENTUM | 5 | inverse_vol | commodity | 7 | 14 | 1.7% | 57.1% | -5.7% |
| MOMENTUM | 5 | inverse_vol | commodity | 8 | 14 | -2.0% | 42.9% | -8.1% |
| MOMENTUM | 5 | inverse_vol | commodity | 9 | 14 | -0.4% | 57.1% | -7.8% |
| MOMENTUM | 5 | inverse_vol | commodity | 10 | 14 | -1.2% | 57.1% | -8.9% |
| MOMENTUM | 5 | inverse_vol | commodity | 11 | 14 | -1.5% | 57.1% | -9.4% |
| MOMENTUM | 5 | inverse_vol | commodity | 12 | 14 | -0.1% | 57.1% | -8.9% |
| MOMENTUM | 5 | inverse_vol | commodity | 13 | 14 | -0.7% | 57.1% | -10.1% |
| MOMENTUM | 5 | inverse_vol | commodity | 14 | 14 | -2.4% | 50.0% | -11.2% |
| MOMENTUM | 5 | inverse_vol | commodity | 15 | 14 | -2.5% | 57.1% | -13.4% |
| MOMENTUM | 5 | inverse_vol | commodity | 16 | 14 | 97.0% | 57.1% | 86.2% |
| MOMENTUM | 5 | inverse_vol | commodity | 17 | 14 | 92.6% | 57.1% | 80.4% |
| MOMENTUM | 5 | inverse_vol | commodity | 18 | 14 | 97.6% | 57.1% | 85.5% |
| MOMENTUM | 5 | inverse_vol | commodity | 19 | 14 | -10.4% | 35.7% | -21.8% |
| MOMENTUM | 5 | inverse_vol | commodity | 20 | 14 | -11.5% | 28.6% | -22.9% |
| MOMENTUM | 5 | inverse_vol | commodity | 21 | 14 | -12.4% | 28.6% | -24.2% |
| MOMENTUM | 5 | inverse_vol | commodity | 22 | 14 | -12.1% | 14.3% | -23.7% |
| MOMENTUM | 5 | inverse_vol | commodity | 23 | 14 | -15.0% | 14.3% | -27.4% |
| MOMENTUM | 5 | inverse_vol | commodity | 24 | 14 | -16.4% | 7.1% | -28.4% |
| MOMENTUM | 5 | inverse_vol | commodity | 25 | 14 | -17.7% | 14.3% | -29.3% |
| MOMENTUM | 5 | inverse_vol | commodity | 26 | 14 | -18.1% | 14.3% | -29.9% |
| MOMENTUM | 5 | inverse_vol | commodity | 27 | 14 | -19.7% | 7.1% | -31.7% |
| MOMENTUM | 5 | inverse_vol | commodity | 28 | 14 | -20.7% | 7.1% | -32.2% |
| MOMENTUM | 5 | inverse_vol | commodity | 29 | 14 | -21.2% | 7.1% | -33.3% |
| MOMENTUM | 5 | inverse_vol | commodity | 30 | 14 | -23.4% | 7.1% | -36.8% |
| MOMENTUM | 5 | inverse_vol | commodity | 31 | 14 | -23.4% | 14.3% | -38.7% |
| MOMENTUM | 5 | inverse_vol | commodity | 32 | 14 | -25.8% | 0.0% | -42.4% |
| MOMENTUM | 5 | inverse_vol | commodity | 33 | 14 | -25.3% | 7.1% | -42.5% |
| MOMENTUM | 5 | inverse_vol | commodity | 34 | 14 | -24.8% | 7.1% | -42.8% |
| MOMENTUM | 5 | inverse_vol | commodity | 35 | 14 | -24.9% | 7.1% | -44.7% |
| MOMENTUM | 5 | inverse_vol | commodity | 36 | 14 | -24.5% | 14.3% | -45.5% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 1 | 6 | -1.0% | 50.0% | -1.1% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 2 | 6 | -0.5% | 50.0% | 0.3% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 3 | 6 | 3.5% | 50.0% | 4.2% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 4 | 6 | -3.8% | 50.0% | -5.4% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 5 | 6 | -3.3% | 50.0% | -7.9% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 6 | 6 | -1.5% | 66.7% | -8.6% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 7 | 6 | -4.6% | 50.0% | -11.8% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 8 | 6 | -2.6% | 66.7% | -13.1% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 9 | 6 | -1.4% | 33.3% | -14.1% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 10 | 6 | 0.1% | 66.7% | -14.8% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 11 | 6 | -3.6% | 50.0% | -20.1% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 12 | 6 | -4.9% | 33.3% | -23.6% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 13 | 6 | -8.0% | 50.0% | -26.3% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 14 | 6 | -8.3% | 50.0% | -26.1% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 15 | 6 | -8.3% | 33.3% | -27.3% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 16 | 6 | -10.4% | 33.3% | -27.4% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 17 | 6 | -13.1% | 33.3% | -31.8% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 18 | 6 | -13.4% | 33.3% | -32.9% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 19 | 6 | -15.3% | 16.7% | -35.3% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 20 | 6 | -17.0% | 16.7% | -40.1% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 21 | 6 | -15.2% | 16.7% | -36.6% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 22 | 6 | -15.9% | 16.7% | -40.9% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 23 | 6 | -16.2% | 16.7% | -39.0% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 24 | 6 | -18.8% | 16.7% | -43.9% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 25 | 6 | -18.3% | 16.7% | -42.0% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 26 | 6 | -17.8% | 16.7% | -40.3% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 27 | 6 | -16.3% | 0.0% | -39.8% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 28 | 6 | -17.1% | 16.7% | -46.4% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 29 | 6 | -17.3% | 0.0% | -43.9% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 30 | 6 | -18.6% | 0.0% | -46.6% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 31 | 6 | -17.7% | 0.0% | -43.9% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 32 | 6 | -16.4% | 0.0% | -43.5% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 33 | 6 | -15.6% | 16.7% | -44.9% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 34 | 6 | -14.6% | 33.3% | -45.4% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 35 | 6 | -13.4% | 50.0% | -45.3% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 36 | 6 | -14.4% | 50.0% | -49.7% |
| MOMENTUM | 5 | inverse_vol | geographic | 1 | 5 | -3.9% | 20.0% | -4.3% |
| MOMENTUM | 5 | inverse_vol | geographic | 2 | 5 | -2.6% | 20.0% | -5.1% |
| MOMENTUM | 5 | inverse_vol | geographic | 3 | 5 | -1.9% | 40.0% | -6.5% |
| MOMENTUM | 5 | inverse_vol | geographic | 4 | 5 | -1.2% | 60.0% | -4.9% |
| MOMENTUM | 5 | inverse_vol | geographic | 5 | 5 | 2458.9% | 60.0% | 2453.7% |
| MOMENTUM | 5 | inverse_vol | geographic | 6 | 5 | 0.7% | 40.0% | -7.6% |
| MOMENTUM | 5 | inverse_vol | geographic | 7 | 5 | -0.7% | 60.0% | -7.8% |
| MOMENTUM | 5 | inverse_vol | geographic | 8 | 5 | -6.5% | 40.0% | -13.9% |
| MOMENTUM | 5 | inverse_vol | geographic | 9 | 5 | -6.3% | 20.0% | -16.2% |
| MOMENTUM | 5 | inverse_vol | geographic | 10 | 5 | -3.6% | 40.0% | -16.5% |
| MOMENTUM | 5 | inverse_vol | geographic | 11 | 5 | -0.3% | 40.0% | -15.0% |
| MOMENTUM | 5 | inverse_vol | geographic | 12 | 5 | -3.1% | 20.0% | -19.6% |
| MOMENTUM | 5 | inverse_vol | geographic | 13 | 5 | -4.4% | 20.0% | -24.0% |
| MOMENTUM | 5 | inverse_vol | geographic | 14 | 5 | -5.7% | 40.0% | -25.3% |
| MOMENTUM | 5 | inverse_vol | geographic | 15 | 5 | 2659.1% | 40.0% | 2637.8% |
| MOMENTUM | 5 | inverse_vol | geographic | 16 | 5 | 2627.6% | 40.0% | 2604.2% |
| MOMENTUM | 5 | inverse_vol | geographic | 17 | 5 | 2765.1% | 40.0% | 2742.0% |
| MOMENTUM | 5 | inverse_vol | geographic | 18 | 5 | -4.2% | 40.0% | -27.1% |
| MOMENTUM | 5 | inverse_vol | geographic | 19 | 5 | -6.1% | 40.0% | -26.4% |
| MOMENTUM | 5 | inverse_vol | geographic | 20 | 5 | -9.0% | 20.0% | -27.5% |
| MOMENTUM | 5 | inverse_vol | geographic | 21 | 5 | -2.7% | 20.0% | -23.4% |
| MOMENTUM | 5 | inverse_vol | geographic | 22 | 5 | 0.1% | 40.0% | -23.9% |
| MOMENTUM | 5 | inverse_vol | geographic | 23 | 5 | 4.5% | 40.0% | -20.0% |
| MOMENTUM | 5 | inverse_vol | geographic | 24 | 5 | 6.5% | 60.0% | -18.5% |
| MOMENTUM | 5 | inverse_vol | geographic | 25 | 5 | 7.1% | 60.0% | -20.9% |
| MOMENTUM | 5 | inverse_vol | geographic | 26 | 5 | 3.2% | 60.0% | -19.9% |
| MOMENTUM | 5 | inverse_vol | geographic | 27 | 5 | 6.8% | 80.0% | -21.1% |
| MOMENTUM | 5 | inverse_vol | geographic | 28 | 5 | 2.3% | 60.0% | -21.7% |
| MOMENTUM | 5 | inverse_vol | geographic | 29 | 5 | -0.8% | 40.0% | -26.0% |
| MOMENTUM | 5 | inverse_vol | geographic | 30 | 5 | 6.2% | 40.0% | -21.0% |
| MOMENTUM | 5 | inverse_vol | geographic | 31 | 5 | 9.7% | 40.0% | -16.1% |
| MOMENTUM | 5 | inverse_vol | geographic | 32 | 5 | 11.6% | 60.0% | -17.2% |
| MOMENTUM | 5 | inverse_vol | geographic | 33 | 5 | 12.9% | 60.0% | -13.2% |
| MOMENTUM | 5 | inverse_vol | geographic | 34 | 5 | 11.7% | 60.0% | -13.6% |
| MOMENTUM | 5 | inverse_vol | geographic | 35 | 5 | 11.1% | 60.0% | -13.1% |
| MOMENTUM | 5 | inverse_vol | geographic | 36 | 5 | 4.1% | 60.0% | -20.5% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 1 | 142 | 11.8% | 52.8% | 11.0% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 2 | 141 | 3.7% | 48.9% | 1.9% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 3 | 140 | 1864.2% | 51.4% | 1861.3% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 4 | 139 | 732.4% | 45.3% | 728.8% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 5 | 138 | 984.2% | 44.9% | 979.6% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 6 | 137 | 339.2% | 40.9% | 333.7% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 7 | 136 | 129.3% | 41.9% | 122.8% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 8 | 135 | 65.5% | 40.7% | 57.4% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 9 | 134 | 74.0% | 47.0% | 65.1% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 10 | 133 | 69.0% | 43.6% | 59.5% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 11 | 132 | 69.6% | 43.9% | 59.1% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 12 | 131 | 57.1% | 46.6% | 45.7% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 13 | 130 | 50.4% | 44.6% | 37.9% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 14 | 129 | 1648.2% | 40.3% | 1634.6% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 15 | 128 | 1141.9% | 38.3% | 1127.0% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 16 | 127 | 882.1% | 36.2% | 865.8% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 17 | 126 | 1227.5% | 35.7% | 1210.2% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 18 | 125 | 1245.4% | 36.8% | 1226.5% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 19 | 124 | 1491.1% | 36.3% | 1470.5% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 20 | 123 | 4098.9% | 40.7% | 4076.9% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 21 | 122 | 4983.6% | 39.3% | 4960.2% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 22 | 121 | 5080.2% | 39.7% | 5055.9% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 23 | 120 | 3547.4% | 39.2% | 3522.0% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 24 | 119 | 3447.2% | 37.8% | 3420.8% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 25 | 118 | 917.8% | 41.5% | 890.2% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 26 | 117 | 830.7% | 39.3% | 802.1% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 27 | 116 | 3105.1% | 38.8% | 3075.7% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 28 | 115 | 1955.4% | 38.3% | 1925.3% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 29 | 114 | 476.6% | 40.4% | 445.7% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 30 | 113 | 175.5% | 39.8% | 143.6% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 31 | 112 | 211.1% | 36.6% | 177.9% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 32 | 111 | 457.1% | 36.9% | 422.9% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 33 | 110 | 47.4% | 39.1% | 12.0% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 34 | 109 | 94.6% | 37.6% | 57.9% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 35 | 108 | 143.6% | 41.7% | 105.9% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 36 | 107 | 167.2% | 43.9% | 128.5% |
| MOMENTUM | 5 | inverse_vol | mixed | 1 | 43 | 242.7% | 51.2% | 240.8% |
| MOMENTUM | 5 | inverse_vol | mixed | 2 | 43 | -2.3% | 37.2% | -5.6% |
| MOMENTUM | 5 | inverse_vol | mixed | 3 | 43 | 105.3% | 41.9% | 101.2% |
| MOMENTUM | 5 | inverse_vol | mixed | 4 | 43 | 110.7% | 46.5% | 104.9% |
| MOMENTUM | 5 | inverse_vol | mixed | 5 | 43 | -2.8% | 39.5% | -9.3% |
| MOMENTUM | 5 | inverse_vol | mixed | 6 | 43 | -2.6% | 41.9% | -10.0% |
| MOMENTUM | 5 | inverse_vol | mixed | 7 | 43 | -1.8% | 44.2% | -10.3% |
| MOMENTUM | 5 | inverse_vol | mixed | 8 | 43 | -1.6% | 39.5% | -9.8% |
| MOMENTUM | 5 | inverse_vol | mixed | 9 | 43 | -0.8% | 48.8% | -9.9% |
| MOMENTUM | 5 | inverse_vol | mixed | 10 | 43 | 129.5% | 51.2% | 118.8% |
| MOMENTUM | 5 | inverse_vol | mixed | 11 | 43 | 112.5% | 41.9% | 100.9% |
| MOMENTUM | 5 | inverse_vol | mixed | 12 | 43 | 261.1% | 46.5% | 248.3% |
| MOMENTUM | 5 | inverse_vol | mixed | 13 | 43 | 140.0% | 44.2% | 126.4% |
| MOMENTUM | 5 | inverse_vol | mixed | 14 | 43 | -3.0% | 37.2% | -18.2% |
| MOMENTUM | 5 | inverse_vol | mixed | 15 | 43 | 129.3% | 37.2% | 114.3% |
| MOMENTUM | 5 | inverse_vol | mixed | 16 | 43 | 136.0% | 32.6% | 120.5% |
| MOMENTUM | 5 | inverse_vol | mixed | 17 | 43 | 141.1% | 34.9% | 124.1% |
| MOMENTUM | 5 | inverse_vol | mixed | 18 | 43 | -10.0% | 30.2% | -26.9% |
| MOMENTUM | 5 | inverse_vol | mixed | 19 | 43 | -12.4% | 23.3% | -30.1% |
| MOMENTUM | 5 | inverse_vol | mixed | 20 | 43 | -12.2% | 25.6% | -30.0% |
| MOMENTUM | 5 | inverse_vol | mixed | 21 | 43 | -13.3% | 25.6% | -30.7% |
| MOMENTUM | 5 | inverse_vol | mixed | 22 | 43 | -12.8% | 25.6% | -31.3% |
| MOMENTUM | 5 | inverse_vol | mixed | 23 | 43 | -11.2% | 27.9% | -30.6% |
| MOMENTUM | 5 | inverse_vol | mixed | 24 | 43 | 178.2% | 30.2% | 158.2% |
| MOMENTUM | 5 | inverse_vol | mixed | 25 | 43 | -10.9% | 27.9% | -31.9% |
| MOMENTUM | 5 | inverse_vol | mixed | 26 | 43 | -8.1% | 27.9% | -30.8% |
| MOMENTUM | 5 | inverse_vol | mixed | 27 | 43 | -7.3% | 27.9% | -31.1% |
| MOMENTUM | 5 | inverse_vol | mixed | 28 | 43 | 136.8% | 30.2% | 111.2% |
| MOMENTUM | 5 | inverse_vol | mixed | 29 | 43 | -7.8% | 30.2% | -34.8% |
| MOMENTUM | 5 | inverse_vol | mixed | 30 | 43 | -7.1% | 32.6% | -34.5% |
| MOMENTUM | 5 | inverse_vol | mixed | 31 | 43 | -6.8% | 30.2% | -35.0% |
| MOMENTUM | 5 | inverse_vol | mixed | 32 | 43 | 144.7% | 32.6% | 115.2% |
| MOMENTUM | 5 | inverse_vol | mixed | 33 | 43 | -6.3% | 34.9% | -36.8% |
| MOMENTUM | 5 | inverse_vol | mixed | 34 | 43 | 198.0% | 39.5% | 166.9% |
| MOMENTUM | 5 | inverse_vol | mixed | 35 | 43 | 195.3% | 37.2% | 163.0% |
| MOMENTUM | 5 | inverse_vol | mixed | 36 | 43 | 206.4% | 44.2% | 173.5% |
| MOMENTUM | 5 | inverse_vol | thematic | 1 | 3 | 1.4% | 33.3% | -1.8% |
| MOMENTUM | 5 | inverse_vol | thematic | 2 | 3 | 3.8% | 66.7% | -1.8% |
| MOMENTUM | 5 | inverse_vol | thematic | 3 | 3 | 0.3% | 33.3% | -8.1% |
| MOMENTUM | 5 | inverse_vol | thematic | 4 | 3 | -1.1% | 66.7% | -11.6% |
| MOMENTUM | 5 | inverse_vol | thematic | 5 | 3 | 2.2% | 100.0% | -10.6% |
| MOMENTUM | 5 | inverse_vol | thematic | 6 | 3 | 1.4% | 33.3% | -13.1% |
| MOMENTUM | 5 | inverse_vol | thematic | 7 | 3 | 3.5% | 100.0% | -10.7% |
| MOMENTUM | 5 | inverse_vol | thematic | 8 | 3 | 6.4% | 66.7% | -8.5% |
| MOMENTUM | 5 | inverse_vol | thematic | 9 | 3 | 10.2% | 100.0% | -6.6% |
| MOMENTUM | 5 | inverse_vol | thematic | 10 | 3 | 7.6% | 100.0% | -8.0% |
| MOMENTUM | 5 | inverse_vol | thematic | 11 | 3 | 2.3% | 66.7% | -15.2% |
| MOMENTUM | 5 | inverse_vol | thematic | 12 | 3 | -1.8% | 33.3% | -15.4% |
| MOMENTUM | 5 | inverse_vol | thematic | 13 | 3 | -2.8% | 33.3% | -17.5% |
| MOMENTUM | 5 | inverse_vol | thematic | 14 | 3 | -10.4% | 0.0% | -21.0% |
| MOMENTUM | 5 | inverse_vol | thematic | 15 | 3 | -16.6% | 0.0% | -23.1% |
| MOMENTUM | 5 | inverse_vol | thematic | 16 | 3 | -21.0% | 0.0% | -25.6% |
| MOMENTUM | 5 | inverse_vol | thematic | 17 | 3 | -21.8% | 0.0% | -22.7% |
| MOMENTUM | 5 | inverse_vol | thematic | 18 | 3 | -20.5% | 0.0% | -22.4% |
| MOMENTUM | 5 | inverse_vol | thematic | 19 | 3 | -24.5% | 0.0% | -19.0% |
| MOMENTUM | 5 | inverse_vol | thematic | 20 | 3 | -25.7% | 0.0% | -21.3% |
| MOMENTUM | 5 | inverse_vol | thematic | 21 | 3 | -26.9% | 0.0% | -25.4% |
| MOMENTUM | 5 | inverse_vol | thematic | 22 | 3 | -30.3% | 0.0% | -26.6% |
| MOMENTUM | 5 | inverse_vol | thematic | 23 | 3 | -30.3% | 0.0% | -29.4% |
| MOMENTUM | 5 | inverse_vol | thematic | 24 | 3 | -29.2% | 0.0% | -32.3% |
| MOMENTUM | 5 | inverse_vol | thematic | 25 | 3 | -30.7% | 0.0% | -32.2% |
| MOMENTUM | 5 | inverse_vol | thematic | 26 | 3 | -30.6% | 0.0% | -36.3% |
| MOMENTUM | 5 | inverse_vol | thematic | 27 | 3 | -30.3% | 0.0% | -34.9% |
| MOMENTUM | 5 | inverse_vol | thematic | 28 | 3 | -27.1% | 0.0% | -34.5% |
| MOMENTUM | 5 | inverse_vol | thematic | 29 | 3 | -26.2% | 0.0% | -37.5% |
| MOMENTUM | 5 | inverse_vol | thematic | 30 | 3 | -25.7% | 0.0% | -36.8% |
| MOMENTUM | 5 | inverse_vol | thematic | 31 | 3 | -29.1% | 0.0% | -39.6% |
| MOMENTUM | 5 | inverse_vol | thematic | 32 | 3 | -31.2% | 0.0% | -40.7% |
| MOMENTUM | 5 | inverse_vol | thematic | 33 | 3 | -31.9% | 0.0% | -42.3% |
| MOMENTUM | 5 | inverse_vol | thematic | 34 | 3 | -27.9% | 0.0% | -41.5% |
| MOMENTUM | 5 | inverse_vol | thematic | 35 | 3 | -27.5% | 0.0% | -42.2% |
| MOMENTUM | 5 | inverse_vol | thematic | 36 | 3 | -24.9% | 0.0% | -44.6% |
| MOMENTUM | 10 | equal | bond | 1 | 1 | -1.2% | 0.0% | -10.4% |
| MOMENTUM | 10 | equal | bond | 2 | 1 | -3.8% | 0.0% | -27.0% |
| MOMENTUM | 10 | equal | bond | 3 | 1 | -6.8% | 0.0% | -42.9% |
| MOMENTUM | 10 | equal | bond | 4 | 1 | -5.4% | 0.0% | -39.4% |
| MOMENTUM | 10 | equal | bond | 5 | 1 | -5.3% | 0.0% | -51.9% |
| MOMENTUM | 10 | equal | bond | 6 | 1 | -5.2% | 0.0% | -56.2% |
| MOMENTUM | 10 | equal | bond | 7 | 1 | -5.8% | 0.0% | -64.1% |
| MOMENTUM | 10 | equal | bond | 8 | 1 | -5.9% | 0.0% | -60.0% |
| MOMENTUM | 10 | equal | bond | 9 | 1 | -5.7% | 0.0% | -68.1% |
| MOMENTUM | 10 | equal | bond | 10 | 1 | -7.3% | 0.0% | -72.7% |
| MOMENTUM | 10 | equal | bond | 11 | 1 | -5.3% | 0.0% | -62.0% |
| MOMENTUM | 10 | equal | bond | 12 | 1 | -4.5% | 0.0% | -64.6% |
| MOMENTUM | 10 | equal | bond | 13 | 1 | -4.8% | 0.0% | -75.0% |
| MOMENTUM | 10 | equal | bond | 14 | 1 | -4.8% | 0.0% | -74.6% |
| MOMENTUM | 10 | equal | bond | 15 | 1 | -1.7% | 0.0% | -55.6% |
| MOMENTUM | 10 | equal | bond | 16 | 1 | -1.6% | 0.0% | -50.0% |
| MOMENTUM | 10 | equal | bond | 17 | 1 | -2.3% | 0.0% | -64.6% |
| MOMENTUM | 10 | equal | bond | 18 | 1 | 2.4% | 100.0% | -52.9% |
| MOMENTUM | 10 | equal | bond | 19 | 1 | -0.8% | 0.0% | -71.3% |
| MOMENTUM | 10 | equal | bond | 20 | 1 | -2.6% | 0.0% | -79.5% |
| MOMENTUM | 10 | equal | bond | 21 | 1 | -3.9% | 0.0% | -76.9% |
| MOMENTUM | 10 | equal | bond | 22 | 1 | -6.2% | 0.0% | -92.7% |
| MOMENTUM | 10 | equal | bond | 23 | 1 | -7.3% | 0.0% | -95.8% |
| MOMENTUM | 10 | equal | bond | 24 | 1 | -7.7% | 0.0% | -102.1% |
| MOMENTUM | 10 | equal | bond | 25 | 1 | -8.5% | 0.0% | -101.3% |
| MOMENTUM | 10 | equal | bond | 26 | 1 | -9.4% | 0.0% | -111.4% |
| MOMENTUM | 10 | equal | bond | 27 | 1 | -7.1% | 0.0% | -105.2% |
| MOMENTUM | 10 | equal | bond | 28 | 1 | -8.3% | 0.0% | -102.9% |
| MOMENTUM | 10 | equal | bond | 29 | 1 | -6.9% | 0.0% | -97.1% |
| MOMENTUM | 10 | equal | bond | 30 | 1 | -1.5% | 0.0% | -77.6% |
| MOMENTUM | 10 | equal | bond | 31 | 1 | 0.7% | 100.0% | -57.1% |
| MOMENTUM | 10 | equal | bond | 32 | 1 | -3.2% | 0.0% | -78.8% |
| MOMENTUM | 10 | equal | bond | 33 | 1 | -4.5% | 0.0% | -78.1% |
| MOMENTUM | 10 | equal | bond | 34 | 1 | 0.2% | 100.0% | -71.7% |
| MOMENTUM | 10 | equal | bond | 35 | 1 | 0.6% | 100.0% | -80.8% |
| MOMENTUM | 10 | equal | bond | 36 | 1 | 0.7% | 100.0% | -89.7% |
| MOMENTUM | 10 | equal | commodity | 1 | 1 | 6.5% | 100.0% | 1.0% |
| MOMENTUM | 10 | equal | commodity | 2 | 1 | -3.8% | 0.0% | -14.5% |
| MOMENTUM | 10 | equal | commodity | 3 | 1 | -8.6% | 0.0% | -20.5% |
| MOMENTUM | 10 | equal | commodity | 4 | 1 | -9.6% | 0.0% | -20.2% |
| MOMENTUM | 10 | equal | commodity | 5 | 1 | -12.8% | 0.0% | -13.2% |
| MOMENTUM | 10 | equal | commodity | 6 | 1 | -12.4% | 0.0% | -17.8% |
| MOMENTUM | 10 | equal | commodity | 7 | 1 | -1.0% | 0.0% | -7.3% |
| MOMENTUM | 10 | equal | commodity | 8 | 1 | 10.5% | 100.0% | 1.2% |
| MOMENTUM | 10 | equal | commodity | 9 | 1 | 12.6% | 100.0% | 0.4% |
| MOMENTUM | 10 | equal | commodity | 10 | 1 | -0.9% | 0.0% | -12.6% |
| MOMENTUM | 10 | equal | commodity | 11 | 1 | -0.4% | 0.0% | -13.9% |
| MOMENTUM | 10 | equal | commodity | 12 | 1 | 6.8% | 100.0% | -10.0% |
| MOMENTUM | 10 | equal | commodity | 13 | 1 | 9.5% | 100.0% | -11.6% |
| MOMENTUM | 10 | equal | commodity | 14 | 1 | 2.6% | 100.0% | -18.4% |
| MOMENTUM | 10 | equal | commodity | 15 | 1 | -7.9% | 0.0% | -31.1% |
| MOMENTUM | 10 | equal | commodity | 16 | 1 | -18.6% | 0.0% | -45.3% |
| MOMENTUM | 10 | equal | commodity | 17 | 1 | -23.0% | 0.0% | -49.3% |
| MOMENTUM | 10 | equal | commodity | 18 | 1 | -32.2% | 0.0% | -55.2% |
| MOMENTUM | 10 | equal | commodity | 19 | 1 | -31.2% | 0.0% | -59.8% |
| MOMENTUM | 10 | equal | commodity | 20 | 1 | -25.9% | 0.0% | -51.6% |
| MOMENTUM | 10 | equal | commodity | 21 | 1 | -13.8% | 0.0% | -46.4% |
| MOMENTUM | 10 | equal | commodity | 22 | 1 | -31.8% | 0.0% | -69.6% |
| MOMENTUM | 10 | equal | commodity | 23 | 1 | -36.0% | 0.0% | -76.0% |
| MOMENTUM | 10 | equal | commodity | 24 | 1 | -38.3% | 0.0% | -81.2% |
| MOMENTUM | 10 | equal | commodity | 25 | 1 | -36.3% | 0.0% | -72.5% |
| MOMENTUM | 10 | equal | commodity | 26 | 1 | -32.4% | 0.0% | -75.7% |
| MOMENTUM | 10 | equal | commodity | 27 | 1 | -33.7% | 0.0% | -77.9% |
| MOMENTUM | 10 | equal | commodity | 28 | 1 | -33.0% | 0.0% | -78.9% |
| MOMENTUM | 10 | equal | commodity | 29 | 1 | -35.5% | 0.0% | -84.3% |
| MOMENTUM | 10 | equal | commodity | 30 | 1 | -31.8% | 0.0% | -83.3% |
| MOMENTUM | 10 | equal | commodity | 31 | 1 | -15.9% | 0.0% | -65.2% |
| MOMENTUM | 10 | equal | commodity | 32 | 1 | -15.5% | 0.0% | -68.7% |
| MOMENTUM | 10 | equal | commodity | 33 | 1 | -18.1% | 0.0% | -66.2% |
| MOMENTUM | 10 | equal | commodity | 34 | 1 | -40.9% | 0.0% | -90.7% |
| MOMENTUM | 10 | equal | commodity | 35 | 1 | -37.1% | 0.0% | -89.0% |
| MOMENTUM | 10 | equal | commodity | 36 | 1 | -36.8% | 0.0% | -85.2% |
| MOMENTUM | 10 | equal | leveraged_short | 1 | 134 | 955.6% | 49.3% | 954.6% |
| MOMENTUM | 10 | equal | leveraged_short | 2 | 133 | 737.0% | 47.4% | 735.2% |
| MOMENTUM | 10 | equal | leveraged_short | 3 | 132 | 1715.2% | 47.0% | 1712.6% |
| MOMENTUM | 10 | equal | leveraged_short | 4 | 131 | 1159.1% | 45.8% | 1155.2% |
| MOMENTUM | 10 | equal | leveraged_short | 5 | 130 | 1252.5% | 46.9% | 1247.8% |
| MOMENTUM | 10 | equal | leveraged_short | 6 | 129 | 948.9% | 44.2% | 943.1% |
| MOMENTUM | 10 | equal | leveraged_short | 7 | 128 | 1924.2% | 49.2% | 1917.4% |
| MOMENTUM | 10 | equal | leveraged_short | 8 | 127 | 2237.0% | 48.8% | 2229.1% |
| MOMENTUM | 10 | equal | leveraged_short | 9 | 126 | 2321.6% | 49.2% | 2312.7% |
| MOMENTUM | 10 | equal | leveraged_short | 10 | 125 | 1676.9% | 52.0% | 1667.3% |
| MOMENTUM | 10 | equal | leveraged_short | 11 | 124 | 1605.1% | 49.2% | 1594.4% |
| MOMENTUM | 10 | equal | leveraged_short | 12 | 123 | 521.0% | 48.8% | 509.1% |
| MOMENTUM | 10 | equal | leveraged_short | 13 | 122 | 464.7% | 50.0% | 452.0% |
| MOMENTUM | 10 | equal | leveraged_short | 14 | 121 | 2445.7% | 44.6% | 2431.8% |
| MOMENTUM | 10 | equal | leveraged_short | 15 | 120 | 1655.3% | 45.0% | 1639.9% |
| MOMENTUM | 10 | equal | leveraged_short | 16 | 119 | 804.7% | 44.5% | 788.1% |
| MOMENTUM | 10 | equal | leveraged_short | 17 | 118 | 889.6% | 46.6% | 871.6% |
| MOMENTUM | 10 | equal | leveraged_short | 18 | 117 | 907.3% | 44.4% | 887.8% |
| MOMENTUM | 10 | equal | leveraged_short | 19 | 116 | 1159.7% | 44.0% | 1138.7% |
| MOMENTUM | 10 | equal | leveraged_short | 20 | 115 | 2651.5% | 47.8% | 2629.4% |
| MOMENTUM | 10 | equal | leveraged_short | 21 | 114 | 3259.7% | 49.1% | 3236.3% |
| MOMENTUM | 10 | equal | leveraged_short | 22 | 113 | 3329.0% | 48.7% | 3304.5% |
| MOMENTUM | 10 | equal | leveraged_short | 23 | 112 | 2362.1% | 45.5% | 2336.5% |
| MOMENTUM | 10 | equal | leveraged_short | 24 | 111 | 2272.6% | 45.9% | 2246.0% |
| MOMENTUM | 10 | equal | leveraged_short | 25 | 110 | 660.9% | 45.5% | 633.4% |
| MOMENTUM | 10 | equal | leveraged_short | 26 | 109 | 557.2% | 46.8% | 528.9% |
| MOMENTUM | 10 | equal | leveraged_short | 27 | 108 | 1999.9% | 49.1% | 1970.9% |
| MOMENTUM | 10 | equal | leveraged_short | 28 | 107 | 1329.0% | 46.7% | 1299.5% |
| MOMENTUM | 10 | equal | leveraged_short | 29 | 106 | 369.9% | 47.2% | 339.7% |
| MOMENTUM | 10 | equal | leveraged_short | 30 | 105 | 153.2% | 48.6% | 121.8% |
| MOMENTUM | 10 | equal | leveraged_short | 31 | 104 | 161.5% | 42.3% | 128.9% |
| MOMENTUM | 10 | equal | leveraged_short | 32 | 103 | 307.9% | 41.7% | 274.1% |
| MOMENTUM | 10 | equal | leveraged_short | 33 | 102 | 42.0% | 43.1% | 7.0% |
| MOMENTUM | 10 | equal | leveraged_short | 34 | 101 | 35.2% | 43.6% | -0.9% |
| MOMENTUM | 10 | equal | leveraged_short | 35 | 100 | 43.2% | 49.0% | 6.0% |
| MOMENTUM | 10 | equal | leveraged_short | 36 | 99 | 60.7% | 51.5% | 22.3% |
| MOMENTUM | 10 | equal | mixed | 1 | 76 | 56.0% | 50.0% | 55.0% |
| MOMENTUM | 10 | equal | mixed | 2 | 76 | 57.7% | 61.8% | 55.3% |
| MOMENTUM | 10 | equal | mixed | 3 | 76 | 76.3% | 61.8% | 72.9% |
| MOMENTUM | 10 | equal | mixed | 4 | 76 | 89.9% | 56.6% | 85.8% |
| MOMENTUM | 10 | equal | mixed | 5 | 76 | 43.7% | 53.9% | 38.2% |
| MOMENTUM | 10 | equal | mixed | 6 | 76 | 63.5% | 51.3% | 57.4% |
| MOMENTUM | 10 | equal | mixed | 7 | 76 | 10.5% | 53.9% | 3.4% |
| MOMENTUM | 10 | equal | mixed | 8 | 76 | 42.3% | 55.3% | 34.6% |
| MOMENTUM | 10 | equal | mixed | 9 | 76 | 42.5% | 59.2% | 33.9% |
| MOMENTUM | 10 | equal | mixed | 10 | 76 | 28.9% | 52.6% | 19.1% |
| MOMENTUM | 10 | equal | mixed | 11 | 76 | 45.8% | 52.6% | 35.1% |
| MOMENTUM | 10 | equal | mixed | 12 | 76 | 22.7% | 50.0% | 11.5% |
| MOMENTUM | 10 | equal | mixed | 13 | 76 | 7.1% | 48.7% | -5.2% |
| MOMENTUM | 10 | equal | mixed | 14 | 76 | 5.4% | 46.1% | -7.6% |
| MOMENTUM | 10 | equal | mixed | 15 | 76 | 60.9% | 48.7% | 47.5% |
| MOMENTUM | 10 | equal | mixed | 16 | 76 | 74.2% | 47.4% | 60.0% |
| MOMENTUM | 10 | equal | mixed | 17 | 76 | 97.5% | 48.7% | 82.8% |
| MOMENTUM | 10 | equal | mixed | 18 | 76 | 46.3% | 43.4% | 31.3% |
| MOMENTUM | 10 | equal | mixed | 19 | 76 | 0.2% | 38.2% | -14.9% |
| MOMENTUM | 10 | equal | mixed | 20 | 76 | 16.4% | 40.8% | 0.5% |
| MOMENTUM | 10 | equal | mixed | 21 | 76 | 41.1% | 32.9% | 24.9% |
| MOMENTUM | 10 | equal | mixed | 22 | 76 | 43.6% | 38.2% | 26.9% |
| MOMENTUM | 10 | equal | mixed | 23 | 76 | 28.1% | 39.5% | 10.7% |
| MOMENTUM | 10 | equal | mixed | 24 | 76 | 28.6% | 44.7% | 10.6% |
| MOMENTUM | 10 | equal | mixed | 25 | 76 | 4.8% | 38.2% | -14.4% |
| MOMENTUM | 10 | equal | mixed | 26 | 76 | 6.8% | 38.2% | -13.3% |
| MOMENTUM | 10 | equal | mixed | 27 | 76 | 7.2% | 43.4% | -14.1% |
| MOMENTUM | 10 | equal | mixed | 28 | 76 | 15.9% | 40.8% | -6.9% |
| MOMENTUM | 10 | equal | mixed | 29 | 76 | 39.5% | 38.2% | 15.5% |
| MOMENTUM | 10 | equal | mixed | 30 | 76 | 16.3% | 36.8% | -8.1% |
| MOMENTUM | 10 | equal | mixed | 31 | 76 | 15.7% | 39.5% | -10.1% |
| MOMENTUM | 10 | equal | mixed | 32 | 76 | 15.0% | 38.2% | -11.5% |
| MOMENTUM | 10 | equal | mixed | 33 | 76 | 40.5% | 46.1% | 13.0% |
| MOMENTUM | 10 | equal | mixed | 34 | 76 | 42.6% | 42.1% | 14.2% |
| MOMENTUM | 10 | equal | mixed | 35 | 76 | 43.3% | 43.4% | 14.0% |
| MOMENTUM | 10 | equal | mixed | 36 | 76 | 44.7% | 40.8% | 14.8% |
| MOMENTUM | 10 | equal | thematic | 1 | 1 | -0.0% | 0.0% | -2.3% |
| MOMENTUM | 10 | equal | thematic | 2 | 1 | -2.1% | 0.0% | -7.3% |
| MOMENTUM | 10 | equal | thematic | 3 | 1 | -1.4% | 0.0% | -11.1% |
| MOMENTUM | 10 | equal | thematic | 4 | 1 | -6.6% | 0.0% | -17.9% |
| MOMENTUM | 10 | equal | thematic | 5 | 1 | 1.7% | 100.0% | -11.0% |
| MOMENTUM | 10 | equal | thematic | 6 | 1 | 0.3% | 100.0% | -13.5% |
| MOMENTUM | 10 | equal | thematic | 7 | 1 | 4.7% | 100.0% | -11.5% |
| MOMENTUM | 10 | equal | thematic | 8 | 1 | 0.4% | 100.0% | -10.9% |
| MOMENTUM | 10 | equal | thematic | 9 | 1 | 9.1% | 100.0% | -8.2% |
| MOMENTUM | 10 | equal | thematic | 10 | 1 | 10.8% | 100.0% | -3.8% |
| MOMENTUM | 10 | equal | thematic | 11 | 1 | 7.5% | 100.0% | -11.6% |
| MOMENTUM | 10 | equal | thematic | 12 | 1 | -7.1% | 0.0% | -20.7% |
| MOMENTUM | 10 | equal | thematic | 13 | 1 | -9.5% | 0.0% | -19.6% |
| MOMENTUM | 10 | equal | thematic | 14 | 1 | -7.1% | 0.0% | -19.3% |
| MOMENTUM | 10 | equal | thematic | 15 | 1 | -16.0% | 0.0% | -19.2% |
| MOMENTUM | 10 | equal | thematic | 16 | 1 | -21.4% | 0.0% | -25.1% |
| MOMENTUM | 10 | equal | thematic | 17 | 1 | -28.2% | 0.0% | -23.5% |
| MOMENTUM | 10 | equal | thematic | 18 | 1 | -20.4% | 0.0% | -22.4% |
| MOMENTUM | 10 | equal | thematic | 19 | 1 | -21.1% | 0.0% | -18.7% |
| MOMENTUM | 10 | equal | thematic | 20 | 1 | -27.9% | 0.0% | -16.3% |
| MOMENTUM | 10 | equal | thematic | 21 | 1 | -29.2% | 0.0% | -23.2% |
| MOMENTUM | 10 | equal | thematic | 22 | 1 | -29.5% | 0.0% | -31.3% |
| MOMENTUM | 10 | equal | thematic | 23 | 1 | -35.3% | 0.0% | -32.4% |
| MOMENTUM | 10 | equal | thematic | 24 | 1 | -28.1% | 0.0% | -32.6% |
| MOMENTUM | 10 | equal | thematic | 25 | 1 | -27.8% | 0.0% | -28.8% |
| MOMENTUM | 10 | equal | thematic | 26 | 1 | -25.7% | 0.0% | -30.0% |
| MOMENTUM | 10 | equal | thematic | 27 | 1 | -29.9% | 0.0% | -35.9% |
| MOMENTUM | 10 | equal | thematic | 28 | 1 | -23.6% | 0.0% | -28.5% |
| MOMENTUM | 10 | equal | thematic | 29 | 1 | -20.5% | 0.0% | -31.4% |
| MOMENTUM | 10 | equal | thematic | 30 | 1 | -16.7% | 0.0% | -31.6% |
| MOMENTUM | 10 | equal | thematic | 31 | 1 | -21.6% | 0.0% | -33.2% |
| MOMENTUM | 10 | equal | thematic | 32 | 1 | -25.2% | 0.0% | -32.0% |
| MOMENTUM | 10 | equal | thematic | 33 | 1 | -30.1% | 0.0% | -34.2% |
| MOMENTUM | 10 | equal | thematic | 34 | 1 | -22.9% | 0.0% | -36.2% |
| MOMENTUM | 10 | equal | thematic | 35 | 1 | -16.6% | 0.0% | -35.3% |
| MOMENTUM | 10 | equal | thematic | 36 | 1 | -16.8% | 0.0% | -35.9% |
| MOMENTUM | 10 | inverse_vol | bond | 1 | 2 | -0.4% | 0.0% | -3.7% |
| MOMENTUM | 10 | inverse_vol | bond | 2 | 2 | -0.1% | 50.0% | -13.0% |
| MOMENTUM | 10 | inverse_vol | bond | 3 | 2 | -1.4% | 50.0% | -21.7% |
| MOMENTUM | 10 | inverse_vol | bond | 4 | 2 | 0.2% | 50.0% | -16.3% |
| MOMENTUM | 10 | inverse_vol | bond | 5 | 2 | 1.0% | 50.0% | -22.9% |
| MOMENTUM | 10 | inverse_vol | bond | 6 | 2 | 1.7% | 50.0% | -27.6% |
| MOMENTUM | 10 | inverse_vol | bond | 7 | 2 | 1.4% | 50.0% | -31.3% |
| MOMENTUM | 10 | inverse_vol | bond | 8 | 2 | 3.8% | 50.0% | -21.8% |
| MOMENTUM | 10 | inverse_vol | bond | 9 | 2 | 3.7% | 50.0% | -24.3% |
| MOMENTUM | 10 | inverse_vol | bond | 10 | 2 | 1.9% | 50.0% | -32.1% |
| MOMENTUM | 10 | inverse_vol | bond | 11 | 2 | 5.1% | 50.0% | -22.3% |
| MOMENTUM | 10 | inverse_vol | bond | 12 | 2 | 4.2% | 50.0% | -29.7% |
| MOMENTUM | 10 | inverse_vol | bond | 13 | 2 | 4.1% | 50.0% | -36.9% |
| MOMENTUM | 10 | inverse_vol | bond | 14 | 2 | 4.1% | 50.0% | -35.4% |
| MOMENTUM | 10 | inverse_vol | bond | 15 | 2 | 5.2% | 100.0% | -30.6% |
| MOMENTUM | 10 | inverse_vol | bond | 16 | 2 | 4.2% | 100.0% | -29.6% |
| MOMENTUM | 10 | inverse_vol | bond | 17 | 2 | 4.6% | 100.0% | -37.9% |
| MOMENTUM | 10 | inverse_vol | bond | 18 | 2 | 5.8% | 100.0% | -32.7% |
| MOMENTUM | 10 | inverse_vol | bond | 19 | 2 | 4.4% | 100.0% | -44.7% |
| MOMENTUM | 10 | inverse_vol | bond | 20 | 2 | 4.5% | 100.0% | -46.6% |
| MOMENTUM | 10 | inverse_vol | bond | 21 | 2 | 3.6% | 50.0% | -44.4% |
| MOMENTUM | 10 | inverse_vol | bond | 22 | 2 | 3.7% | 50.0% | -49.6% |
| MOMENTUM | 10 | inverse_vol | bond | 23 | 2 | 6.4% | 50.0% | -43.6% |
| MOMENTUM | 10 | inverse_vol | bond | 24 | 2 | 6.3% | 50.0% | -40.7% |
| MOMENTUM | 10 | inverse_vol | bond | 25 | 2 | 5.1% | 50.0% | -46.8% |
| MOMENTUM | 10 | inverse_vol | bond | 26 | 2 | 4.3% | 50.0% | -51.5% |
| MOMENTUM | 10 | inverse_vol | bond | 27 | 2 | 7.1% | 50.0% | -46.3% |
| MOMENTUM | 10 | inverse_vol | bond | 28 | 2 | 8.8% | 50.0% | -45.7% |
| MOMENTUM | 10 | inverse_vol | bond | 29 | 2 | 9.9% | 50.0% | -45.3% |
| MOMENTUM | 10 | inverse_vol | bond | 30 | 2 | 12.3% | 100.0% | -36.5% |
| MOMENTUM | 10 | inverse_vol | bond | 31 | 2 | 13.3% | 100.0% | -25.7% |
| MOMENTUM | 10 | inverse_vol | bond | 32 | 2 | 13.0% | 100.0% | -29.4% |
| MOMENTUM | 10 | inverse_vol | bond | 33 | 2 | 11.4% | 100.0% | -32.7% |
| MOMENTUM | 10 | inverse_vol | bond | 34 | 2 | 14.7% | 100.0% | -29.0% |
| MOMENTUM | 10 | inverse_vol | bond | 35 | 2 | 15.7% | 100.0% | -34.3% |
| MOMENTUM | 10 | inverse_vol | bond | 36 | 2 | 16.3% | 100.0% | -39.8% |
| MOMENTUM | 10 | inverse_vol | commodity | 1 | 7 | -2.5% | 28.6% | -0.5% |
| MOMENTUM | 10 | inverse_vol | commodity | 2 | 7 | 2.9% | 71.4% | 0.0% |
| MOMENTUM | 10 | inverse_vol | commodity | 3 | 7 | 2.8% | 57.1% | -1.2% |
| MOMENTUM | 10 | inverse_vol | commodity | 4 | 7 | 6.4% | 57.1% | 0.4% |
| MOMENTUM | 10 | inverse_vol | commodity | 5 | 7 | 7.5% | 57.1% | 0.9% |
| MOMENTUM | 10 | inverse_vol | commodity | 6 | 7 | 7.2% | 57.1% | 3.5% |
| MOMENTUM | 10 | inverse_vol | commodity | 7 | 7 | 4.0% | 57.1% | -1.0% |
| MOMENTUM | 10 | inverse_vol | commodity | 8 | 7 | 3.9% | 71.4% | -2.9% |
| MOMENTUM | 10 | inverse_vol | commodity | 9 | 7 | 4.7% | 71.4% | -1.8% |
| MOMENTUM | 10 | inverse_vol | commodity | 10 | 7 | 5.2% | 71.4% | -2.0% |
| MOMENTUM | 10 | inverse_vol | commodity | 11 | 7 | 0.8% | 57.1% | -5.7% |
| MOMENTUM | 10 | inverse_vol | commodity | 12 | 7 | 2.0% | 57.1% | -7.6% |
| MOMENTUM | 10 | inverse_vol | commodity | 13 | 7 | 2.7% | 57.1% | -8.9% |
| MOMENTUM | 10 | inverse_vol | commodity | 14 | 7 | 0.5% | 71.4% | -10.6% |
| MOMENTUM | 10 | inverse_vol | commodity | 15 | 7 | -3.3% | 57.1% | -12.8% |
| MOMENTUM | 10 | inverse_vol | commodity | 16 | 7 | -10.4% | 57.1% | -21.7% |
| MOMENTUM | 10 | inverse_vol | commodity | 17 | 7 | -14.3% | 28.6% | -26.1% |
| MOMENTUM | 10 | inverse_vol | commodity | 18 | 7 | -12.6% | 42.9% | -25.3% |
| MOMENTUM | 10 | inverse_vol | commodity | 19 | 7 | -15.0% | 28.6% | -27.5% |
| MOMENTUM | 10 | inverse_vol | commodity | 20 | 7 | -14.1% | 28.6% | -28.3% |
| MOMENTUM | 10 | inverse_vol | commodity | 21 | 7 | -12.6% | 42.9% | -28.3% |
| MOMENTUM | 10 | inverse_vol | commodity | 22 | 7 | -17.7% | 42.9% | -34.1% |
| MOMENTUM | 10 | inverse_vol | commodity | 23 | 7 | 5.3% | 28.6% | -11.7% |
| MOMENTUM | 10 | inverse_vol | commodity | 24 | 7 | 5.7% | 28.6% | -14.8% |
| MOMENTUM | 10 | inverse_vol | commodity | 25 | 7 | 6.3% | 14.3% | -13.3% |
| MOMENTUM | 10 | inverse_vol | commodity | 26 | 7 | 3.3% | 14.3% | -15.7% |
| MOMENTUM | 10 | inverse_vol | commodity | 27 | 7 | 31.5% | 28.6% | 11.4% |
| MOMENTUM | 10 | inverse_vol | commodity | 28 | 7 | 28.5% | 28.6% | 7.1% |
| MOMENTUM | 10 | inverse_vol | commodity | 29 | 7 | 28.9% | 42.9% | 4.3% |
| MOMENTUM | 10 | inverse_vol | commodity | 30 | 7 | 25.1% | 42.9% | 0.0% |
| MOMENTUM | 10 | inverse_vol | commodity | 31 | 7 | 25.6% | 42.9% | -1.4% |
| MOMENTUM | 10 | inverse_vol | commodity | 32 | 7 | 22.1% | 42.9% | -4.9% |
| MOMENTUM | 10 | inverse_vol | commodity | 33 | 7 | 22.1% | 42.9% | -9.0% |
| MOMENTUM | 10 | inverse_vol | commodity | 34 | 7 | 23.7% | 42.9% | -5.9% |
| MOMENTUM | 10 | inverse_vol | commodity | 35 | 7 | 27.1% | 42.9% | -3.7% |
| MOMENTUM | 10 | inverse_vol | commodity | 36 | 7 | 31.9% | 42.9% | -1.0% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 1 | 4 | 0.3% | 50.0% | 6.5% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 2 | 4 | 0.7% | 50.0% | 4.5% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 3 | 4 | 3.1% | 50.0% | 5.5% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 4 | 4 | 5.8% | 50.0% | 10.2% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 5 | 4 | 47.5% | 75.0% | 48.4% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 6 | 4 | -2.6% | 50.0% | -2.0% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 7 | 4 | -3.2% | 50.0% | -5.2% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 8 | 4 | -7.7% | 25.0% | -9.8% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 9 | 4 | -16.1% | 0.0% | -13.4% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 10 | 4 | -16.0% | 0.0% | -17.1% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 11 | 4 | -11.2% | 25.0% | -14.8% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 12 | 4 | -16.7% | 25.0% | -21.2% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 13 | 4 | -15.0% | 25.0% | -22.2% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 14 | 4 | -19.3% | 0.0% | -25.4% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 15 | 4 | 23.6% | 25.0% | 15.4% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 16 | 4 | 23.6% | 25.0% | 14.2% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 17 | 4 | 24.1% | 25.0% | 13.4% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 18 | 4 | -17.8% | 0.0% | -31.3% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 19 | 4 | -15.2% | 0.0% | -31.0% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 20 | 4 | -17.5% | 0.0% | -33.4% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 21 | 4 | -14.1% | 25.0% | -27.0% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 22 | 4 | -14.3% | 50.0% | -29.0% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 23 | 4 | -17.0% | 25.0% | -34.8% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 24 | 4 | -17.4% | 25.0% | -36.9% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 25 | 4 | -15.0% | 50.0% | -36.9% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 26 | 4 | -15.5% | 50.0% | -39.6% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 27 | 4 | -14.4% | 50.0% | -39.7% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 28 | 4 | -13.7% | 25.0% | -37.5% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 29 | 4 | -13.4% | 25.0% | -34.6% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 30 | 4 | -8.7% | 25.0% | -34.8% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 31 | 4 | -8.7% | 25.0% | -35.7% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 32 | 4 | -7.9% | 25.0% | -34.5% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 33 | 4 | -7.5% | 25.0% | -33.6% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 34 | 4 | -6.6% | 25.0% | -34.2% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 35 | 4 | -5.0% | 50.0% | -34.7% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 36 | 4 | -5.1% | 50.0% | -36.3% |
| MOMENTUM | 10 | inverse_vol | geographic | 1 | 4 | -4.1% | 25.0% | -3.1% |
| MOMENTUM | 10 | inverse_vol | geographic | 2 | 4 | -2.1% | 25.0% | -3.3% |
| MOMENTUM | 10 | inverse_vol | geographic | 3 | 4 | 0.9% | 50.0% | -3.9% |
| MOMENTUM | 10 | inverse_vol | geographic | 4 | 4 | 4.5% | 50.0% | -2.4% |
| MOMENTUM | 10 | inverse_vol | geographic | 5 | 4 | 1.4% | 50.0% | -3.9% |
| MOMENTUM | 10 | inverse_vol | geographic | 6 | 4 | -1.5% | 25.0% | -4.0% |
| MOMENTUM | 10 | inverse_vol | geographic | 7 | 4 | -9.0% | 25.0% | -8.8% |
| MOMENTUM | 10 | inverse_vol | geographic | 8 | 4 | -13.3% | 25.0% | -11.1% |
| MOMENTUM | 10 | inverse_vol | geographic | 9 | 4 | -10.2% | 25.0% | -14.5% |
| MOMENTUM | 10 | inverse_vol | geographic | 10 | 4 | -8.6% | 25.0% | -15.9% |
| MOMENTUM | 10 | inverse_vol | geographic | 11 | 4 | -5.9% | 25.0% | -15.4% |
| MOMENTUM | 10 | inverse_vol | geographic | 12 | 4 | -4.5% | 25.0% | -19.6% |
| MOMENTUM | 10 | inverse_vol | geographic | 13 | 4 | -7.6% | 25.0% | -24.5% |
| MOMENTUM | 10 | inverse_vol | geographic | 14 | 4 | -7.9% | 25.0% | -24.6% |
| MOMENTUM | 10 | inverse_vol | geographic | 15 | 4 | -6.2% | 25.0% | -27.1% |
| MOMENTUM | 10 | inverse_vol | geographic | 16 | 4 | -4.9% | 25.0% | -30.3% |
| MOMENTUM | 10 | inverse_vol | geographic | 17 | 4 | -7.7% | 25.0% | -33.3% |
| MOMENTUM | 10 | inverse_vol | geographic | 18 | 4 | -9.8% | 25.0% | -35.6% |
| MOMENTUM | 10 | inverse_vol | geographic | 19 | 4 | -9.7% | 25.0% | -36.7% |
| MOMENTUM | 10 | inverse_vol | geographic | 20 | 4 | -11.7% | 0.0% | -38.8% |
| MOMENTUM | 10 | inverse_vol | geographic | 21 | 4 | -12.8% | 0.0% | -40.0% |
| MOMENTUM | 10 | inverse_vol | geographic | 22 | 4 | -10.5% | 25.0% | -41.6% |
| MOMENTUM | 10 | inverse_vol | geographic | 23 | 4 | -10.7% | 25.0% | -42.5% |
| MOMENTUM | 10 | inverse_vol | geographic | 24 | 4 | -9.6% | 0.0% | -39.8% |
| MOMENTUM | 10 | inverse_vol | geographic | 25 | 4 | -9.4% | 0.0% | -40.7% |
| MOMENTUM | 10 | inverse_vol | geographic | 26 | 4 | -11.4% | 0.0% | -42.1% |
| MOMENTUM | 10 | inverse_vol | geographic | 27 | 4 | -10.6% | 0.0% | -45.0% |
| MOMENTUM | 10 | inverse_vol | geographic | 28 | 4 | -11.5% | 0.0% | -47.0% |
| MOMENTUM | 10 | inverse_vol | geographic | 29 | 4 | -11.7% | 0.0% | -44.7% |
| MOMENTUM | 10 | inverse_vol | geographic | 30 | 4 | -9.3% | 0.0% | -41.9% |
| MOMENTUM | 10 | inverse_vol | geographic | 31 | 4 | -5.4% | 25.0% | -35.7% |
| MOMENTUM | 10 | inverse_vol | geographic | 32 | 4 | -5.1% | 25.0% | -36.1% |
| MOMENTUM | 10 | inverse_vol | geographic | 33 | 4 | -3.3% | 25.0% | -32.3% |
| MOMENTUM | 10 | inverse_vol | geographic | 34 | 4 | -9.5% | 0.0% | -35.0% |
| MOMENTUM | 10 | inverse_vol | geographic | 35 | 4 | -9.4% | 0.0% | -35.7% |
| MOMENTUM | 10 | inverse_vol | geographic | 36 | 4 | -6.4% | 25.0% | -35.1% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 1 | 118 | 526.3% | 44.1% | 525.4% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 2 | 117 | 439.8% | 46.2% | 437.9% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 3 | 116 | 893.9% | 44.8% | 891.1% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 4 | 115 | 573.4% | 43.5% | 569.3% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 5 | 114 | 579.7% | 47.4% | 575.0% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 6 | 113 | 375.6% | 49.6% | 369.5% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 7 | 112 | 591.4% | 50.9% | 584.2% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 8 | 111 | 635.8% | 46.8% | 627.7% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 9 | 110 | 692.4% | 48.2% | 683.4% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 10 | 109 | 541.7% | 50.5% | 531.7% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 11 | 108 | 505.6% | 44.4% | 494.5% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 12 | 107 | 221.1% | 43.0% | 209.0% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 13 | 106 | 176.2% | 45.3% | 163.1% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 14 | 105 | 950.6% | 43.8% | 936.2% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 15 | 104 | 674.1% | 45.2% | 658.5% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 16 | 103 | 368.1% | 41.7% | 351.1% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 17 | 102 | 429.0% | 43.1% | 410.5% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 18 | 101 | 434.0% | 44.6% | 414.0% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 19 | 100 | 539.9% | 44.0% | 518.3% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 20 | 99 | 1306.9% | 49.5% | 1283.9% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 21 | 98 | 1614.4% | 46.9% | 1589.8% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 22 | 97 | 1664.1% | 46.4% | 1638.6% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 23 | 96 | 1195.5% | 47.9% | 1168.8% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 24 | 95 | 1152.9% | 51.6% | 1125.3% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 25 | 94 | 361.1% | 51.1% | 332.7% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 26 | 93 | 306.2% | 49.5% | 277.0% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 27 | 92 | 1013.2% | 46.7% | 983.4% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 28 | 91 | 688.6% | 47.3% | 658.5% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 29 | 90 | 217.5% | 48.9% | 186.8% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 30 | 89 | 102.2% | 48.3% | 70.5% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 31 | 88 | 97.4% | 47.7% | 64.1% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 32 | 87 | 185.3% | 46.0% | 151.3% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 33 | 86 | 55.3% | 43.0% | 20.0% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 34 | 85 | 74.9% | 44.7% | 38.6% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 35 | 84 | 125.5% | 47.6% | 88.0% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 36 | 83 | 139.4% | 48.2% | 100.9% |
| MOMENTUM | 10 | inverse_vol | mixed | 1 | 76 | 69.4% | 60.5% | 67.4% |
| MOMENTUM | 10 | inverse_vol | mixed | 2 | 76 | 10.6% | 56.6% | 8.1% |
| MOMENTUM | 10 | inverse_vol | mixed | 3 | 76 | 37.8% | 59.2% | 34.4% |
| MOMENTUM | 10 | inverse_vol | mixed | 4 | 76 | 37.5% | 55.3% | 33.5% |
| MOMENTUM | 10 | inverse_vol | mixed | 5 | 76 | 10.2% | 53.9% | 4.8% |
| MOMENTUM | 10 | inverse_vol | mixed | 6 | 76 | 9.3% | 50.0% | 3.0% |
| MOMENTUM | 10 | inverse_vol | mixed | 7 | 76 | 9.4% | 51.3% | 2.2% |
| MOMENTUM | 10 | inverse_vol | mixed | 8 | 76 | 10.5% | 53.9% | 2.0% |
| MOMENTUM | 10 | inverse_vol | mixed | 9 | 76 | 11.5% | 59.2% | 1.8% |
| MOMENTUM | 10 | inverse_vol | mixed | 10 | 76 | 41.9% | 61.8% | 31.7% |
| MOMENTUM | 10 | inverse_vol | mixed | 11 | 76 | 39.5% | 57.9% | 28.2% |
| MOMENTUM | 10 | inverse_vol | mixed | 12 | 76 | 73.4% | 59.2% | 61.8% |
| MOMENTUM | 10 | inverse_vol | mixed | 13 | 76 | 43.4% | 61.8% | 31.0% |
| MOMENTUM | 10 | inverse_vol | mixed | 14 | 76 | 9.1% | 53.9% | -4.2% |
| MOMENTUM | 10 | inverse_vol | mixed | 15 | 76 | 42.0% | 47.4% | 27.8% |
| MOMENTUM | 10 | inverse_vol | mixed | 16 | 76 | 43.8% | 46.1% | 29.2% |
| MOMENTUM | 10 | inverse_vol | mixed | 17 | 76 | 42.0% | 43.4% | 27.1% |
| MOMENTUM | 10 | inverse_vol | mixed | 18 | 76 | 9.7% | 44.7% | -5.8% |
| MOMENTUM | 10 | inverse_vol | mixed | 19 | 76 | 7.3% | 38.2% | -8.3% |
| MOMENTUM | 10 | inverse_vol | mixed | 20 | 76 | 7.2% | 31.6% | -8.7% |
| MOMENTUM | 10 | inverse_vol | mixed | 21 | 76 | 6.6% | 38.2% | -9.6% |
| MOMENTUM | 10 | inverse_vol | mixed | 22 | 76 | 9.1% | 44.7% | -7.8% |
| MOMENTUM | 10 | inverse_vol | mixed | 23 | 76 | 10.5% | 48.7% | -7.1% |
| MOMENTUM | 10 | inverse_vol | mixed | 24 | 76 | 58.1% | 47.4% | 39.5% |
| MOMENTUM | 10 | inverse_vol | mixed | 25 | 76 | 11.6% | 46.1% | -7.9% |
| MOMENTUM | 10 | inverse_vol | mixed | 26 | 76 | 12.8% | 50.0% | -7.9% |
| MOMENTUM | 10 | inverse_vol | mixed | 27 | 76 | 13.3% | 47.4% | -8.5% |
| MOMENTUM | 10 | inverse_vol | mixed | 28 | 76 | 67.6% | 46.1% | 44.1% |
| MOMENTUM | 10 | inverse_vol | mixed | 29 | 76 | 32.8% | 46.1% | 7.9% |
| MOMENTUM | 10 | inverse_vol | mixed | 30 | 76 | 35.0% | 43.4% | 9.1% |
| MOMENTUM | 10 | inverse_vol | mixed | 31 | 76 | 33.7% | 44.7% | 6.9% |
| MOMENTUM | 10 | inverse_vol | mixed | 32 | 76 | 69.4% | 43.4% | 41.1% |
| MOMENTUM | 10 | inverse_vol | mixed | 33 | 76 | 36.5% | 46.1% | 7.5% |
| MOMENTUM | 10 | inverse_vol | mixed | 34 | 76 | 87.9% | 48.7% | 57.4% |
| MOMENTUM | 10 | inverse_vol | mixed | 35 | 76 | 87.8% | 51.3% | 56.6% |
| MOMENTUM | 10 | inverse_vol | mixed | 36 | 76 | 89.1% | 52.6% | 57.3% |
| MOMENTUM | 10 | inverse_vol | thematic | 1 | 2 | 0.1% | 50.0% | -3.5% |
| MOMENTUM | 10 | inverse_vol | thematic | 2 | 2 | -0.7% | 0.0% | -7.2% |
| MOMENTUM | 10 | inverse_vol | thematic | 3 | 2 | 1.6% | 50.0% | -6.4% |
| MOMENTUM | 10 | inverse_vol | thematic | 4 | 2 | 3.2% | 100.0% | -5.9% |
| MOMENTUM | 10 | inverse_vol | thematic | 5 | 2 | 1.5% | 50.0% | -9.3% |
| MOMENTUM | 10 | inverse_vol | thematic | 6 | 2 | 0.3% | 50.0% | -9.4% |
| MOMENTUM | 10 | inverse_vol | thematic | 7 | 2 | 2.6% | 50.0% | -7.5% |
| MOMENTUM | 10 | inverse_vol | thematic | 8 | 2 | 5.5% | 100.0% | -6.2% |
| MOMENTUM | 10 | inverse_vol | thematic | 9 | 2 | 8.2% | 100.0% | -4.4% |
| MOMENTUM | 10 | inverse_vol | thematic | 10 | 2 | -0.4% | 50.0% | -12.6% |
| MOMENTUM | 10 | inverse_vol | thematic | 11 | 2 | -5.5% | 0.0% | -13.4% |
| MOMENTUM | 10 | inverse_vol | thematic | 12 | 2 | -5.0% | 0.0% | -12.2% |
| MOMENTUM | 10 | inverse_vol | thematic | 13 | 2 | -9.9% | 0.0% | -13.9% |
| MOMENTUM | 10 | inverse_vol | thematic | 14 | 2 | -15.8% | 0.0% | -15.6% |
| MOMENTUM | 10 | inverse_vol | thematic | 15 | 2 | -20.1% | 0.0% | -16.0% |
| MOMENTUM | 10 | inverse_vol | thematic | 16 | 2 | -19.6% | 0.0% | -14.6% |
| MOMENTUM | 10 | inverse_vol | thematic | 17 | 2 | -16.8% | 0.0% | -13.0% |
| MOMENTUM | 10 | inverse_vol | thematic | 18 | 2 | -21.5% | 0.0% | -11.2% |
| MOMENTUM | 10 | inverse_vol | thematic | 19 | 2 | -25.9% | 0.0% | -13.8% |
| MOMENTUM | 10 | inverse_vol | thematic | 20 | 2 | -26.0% | 0.0% | -20.4% |
| MOMENTUM | 10 | inverse_vol | thematic | 21 | 2 | -27.2% | 0.0% | -23.1% |
| MOMENTUM | 10 | inverse_vol | thematic | 22 | 2 | -24.5% | 0.0% | -21.6% |
| MOMENTUM | 10 | inverse_vol | thematic | 23 | 2 | -20.6% | 0.0% | -19.6% |
| MOMENTUM | 10 | inverse_vol | thematic | 24 | 2 | -20.3% | 0.0% | -19.2% |
| MOMENTUM | 10 | inverse_vol | thematic | 25 | 2 | -19.4% | 0.0% | -20.8% |
| MOMENTUM | 10 | inverse_vol | thematic | 26 | 2 | -17.2% | 0.0% | -18.9% |
| MOMENTUM | 10 | inverse_vol | thematic | 27 | 2 | -13.7% | 0.0% | -17.6% |
| MOMENTUM | 10 | inverse_vol | thematic | 28 | 2 | -10.3% | 0.0% | -19.1% |
| MOMENTUM | 10 | inverse_vol | thematic | 29 | 2 | -11.2% | 0.0% | -20.4% |
| MOMENTUM | 10 | inverse_vol | thematic | 30 | 2 | -16.0% | 0.0% | -21.3% |
| MOMENTUM | 10 | inverse_vol | thematic | 31 | 2 | -20.8% | 0.0% | -22.4% |
| MOMENTUM | 10 | inverse_vol | thematic | 32 | 2 | -19.0% | 0.0% | -23.7% |
| MOMENTUM | 10 | inverse_vol | thematic | 33 | 2 | -13.5% | 0.0% | -25.3% |
| MOMENTUM | 10 | inverse_vol | thematic | 34 | 2 | -12.7% | 0.0% | -27.4% |
| MOMENTUM | 10 | inverse_vol | thematic | 35 | 2 | -8.5% | 0.0% | -25.9% |
| MOMENTUM | 10 | inverse_vol | thematic | 36 | 2 | -3.6% | 0.0% | -25.5% |
| MOMENTUM | 15 | equal | bond | 1 | 1 | -0.8% | 0.0% | -10.1% |
| MOMENTUM | 15 | equal | bond | 2 | 1 | -2.4% | 0.0% | -25.6% |
| MOMENTUM | 15 | equal | bond | 3 | 1 | -5.0% | 0.0% | -41.1% |
| MOMENTUM | 15 | equal | bond | 4 | 1 | -3.8% | 0.0% | -37.8% |
| MOMENTUM | 15 | equal | bond | 5 | 1 | -3.3% | 0.0% | -50.0% |
| MOMENTUM | 15 | equal | bond | 6 | 1 | -3.2% | 0.0% | -54.2% |
| MOMENTUM | 15 | equal | bond | 7 | 1 | -3.5% | 0.0% | -61.8% |
| MOMENTUM | 15 | equal | bond | 8 | 1 | -3.7% | 0.0% | -57.7% |
| MOMENTUM | 15 | equal | bond | 9 | 1 | -3.4% | 0.0% | -65.8% |
| MOMENTUM | 15 | equal | bond | 10 | 1 | -4.4% | 0.0% | -69.8% |
| MOMENTUM | 15 | equal | bond | 11 | 1 | -2.8% | 0.0% | -59.5% |
| MOMENTUM | 15 | equal | bond | 12 | 1 | -1.9% | 0.0% | -61.9% |
| MOMENTUM | 15 | equal | bond | 13 | 1 | -1.8% | 0.0% | -71.9% |
| MOMENTUM | 15 | equal | bond | 14 | 1 | -2.1% | 0.0% | -71.9% |
| MOMENTUM | 15 | equal | bond | 15 | 1 | 1.1% | 100.0% | -52.8% |
| MOMENTUM | 15 | equal | bond | 16 | 1 | 0.9% | 100.0% | -47.5% |
| MOMENTUM | 15 | equal | bond | 17 | 1 | 0.3% | 100.0% | -62.0% |
| MOMENTUM | 15 | equal | bond | 18 | 1 | 4.1% | 100.0% | -51.3% |
| MOMENTUM | 15 | equal | bond | 19 | 1 | 1.3% | 100.0% | -69.3% |
| MOMENTUM | 15 | equal | bond | 20 | 1 | -0.2% | 0.0% | -77.2% |
| MOMENTUM | 15 | equal | bond | 21 | 1 | -1.5% | 0.0% | -74.6% |
| MOMENTUM | 15 | equal | bond | 22 | 1 | -3.2% | 0.0% | -89.7% |
| MOMENTUM | 15 | equal | bond | 23 | 1 | -4.2% | 0.0% | -92.8% |
| MOMENTUM | 15 | equal | bond | 24 | 1 | -4.5% | 0.0% | -98.9% |
| MOMENTUM | 15 | equal | bond | 25 | 1 | -5.4% | 0.0% | -98.1% |
| MOMENTUM | 15 | equal | bond | 26 | 1 | -6.3% | 0.0% | -108.3% |
| MOMENTUM | 15 | equal | bond | 27 | 1 | -4.3% | 0.0% | -102.4% |
| MOMENTUM | 15 | equal | bond | 28 | 1 | -5.2% | 0.0% | -99.8% |
| MOMENTUM | 15 | equal | bond | 29 | 1 | -4.4% | 0.0% | -94.5% |
| MOMENTUM | 15 | equal | bond | 30 | 1 | 0.1% | 100.0% | -76.1% |
| MOMENTUM | 15 | equal | bond | 31 | 1 | 1.9% | 100.0% | -55.9% |
| MOMENTUM | 15 | equal | bond | 32 | 1 | -1.4% | 0.0% | -77.1% |
| MOMENTUM | 15 | equal | bond | 33 | 1 | -3.0% | 0.0% | -76.6% |
| MOMENTUM | 15 | equal | bond | 34 | 1 | 1.5% | 100.0% | -70.5% |
| MOMENTUM | 15 | equal | bond | 35 | 1 | 2.2% | 100.0% | -79.2% |
| MOMENTUM | 15 | equal | bond | 36 | 1 | 2.7% | 100.0% | -87.6% |
| MOMENTUM | 15 | equal | commodity | 1 | 2 | 5.6% | 100.0% | -2.0% |
| MOMENTUM | 15 | equal | commodity | 2 | 2 | 5.6% | 100.0% | -6.7% |
| MOMENTUM | 15 | equal | commodity | 3 | 2 | 10.2% | 50.0% | -1.5% |
| MOMENTUM | 15 | equal | commodity | 4 | 2 | 13.4% | 50.0% | -1.9% |
| MOMENTUM | 15 | equal | commodity | 5 | 2 | 7.7% | 50.0% | -3.2% |
| MOMENTUM | 15 | equal | commodity | 6 | 2 | 14.1% | 50.0% | -1.2% |
| MOMENTUM | 15 | equal | commodity | 7 | 2 | 20.8% | 100.0% | 5.6% |
| MOMENTUM | 15 | equal | commodity | 8 | 2 | 33.5% | 100.0% | 13.9% |
| MOMENTUM | 15 | equal | commodity | 9 | 2 | 27.4% | 100.0% | 7.5% |
| MOMENTUM | 15 | equal | commodity | 10 | 2 | 15.3% | 100.0% | -3.2% |
| MOMENTUM | 15 | equal | commodity | 11 | 2 | 23.1% | 100.0% | 5.2% |
| MOMENTUM | 15 | equal | commodity | 12 | 2 | 28.5% | 100.0% | 13.5% |
| MOMENTUM | 15 | equal | commodity | 13 | 2 | 16.3% | 100.0% | 4.9% |
| MOMENTUM | 15 | equal | commodity | 14 | 2 | 17.3% | 100.0% | 0.3% |
| MOMENTUM | 15 | equal | commodity | 15 | 2 | 14.0% | 50.0% | -3.5% |
| MOMENTUM | 15 | equal | commodity | 16 | 2 | 3.0% | 50.0% | -15.7% |
| MOMENTUM | 15 | equal | commodity | 17 | 2 | 9.0% | 50.0% | -12.5% |
| MOMENTUM | 15 | equal | commodity | 18 | 2 | 4.9% | 50.0% | -17.9% |
| MOMENTUM | 15 | equal | commodity | 19 | 2 | 1.0% | 50.0% | -25.2% |
| MOMENTUM | 15 | equal | commodity | 20 | 2 | 3.0% | 50.0% | -21.0% |
| MOMENTUM | 15 | equal | commodity | 21 | 2 | 3.1% | 50.0% | -18.8% |
| MOMENTUM | 15 | equal | commodity | 22 | 2 | -4.5% | 50.0% | -31.8% |
| MOMENTUM | 15 | equal | commodity | 23 | 2 | -3.4% | 50.0% | -32.2% |
| MOMENTUM | 15 | equal | commodity | 24 | 2 | -2.0% | 50.0% | -34.0% |
| MOMENTUM | 15 | equal | commodity | 25 | 2 | 2.8% | 50.0% | -27.4% |
| MOMENTUM | 15 | equal | commodity | 26 | 2 | 0.8% | 50.0% | -32.7% |
| MOMENTUM | 15 | equal | commodity | 27 | 2 | 1.6% | 50.0% | -33.3% |
| MOMENTUM | 15 | equal | commodity | 28 | 2 | -3.7% | 50.0% | -41.3% |
| MOMENTUM | 15 | equal | commodity | 29 | 2 | -3.7% | 50.0% | -45.2% |
| MOMENTUM | 15 | equal | commodity | 30 | 2 | -3.8% | 50.0% | -46.5% |
| MOMENTUM | 15 | equal | commodity | 31 | 2 | 3.3% | 50.0% | -39.6% |
| MOMENTUM | 15 | equal | commodity | 32 | 2 | -4.8% | 50.0% | -51.5% |
| MOMENTUM | 15 | equal | commodity | 33 | 2 | -8.6% | 50.0% | -52.6% |
| MOMENTUM | 15 | equal | commodity | 34 | 2 | -23.7% | 0.0% | -66.7% |
| MOMENTUM | 15 | equal | commodity | 35 | 2 | -20.8% | 0.0% | -67.9% |
| MOMENTUM | 15 | equal | commodity | 36 | 2 | -16.6% | 50.0% | -60.3% |
| MOMENTUM | 15 | equal | equity_global_sector | 1 | 1 | -1.9% | 0.0% | 4.2% |
| MOMENTUM | 15 | equal | equity_global_sector | 2 | 1 | 1.7% | 100.0% | 1.7% |
| MOMENTUM | 15 | equal | equity_global_sector | 3 | 1 | 6.3% | 100.0% | 6.2% |
| MOMENTUM | 15 | equal | equity_global_sector | 4 | 1 | 7.7% | 100.0% | 9.9% |
| MOMENTUM | 15 | equal | equity_global_sector | 5 | 1 | 12.7% | 100.0% | 12.6% |
| MOMENTUM | 15 | equal | equity_global_sector | 6 | 1 | 12.8% | 100.0% | 9.9% |
| MOMENTUM | 15 | equal | equity_global_sector | 7 | 1 | 17.4% | 100.0% | 12.2% |
| MOMENTUM | 15 | equal | equity_global_sector | 8 | 1 | 17.6% | 100.0% | 8.7% |
| MOMENTUM | 15 | equal | equity_global_sector | 9 | 1 | 27.9% | 100.0% | 20.6% |
| MOMENTUM | 15 | equal | equity_global_sector | 10 | 1 | 25.8% | 100.0% | 26.5% |
| MOMENTUM | 15 | equal | equity_global_sector | 11 | 1 | 12.0% | 100.0% | 26.0% |
| MOMENTUM | 15 | equal | equity_global_sector | 12 | 1 | 11.6% | 100.0% | 17.2% |
| MOMENTUM | 15 | equal | equity_global_sector | 13 | 1 | 10.4% | 100.0% | 11.2% |
| MOMENTUM | 15 | equal | equity_global_sector | 14 | 1 | 8.1% | 100.0% | 6.0% |
| MOMENTUM | 15 | equal | equity_global_sector | 15 | 1 | 8.7% | 100.0% | 1.1% |
| MOMENTUM | 15 | equal | equity_global_sector | 16 | 1 | 11.0% | 100.0% | -3.1% |
| MOMENTUM | 15 | equal | equity_global_sector | 17 | 1 | 12.8% | 100.0% | 2.1% |
| MOMENTUM | 15 | equal | equity_global_sector | 18 | 1 | 10.6% | 100.0% | 2.4% |
| MOMENTUM | 15 | equal | equity_global_sector | 19 | 1 | 15.0% | 100.0% | -5.9% |
| MOMENTUM | 15 | equal | equity_global_sector | 20 | 1 | 13.3% | 100.0% | -13.3% |
| MOMENTUM | 15 | equal | equity_global_sector | 21 | 1 | 14.3% | 100.0% | -11.9% |
| MOMENTUM | 15 | equal | equity_global_sector | 22 | 1 | 15.0% | 100.0% | -14.2% |
| MOMENTUM | 15 | equal | equity_global_sector | 23 | 1 | 28.4% | 100.0% | -4.4% |
| MOMENTUM | 15 | equal | equity_global_sector | 24 | 1 | 34.2% | 100.0% | -4.2% |
| MOMENTUM | 15 | equal | equity_global_sector | 25 | 1 | 29.7% | 100.0% | -10.8% |
| MOMENTUM | 15 | equal | equity_global_sector | 26 | 1 | 34.6% | 100.0% | -7.7% |
| MOMENTUM | 15 | equal | equity_global_sector | 27 | 1 | 36.9% | 100.0% | -6.7% |
| MOMENTUM | 15 | equal | equity_global_sector | 28 | 1 | 37.6% | 100.0% | -9.1% |
| MOMENTUM | 15 | equal | equity_global_sector | 29 | 1 | 27.6% | 100.0% | -12.9% |
| MOMENTUM | 15 | equal | equity_global_sector | 30 | 1 | 33.5% | 100.0% | -14.5% |
| MOMENTUM | 15 | equal | equity_global_sector | 31 | 1 | 33.6% | 100.0% | -11.0% |
| MOMENTUM | 15 | equal | equity_global_sector | 32 | 1 | 43.4% | 100.0% | -6.9% |
| MOMENTUM | 15 | equal | equity_global_sector | 33 | 1 | 40.9% | 100.0% | -2.6% |
| MOMENTUM | 15 | equal | equity_global_sector | 34 | 1 | 40.2% | 100.0% | 1.2% |
| MOMENTUM | 15 | equal | equity_global_sector | 35 | 1 | 47.6% | 100.0% | 5.8% |
| MOMENTUM | 15 | equal | equity_global_sector | 36 | 1 | 50.2% | 100.0% | 19.9% |
| MOMENTUM | 15 | equal | leveraged_short | 1 | 110 | 768.1% | 50.0% | 767.2% |
| MOMENTUM | 15 | equal | leveraged_short | 2 | 109 | 965.8% | 52.3% | 964.1% |
| MOMENTUM | 15 | equal | leveraged_short | 3 | 108 | 1503.9% | 50.0% | 1501.4% |
| MOMENTUM | 15 | equal | leveraged_short | 4 | 107 | 1119.6% | 54.2% | 1116.3% |
| MOMENTUM | 15 | equal | leveraged_short | 5 | 106 | 1063.8% | 55.7% | 1059.5% |
| MOMENTUM | 15 | equal | leveraged_short | 6 | 105 | 782.8% | 47.6% | 777.2% |
| MOMENTUM | 15 | equal | leveraged_short | 7 | 104 | 1578.6% | 51.0% | 1572.3% |
| MOMENTUM | 15 | equal | leveraged_short | 8 | 103 | 1844.4% | 51.5% | 1836.9% |
| MOMENTUM | 15 | equal | leveraged_short | 9 | 102 | 1915.9% | 51.0% | 1907.3% |
| MOMENTUM | 15 | equal | leveraged_short | 10 | 101 | 1369.3% | 52.5% | 1359.8% |
| MOMENTUM | 15 | equal | leveraged_short | 11 | 100 | 1332.9% | 53.0% | 1322.1% |
| MOMENTUM | 15 | equal | leveraged_short | 12 | 99 | 414.4% | 51.5% | 402.2% |
| MOMENTUM | 15 | equal | leveraged_short | 13 | 98 | 707.7% | 54.1% | 694.4% |
| MOMENTUM | 15 | equal | leveraged_short | 14 | 97 | 2239.8% | 52.6% | 2225.5% |
| MOMENTUM | 15 | equal | leveraged_short | 15 | 96 | 1541.1% | 50.0% | 1525.5% |
| MOMENTUM | 15 | equal | leveraged_short | 16 | 95 | 911.9% | 48.4% | 894.8% |
| MOMENTUM | 15 | equal | leveraged_short | 17 | 94 | 981.1% | 48.9% | 962.7% |
| MOMENTUM | 15 | equal | leveraged_short | 18 | 93 | 1049.4% | 49.5% | 1029.4% |
| MOMENTUM | 15 | equal | leveraged_short | 19 | 92 | 1785.5% | 54.3% | 1763.6% |
| MOMENTUM | 15 | equal | leveraged_short | 20 | 91 | 3195.5% | 54.9% | 3172.5% |
| MOMENTUM | 15 | equal | leveraged_short | 21 | 90 | 3732.8% | 56.7% | 3708.3% |
| MOMENTUM | 15 | equal | leveraged_short | 22 | 89 | 3478.2% | 55.1% | 3452.7% |
| MOMENTUM | 15 | equal | leveraged_short | 23 | 88 | 2675.8% | 50.0% | 2649.3% |
| MOMENTUM | 15 | equal | leveraged_short | 24 | 87 | 2064.4% | 52.9% | 2036.8% |
| MOMENTUM | 15 | equal | leveraged_short | 25 | 86 | 726.7% | 57.0% | 698.0% |
| MOMENTUM | 15 | equal | leveraged_short | 26 | 85 | 1120.6% | 52.9% | 1090.9% |
| MOMENTUM | 15 | equal | leveraged_short | 27 | 84 | 2066.6% | 53.6% | 2036.1% |
| MOMENTUM | 15 | equal | leveraged_short | 28 | 83 | 1190.0% | 53.0% | 1158.9% |
| MOMENTUM | 15 | equal | leveraged_short | 29 | 82 | 331.0% | 52.4% | 299.2% |
| MOMENTUM | 15 | equal | leveraged_short | 30 | 81 | 154.3% | 55.6% | 121.7% |
| MOMENTUM | 15 | equal | leveraged_short | 31 | 80 | 213.5% | 47.5% | 179.7% |
| MOMENTUM | 15 | equal | leveraged_short | 32 | 79 | 255.6% | 49.4% | 220.9% |
| MOMENTUM | 15 | equal | leveraged_short | 33 | 78 | 47.9% | 51.3% | 12.5% |
| MOMENTUM | 15 | equal | leveraged_short | 34 | 77 | 42.1% | 49.4% | 5.2% |
| MOMENTUM | 15 | equal | leveraged_short | 35 | 76 | 44.1% | 51.3% | 5.8% |
| MOMENTUM | 15 | equal | leveraged_short | 36 | 75 | 59.9% | 57.3% | 20.2% |
| MOMENTUM | 15 | equal | mixed | 1 | 99 | 38.1% | 53.5% | 36.9% |
| MOMENTUM | 15 | equal | mixed | 2 | 99 | 24.6% | 55.6% | 22.4% |
| MOMENTUM | 15 | equal | mixed | 3 | 99 | 31.6% | 54.5% | 28.1% |
| MOMENTUM | 15 | equal | mixed | 4 | 99 | 38.4% | 49.5% | 33.8% |
| MOMENTUM | 15 | equal | mixed | 5 | 99 | 23.3% | 49.5% | 17.6% |
| MOMENTUM | 15 | equal | mixed | 6 | 99 | 40.5% | 49.5% | 34.3% |
| MOMENTUM | 15 | equal | mixed | 7 | 99 | 13.5% | 49.5% | 6.1% |
| MOMENTUM | 15 | equal | mixed | 8 | 99 | 23.3% | 52.5% | 15.2% |
| MOMENTUM | 15 | equal | mixed | 9 | 99 | 23.8% | 53.5% | 15.0% |
| MOMENTUM | 15 | equal | mixed | 10 | 99 | 35.0% | 53.5% | 25.0% |
| MOMENTUM | 15 | equal | mixed | 11 | 99 | 22.5% | 53.5% | 11.8% |
| MOMENTUM | 15 | equal | mixed | 12 | 99 | 33.7% | 52.5% | 22.3% |
| MOMENTUM | 15 | equal | mixed | 13 | 99 | 16.9% | 49.5% | 4.8% |
| MOMENTUM | 15 | equal | mixed | 14 | 99 | 4.9% | 46.5% | -7.9% |
| MOMENTUM | 15 | equal | mixed | 15 | 99 | 35.9% | 47.5% | 22.2% |
| MOMENTUM | 15 | equal | mixed | 16 | 99 | 42.6% | 45.5% | 28.4% |
| MOMENTUM | 15 | equal | mixed | 17 | 99 | 53.7% | 43.4% | 38.8% |
| MOMENTUM | 15 | equal | mixed | 18 | 99 | 26.5% | 40.4% | 11.1% |
| MOMENTUM | 15 | equal | mixed | 19 | 99 | 15.9% | 36.4% | 0.5% |
| MOMENTUM | 15 | equal | mixed | 20 | 99 | 14.4% | 35.4% | -1.6% |
| MOMENTUM | 15 | equal | mixed | 21 | 99 | 17.6% | 37.4% | 0.9% |
| MOMENTUM | 15 | equal | mixed | 22 | 99 | 18.6% | 39.4% | 1.1% |
| MOMENTUM | 15 | equal | mixed | 23 | 99 | 9.7% | 45.5% | -8.6% |
| MOMENTUM | 15 | equal | mixed | 24 | 99 | 22.7% | 48.5% | 3.8% |
| MOMENTUM | 15 | equal | mixed | 25 | 99 | 11.2% | 49.5% | -8.4% |
| MOMENTUM | 15 | equal | mixed | 26 | 99 | 11.8% | 50.5% | -8.6% |
| MOMENTUM | 15 | equal | mixed | 27 | 99 | 15.3% | 50.5% | -6.1% |
| MOMENTUM | 15 | equal | mixed | 28 | 99 | 31.5% | 50.5% | 8.9% |
| MOMENTUM | 15 | equal | mixed | 29 | 99 | 44.3% | 50.5% | 20.6% |
| MOMENTUM | 15 | equal | mixed | 30 | 99 | 32.6% | 49.5% | 7.9% |
| MOMENTUM | 15 | equal | mixed | 31 | 99 | 33.0% | 49.5% | 7.1% |
| MOMENTUM | 15 | equal | mixed | 32 | 99 | 32.6% | 50.5% | 5.7% |
| MOMENTUM | 15 | equal | mixed | 33 | 99 | 34.5% | 51.5% | 6.0% |
| MOMENTUM | 15 | equal | mixed | 34 | 99 | 36.6% | 52.5% | 7.3% |
| MOMENTUM | 15 | equal | mixed | 35 | 99 | 36.7% | 55.6% | 6.8% |
| MOMENTUM | 15 | equal | mixed | 36 | 99 | 37.2% | 56.6% | 6.3% |
| MOMENTUM | 15 | inverse_vol | bond | 1 | 1 | -0.3% | 0.0% | 2.3% |
| MOMENTUM | 15 | inverse_vol | bond | 2 | 1 | 0.9% | 100.0% | -1.6% |
| MOMENTUM | 15 | inverse_vol | bond | 3 | 1 | -0.1% | 0.0% | -4.5% |
| MOMENTUM | 15 | inverse_vol | bond | 4 | 1 | 1.1% | 100.0% | 2.2% |
| MOMENTUM | 15 | inverse_vol | bond | 5 | 1 | 2.2% | 100.0% | 1.1% |
| MOMENTUM | 15 | inverse_vol | bond | 6 | 1 | 2.9% | 100.0% | -4.6% |
| MOMENTUM | 15 | inverse_vol | bond | 7 | 1 | 2.6% | 100.0% | -4.6% |
| MOMENTUM | 15 | inverse_vol | bond | 8 | 1 | 6.4% | 100.0% | 9.2% |
| MOMENTUM | 15 | inverse_vol | bond | 9 | 1 | 6.1% | 100.0% | 12.4% |
| MOMENTUM | 15 | inverse_vol | bond | 10 | 1 | 4.9% | 100.0% | 2.4% |
| MOMENTUM | 15 | inverse_vol | bond | 11 | 1 | 8.4% | 100.0% | 10.3% |
| MOMENTUM | 15 | inverse_vol | bond | 12 | 1 | 6.5% | 100.0% | -1.2% |
| MOMENTUM | 15 | inverse_vol | bond | 13 | 1 | 6.0% | 100.0% | -5.8% |
| MOMENTUM | 15 | inverse_vol | bond | 14 | 1 | 5.2% | 100.0% | -4.1% |
| MOMENTUM | 15 | inverse_vol | bond | 15 | 1 | 4.4% | 100.0% | -13.4% |
| MOMENTUM | 15 | inverse_vol | bond | 16 | 1 | 2.6% | 100.0% | -16.4% |
| MOMENTUM | 15 | inverse_vol | bond | 17 | 1 | 3.3% | 100.0% | -19.5% |
| MOMENTUM | 15 | inverse_vol | bond | 18 | 1 | 2.1% | 100.0% | -19.6% |
| MOMENTUM | 15 | inverse_vol | bond | 19 | 1 | 2.0% | 100.0% | -25.6% |
| MOMENTUM | 15 | inverse_vol | bond | 20 | 1 | 3.7% | 100.0% | -21.4% |
| MOMENTUM | 15 | inverse_vol | bond | 21 | 1 | 3.1% | 100.0% | -19.8% |
| MOMENTUM | 15 | inverse_vol | bond | 22 | 1 | 4.4% | 100.0% | -15.6% |
| MOMENTUM | 15 | inverse_vol | bond | 23 | 1 | 9.2% | 100.0% | -2.0% |
| MOMENTUM | 15 | inverse_vol | bond | 24 | 1 | 9.7% | 100.0% | 10.0% |
| MOMENTUM | 15 | inverse_vol | bond | 25 | 1 | 7.9% | 100.0% | -3.0% |
| MOMENTUM | 15 | inverse_vol | bond | 26 | 1 | 6.4% | 100.0% | -3.2% |
| MOMENTUM | 15 | inverse_vol | bond | 27 | 1 | 10.0% | 100.0% | 1.4% |
| MOMENTUM | 15 | inverse_vol | bond | 28 | 1 | 13.2% | 100.0% | -1.4% |
| MOMENTUM | 15 | inverse_vol | bond | 29 | 1 | 14.0% | 100.0% | -6.2% |
| MOMENTUM | 15 | inverse_vol | bond | 30 | 1 | 14.4% | 100.0% | -7.2% |
| MOMENTUM | 15 | inverse_vol | bond | 31 | 1 | 14.3% | 100.0% | -5.9% |
| MOMENTUM | 15 | inverse_vol | bond | 32 | 1 | 16.1% | 100.0% | 7.0% |
| MOMENTUM | 15 | inverse_vol | bond | 33 | 1 | 14.7% | 100.0% | 0.2% |
| MOMENTUM | 15 | inverse_vol | bond | 34 | 1 | 16.6% | 100.0% | 1.1% |
| MOMENTUM | 15 | inverse_vol | bond | 35 | 1 | 17.6% | 100.0% | -1.2% |
| MOMENTUM | 15 | inverse_vol | bond | 36 | 1 | 18.4% | 100.0% | -3.6% |
| MOMENTUM | 15 | inverse_vol | commodity | 1 | 4 | 4.2% | 75.0% | 1.1% |
| MOMENTUM | 15 | inverse_vol | commodity | 2 | 4 | 10.6% | 100.0% | 2.0% |
| MOMENTUM | 15 | inverse_vol | commodity | 3 | 4 | 12.3% | 100.0% | 2.5% |
| MOMENTUM | 15 | inverse_vol | commodity | 4 | 4 | 14.8% | 100.0% | 2.0% |
| MOMENTUM | 15 | inverse_vol | commodity | 5 | 4 | 11.5% | 100.0% | 1.4% |
| MOMENTUM | 15 | inverse_vol | commodity | 6 | 4 | 14.1% | 100.0% | 3.1% |
| MOMENTUM | 15 | inverse_vol | commodity | 7 | 4 | 13.6% | 75.0% | 1.8% |
| MOMENTUM | 15 | inverse_vol | commodity | 8 | 4 | 15.9% | 100.0% | 2.3% |
| MOMENTUM | 15 | inverse_vol | commodity | 9 | 4 | 17.2% | 100.0% | 3.3% |
| MOMENTUM | 15 | inverse_vol | commodity | 10 | 4 | 15.3% | 100.0% | 3.4% |
| MOMENTUM | 15 | inverse_vol | commodity | 11 | 4 | 10.1% | 75.0% | 1.2% |
| MOMENTUM | 15 | inverse_vol | commodity | 12 | 4 | 11.3% | 100.0% | 0.9% |
| MOMENTUM | 15 | inverse_vol | commodity | 13 | 4 | 5.6% | 100.0% | -3.5% |
| MOMENTUM | 15 | inverse_vol | commodity | 14 | 4 | 7.1% | 100.0% | -5.7% |
| MOMENTUM | 15 | inverse_vol | commodity | 15 | 4 | 9.0% | 100.0% | -5.3% |
| MOMENTUM | 15 | inverse_vol | commodity | 16 | 4 | 6.1% | 75.0% | -10.6% |
| MOMENTUM | 15 | inverse_vol | commodity | 17 | 4 | 3.3% | 50.0% | -16.1% |
| MOMENTUM | 15 | inverse_vol | commodity | 18 | 4 | 2.3% | 50.0% | -17.2% |
| MOMENTUM | 15 | inverse_vol | commodity | 19 | 4 | -1.4% | 25.0% | -19.4% |
| MOMENTUM | 15 | inverse_vol | commodity | 20 | 4 | -0.8% | 25.0% | -20.3% |
| MOMENTUM | 15 | inverse_vol | commodity | 21 | 4 | -0.7% | 50.0% | -18.6% |
| MOMENTUM | 15 | inverse_vol | commodity | 22 | 4 | -2.8% | 50.0% | -25.9% |
| MOMENTUM | 15 | inverse_vol | commodity | 23 | 4 | -2.4% | 50.0% | -28.2% |
| MOMENTUM | 15 | inverse_vol | commodity | 24 | 4 | -3.7% | 25.0% | -31.5% |
| MOMENTUM | 15 | inverse_vol | commodity | 25 | 4 | -1.0% | 50.0% | -29.1% |
| MOMENTUM | 15 | inverse_vol | commodity | 26 | 4 | -2.5% | 25.0% | -31.4% |
| MOMENTUM | 15 | inverse_vol | commodity | 27 | 4 | 35.7% | 50.0% | 3.4% |
| MOMENTUM | 15 | inverse_vol | commodity | 28 | 4 | 32.6% | 50.0% | -1.3% |
| MOMENTUM | 15 | inverse_vol | commodity | 29 | 4 | 34.3% | 50.0% | -2.5% |
| MOMENTUM | 15 | inverse_vol | commodity | 30 | 4 | 29.7% | 50.0% | -9.3% |
| MOMENTUM | 15 | inverse_vol | commodity | 31 | 4 | 30.2% | 50.0% | -9.4% |
| MOMENTUM | 15 | inverse_vol | commodity | 32 | 4 | 22.8% | 50.0% | -17.4% |
| MOMENTUM | 15 | inverse_vol | commodity | 33 | 4 | 21.3% | 50.0% | -19.8% |
| MOMENTUM | 15 | inverse_vol | commodity | 34 | 4 | 16.6% | 25.0% | -22.1% |
| MOMENTUM | 15 | inverse_vol | commodity | 35 | 4 | 16.0% | 25.0% | -26.9% |
| MOMENTUM | 15 | inverse_vol | commodity | 36 | 4 | 13.9% | 50.0% | -29.1% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 1 | 6 | -1.6% | 50.0% | 1.6% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 2 | 6 | -2.8% | 33.3% | -3.3% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 3 | 6 | -1.3% | 50.0% | -2.7% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 4 | 6 | -1.3% | 50.0% | -2.7% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 5 | 6 | 11.1% | 66.7% | 6.2% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 6 | 6 | -1.0% | 50.0% | -7.7% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 7 | 6 | 1.5% | 66.7% | -7.2% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 8 | 6 | 1.7% | 66.7% | -8.3% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 9 | 6 | 0.1% | 50.0% | -9.0% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 10 | 6 | -0.9% | 66.7% | -9.5% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 11 | 6 | -0.6% | 66.7% | -6.5% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 12 | 6 | -0.4% | 66.7% | -10.1% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 13 | 6 | -1.1% | 66.7% | -10.6% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 14 | 6 | -3.9% | 50.0% | -14.7% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 15 | 6 | 8.0% | 66.7% | -4.1% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 16 | 6 | 9.5% | 66.7% | -5.6% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 17 | 6 | 10.3% | 66.7% | -5.2% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 18 | 6 | -2.1% | 66.7% | -15.7% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 19 | 6 | 0.0% | 66.7% | -18.6% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 20 | 6 | -1.5% | 66.7% | -23.0% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 21 | 6 | 0.9% | 66.7% | -18.7% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 22 | 6 | 4.1% | 66.7% | -19.2% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 23 | 6 | 6.1% | 66.7% | -18.4% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 24 | 6 | 7.2% | 66.7% | -18.8% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 25 | 6 | 9.4% | 66.7% | -19.3% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 26 | 6 | 11.6% | 66.7% | -17.3% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 27 | 6 | 14.2% | 66.7% | -16.3% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 28 | 6 | 16.7% | 66.7% | -15.0% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 29 | 6 | 15.9% | 66.7% | -11.1% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 30 | 6 | 20.7% | 66.7% | -9.3% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 31 | 6 | 24.2% | 66.7% | -6.4% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 32 | 6 | 28.3% | 66.7% | -3.7% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 33 | 6 | 26.8% | 66.7% | -4.8% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 34 | 6 | 28.8% | 66.7% | -3.6% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 35 | 6 | 30.3% | 66.7% | -3.3% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 36 | 6 | 32.4% | 66.7% | -1.7% |
| MOMENTUM | 15 | inverse_vol | geographic | 1 | 1 | -0.5% | 0.0% | -3.0% |
| MOMENTUM | 15 | inverse_vol | geographic | 2 | 1 | 1.8% | 100.0% | 2.6% |
| MOMENTUM | 15 | inverse_vol | geographic | 3 | 1 | -4.8% | 0.0% | -5.2% |
| MOMENTUM | 15 | inverse_vol | geographic | 4 | 1 | -1.9% | 0.0% | -3.6% |
| MOMENTUM | 15 | inverse_vol | geographic | 5 | 1 | -7.0% | 0.0% | -6.3% |
| MOMENTUM | 15 | inverse_vol | geographic | 6 | 1 | 0.8% | 100.0% | 2.8% |
| MOMENTUM | 15 | inverse_vol | geographic | 7 | 1 | 11.8% | 100.0% | 8.4% |
| MOMENTUM | 15 | inverse_vol | geographic | 8 | 1 | 16.6% | 100.0% | 14.7% |
| MOMENTUM | 15 | inverse_vol | geographic | 9 | 1 | 15.2% | 100.0% | 10.4% |
| MOMENTUM | 15 | inverse_vol | geographic | 10 | 1 | 18.2% | 100.0% | 13.3% |
| MOMENTUM | 15 | inverse_vol | geographic | 11 | 1 | 12.9% | 100.0% | 10.8% |
| MOMENTUM | 15 | inverse_vol | geographic | 12 | 1 | 17.4% | 100.0% | 14.4% |
| MOMENTUM | 15 | inverse_vol | geographic | 13 | 1 | 6.4% | 100.0% | 10.4% |
| MOMENTUM | 15 | inverse_vol | geographic | 14 | 1 | 1.4% | 100.0% | 8.7% |
| MOMENTUM | 15 | inverse_vol | geographic | 15 | 1 | 10.0% | 100.0% | 10.2% |
| MOMENTUM | 15 | inverse_vol | geographic | 16 | 1 | 13.0% | 100.0% | 13.7% |
| MOMENTUM | 15 | inverse_vol | geographic | 17 | 1 | 5.5% | 100.0% | 8.3% |
| MOMENTUM | 15 | inverse_vol | geographic | 18 | 1 | -11.5% | 0.0% | -3.5% |
| MOMENTUM | 15 | inverse_vol | geographic | 19 | 1 | -16.3% | 0.0% | -7.2% |
| MOMENTUM | 15 | inverse_vol | geographic | 20 | 1 | -13.2% | 0.0% | -10.8% |
| MOMENTUM | 15 | inverse_vol | geographic | 21 | 1 | -10.1% | 0.0% | -9.0% |
| MOMENTUM | 15 | inverse_vol | geographic | 22 | 1 | -11.1% | 0.0% | -10.3% |
| MOMENTUM | 15 | inverse_vol | geographic | 23 | 1 | -21.1% | 0.0% | -20.2% |
| MOMENTUM | 15 | inverse_vol | geographic | 24 | 1 | -16.8% | 0.0% | -19.7% |
| MOMENTUM | 15 | inverse_vol | geographic | 25 | 1 | -15.6% | 0.0% | -18.8% |
| MOMENTUM | 15 | inverse_vol | geographic | 26 | 1 | -18.1% | 0.0% | -22.3% |
| MOMENTUM | 15 | inverse_vol | geographic | 27 | 1 | -14.2% | 0.0% | -16.4% |
| MOMENTUM | 15 | inverse_vol | geographic | 28 | 1 | -15.6% | 0.0% | -18.9% |
| MOMENTUM | 15 | inverse_vol | geographic | 29 | 1 | -4.3% | 0.0% | -9.6% |
| MOMENTUM | 15 | inverse_vol | geographic | 30 | 1 | -6.7% | 0.0% | -15.1% |
| MOMENTUM | 15 | inverse_vol | geographic | 31 | 1 | -4.9% | 0.0% | -16.0% |
| MOMENTUM | 15 | inverse_vol | geographic | 32 | 1 | 3.4% | 100.0% | -9.2% |
| MOMENTUM | 15 | inverse_vol | geographic | 33 | 1 | 4.6% | 100.0% | -9.8% |
| MOMENTUM | 15 | inverse_vol | geographic | 34 | 1 | 6.4% | 100.0% | -10.5% |
| MOMENTUM | 15 | inverse_vol | geographic | 35 | 1 | 4.3% | 100.0% | -13.5% |
| MOMENTUM | 15 | inverse_vol | geographic | 36 | 1 | 8.4% | 100.0% | -12.7% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 1 | 88 | 506.0% | 54.5% | 505.2% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 2 | 87 | 557.4% | 55.2% | 555.5% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 3 | 86 | 918.6% | 53.5% | 915.9% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 4 | 85 | 623.8% | 51.8% | 620.0% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 5 | 85 | 579.1% | 56.5% | 574.9% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 6 | 84 | 368.3% | 53.6% | 362.5% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 7 | 83 | 574.5% | 55.4% | 567.6% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 8 | 82 | 617.8% | 50.0% | 609.8% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 9 | 81 | 674.0% | 46.9% | 665.2% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 10 | 80 | 529.4% | 51.2% | 519.5% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 11 | 79 | 497.5% | 53.2% | 486.4% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 12 | 78 | 220.3% | 52.6% | 208.4% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 13 | 77 | 296.6% | 50.6% | 283.6% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 14 | 76 | 1025.6% | 50.0% | 1011.4% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 15 | 75 | 732.7% | 49.3% | 717.4% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 16 | 74 | 461.5% | 48.6% | 444.6% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 17 | 73 | 524.3% | 50.7% | 505.9% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 18 | 72 | 549.1% | 56.9% | 529.1% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 19 | 71 | 861.4% | 46.5% | 839.8% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 20 | 70 | 1704.7% | 52.9% | 1681.8% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 21 | 69 | 2024.2% | 44.9% | 1999.9% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 22 | 68 | 1960.3% | 51.5% | 1934.7% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 23 | 67 | 1483.4% | 50.7% | 1456.8% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 24 | 66 | 1248.9% | 51.5% | 1221.1% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 25 | 65 | 434.9% | 55.4% | 406.5% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 26 | 64 | 572.0% | 54.7% | 542.2% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 27 | 63 | 1213.1% | 55.6% | 1182.7% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 28 | 62 | 747.6% | 50.0% | 716.8% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 29 | 61 | 233.5% | 45.9% | 201.7% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 30 | 60 | 118.4% | 51.7% | 85.8% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 31 | 59 | 137.3% | 47.5% | 103.8% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 32 | 58 | 199.8% | 50.0% | 166.0% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 33 | 57 | 62.8% | 50.9% | 27.5% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 34 | 56 | 87.6% | 53.6% | 50.8% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 35 | 55 | 141.9% | 52.7% | 104.1% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 36 | 54 | 157.2% | 53.7% | 118.0% |
| MOMENTUM | 15 | inverse_vol | mixed | 1 | 112 | 28.2% | 50.0% | 26.8% |
| MOMENTUM | 15 | inverse_vol | mixed | 2 | 112 | 6.6% | 47.3% | 4.4% |
| MOMENTUM | 15 | inverse_vol | mixed | 3 | 112 | 19.0% | 45.5% | 15.7% |
| MOMENTUM | 15 | inverse_vol | mixed | 4 | 112 | 19.2% | 46.4% | 14.9% |
| MOMENTUM | 15 | inverse_vol | mixed | 5 | 111 | 5.9% | 47.7% | 0.1% |
| MOMENTUM | 15 | inverse_vol | mixed | 6 | 111 | 6.5% | 50.5% | 0.2% |
| MOMENTUM | 15 | inverse_vol | mixed | 7 | 111 | 6.3% | 46.8% | -0.8% |
| MOMENTUM | 15 | inverse_vol | mixed | 8 | 111 | 7.0% | 45.9% | -1.0% |
| MOMENTUM | 15 | inverse_vol | mixed | 9 | 111 | 7.0% | 52.3% | -2.2% |
| MOMENTUM | 15 | inverse_vol | mixed | 10 | 111 | 18.2% | 54.1% | 8.0% |
| MOMENTUM | 15 | inverse_vol | mixed | 11 | 111 | 21.7% | 50.5% | 10.3% |
| MOMENTUM | 15 | inverse_vol | mixed | 12 | 111 | 34.2% | 52.3% | 22.0% |
| MOMENTUM | 15 | inverse_vol | mixed | 13 | 111 | 20.6% | 52.3% | 7.2% |
| MOMENTUM | 15 | inverse_vol | mixed | 14 | 111 | 7.6% | 55.9% | -6.4% |
| MOMENTUM | 15 | inverse_vol | mixed | 15 | 111 | 27.3% | 54.1% | 12.6% |
| MOMENTUM | 15 | inverse_vol | mixed | 16 | 111 | 27.5% | 55.0% | 12.2% |
| MOMENTUM | 15 | inverse_vol | mixed | 17 | 111 | 26.4% | 47.7% | 10.3% |
| MOMENTUM | 15 | inverse_vol | mixed | 18 | 111 | 8.0% | 50.5% | -9.1% |
| MOMENTUM | 15 | inverse_vol | mixed | 19 | 111 | 11.1% | 50.5% | -6.6% |
| MOMENTUM | 15 | inverse_vol | mixed | 20 | 111 | 13.0% | 46.8% | -5.2% |
| MOMENTUM | 15 | inverse_vol | mixed | 21 | 111 | 15.2% | 48.6% | -3.8% |
| MOMENTUM | 15 | inverse_vol | mixed | 22 | 111 | 15.5% | 54.1% | -4.1% |
| MOMENTUM | 15 | inverse_vol | mixed | 23 | 111 | 16.9% | 54.1% | -3.6% |
| MOMENTUM | 15 | inverse_vol | mixed | 24 | 111 | 40.2% | 55.9% | 18.9% |
| MOMENTUM | 15 | inverse_vol | mixed | 25 | 111 | 17.3% | 55.0% | -4.9% |
| MOMENTUM | 15 | inverse_vol | mixed | 26 | 111 | 17.6% | 51.4% | -5.4% |
| MOMENTUM | 15 | inverse_vol | mixed | 27 | 111 | 18.1% | 56.8% | -5.8% |
| MOMENTUM | 15 | inverse_vol | mixed | 28 | 111 | 40.5% | 61.3% | 15.6% |
| MOMENTUM | 15 | inverse_vol | mixed | 29 | 111 | 27.8% | 58.6% | 1.8% |
| MOMENTUM | 15 | inverse_vol | mixed | 30 | 111 | 28.8% | 56.8% | 2.0% |
| MOMENTUM | 15 | inverse_vol | mixed | 31 | 111 | 28.8% | 60.4% | 0.8% |
| MOMENTUM | 15 | inverse_vol | mixed | 32 | 111 | 42.3% | 59.5% | 12.6% |
| MOMENTUM | 15 | inverse_vol | mixed | 33 | 111 | 30.7% | 64.0% | 0.3% |
| MOMENTUM | 15 | inverse_vol | mixed | 34 | 111 | 57.0% | 65.8% | 25.6% |
| MOMENTUM | 15 | inverse_vol | mixed | 35 | 111 | 57.2% | 62.2% | 24.8% |
| MOMENTUM | 15 | inverse_vol | mixed | 36 | 111 | 58.8% | 64.9% | 25.6% |
| MOMENTUM | 15 | inverse_vol | thematic | 1 | 1 | -1.9% | 0.0% | -4.7% |
| MOMENTUM | 15 | inverse_vol | thematic | 2 | 1 | -0.1% | 0.0% | -7.4% |
| MOMENTUM | 15 | inverse_vol | thematic | 3 | 1 | -2.7% | 0.0% | -11.5% |
| MOMENTUM | 15 | inverse_vol | thematic | 4 | 1 | 3.8% | 100.0% | -6.4% |
| MOMENTUM | 15 | inverse_vol | thematic | 5 | 1 | -1.4% | 0.0% | -12.5% |
| MOMENTUM | 15 | inverse_vol | thematic | 6 | 1 | 0.8% | 100.0% | -12.8% |
| MOMENTUM | 15 | inverse_vol | thematic | 7 | 1 | -2.5% | 0.0% | -11.2% |
| MOMENTUM | 15 | inverse_vol | thematic | 8 | 1 | 2.7% | 100.0% | -12.0% |
| MOMENTUM | 15 | inverse_vol | thematic | 9 | 1 | 6.3% | 100.0% | -5.7% |
| MOMENTUM | 15 | inverse_vol | thematic | 10 | 1 | 2.8% | 100.0% | -13.6% |
| MOMENTUM | 15 | inverse_vol | thematic | 11 | 1 | -7.1% | 0.0% | -18.2% |
| MOMENTUM | 15 | inverse_vol | thematic | 12 | 1 | -7.7% | 0.0% | -15.3% |
| MOMENTUM | 15 | inverse_vol | thematic | 13 | 1 | -8.7% | 0.0% | -18.5% |
| MOMENTUM | 15 | inverse_vol | thematic | 14 | 1 | -16.5% | 0.0% | -17.4% |
| MOMENTUM | 15 | inverse_vol | thematic | 15 | 1 | -17.6% | 0.0% | -19.0% |
| MOMENTUM | 15 | inverse_vol | thematic | 16 | 1 | -22.5% | 0.0% | -15.6% |
| MOMENTUM | 15 | inverse_vol | thematic | 17 | 1 | -16.0% | 0.0% | -15.7% |
| MOMENTUM | 15 | inverse_vol | thematic | 18 | 1 | -18.8% | 0.0% | -14.1% |
| MOMENTUM | 15 | inverse_vol | thematic | 19 | 1 | -25.7% | 0.0% | -12.1% |
| MOMENTUM | 15 | inverse_vol | thematic | 20 | 1 | -27.8% | 0.0% | -19.7% |
| MOMENTUM | 15 | inverse_vol | thematic | 21 | 1 | -25.5% | 0.0% | -25.0% |
| MOMENTUM | 15 | inverse_vol | thematic | 22 | 1 | -29.4% | 0.0% | -24.4% |
| MOMENTUM | 15 | inverse_vol | thematic | 23 | 1 | -21.6% | 0.0% | -23.7% |
| MOMENTUM | 15 | inverse_vol | thematic | 24 | 1 | -23.1% | 0.0% | -21.8% |
| MOMENTUM | 15 | inverse_vol | thematic | 25 | 1 | -19.3% | 0.0% | -21.3% |
| MOMENTUM | 15 | inverse_vol | thematic | 26 | 1 | -20.2% | 0.0% | -23.8% |
| MOMENTUM | 15 | inverse_vol | thematic | 27 | 1 | -18.7% | 0.0% | -21.2% |
| MOMENTUM | 15 | inverse_vol | thematic | 28 | 1 | -16.0% | 0.0% | -24.4% |
| MOMENTUM | 15 | inverse_vol | thematic | 29 | 1 | -12.9% | 0.0% | -25.2% |
| MOMENTUM | 15 | inverse_vol | thematic | 30 | 1 | -18.1% | 0.0% | -27.1% |
| MOMENTUM | 15 | inverse_vol | thematic | 31 | 1 | -21.6% | 0.0% | -26.0% |
| MOMENTUM | 15 | inverse_vol | thematic | 32 | 1 | -26.0% | 0.0% | -27.7% |
| MOMENTUM | 15 | inverse_vol | thematic | 33 | 1 | -20.4% | 0.0% | -31.2% |
| MOMENTUM | 15 | inverse_vol | thematic | 34 | 1 | -16.8% | 0.0% | -33.0% |
| MOMENTUM | 15 | inverse_vol | thematic | 35 | 1 | -15.1% | 0.0% | -31.6% |
| MOMENTUM | 15 | inverse_vol | thematic | 36 | 1 | -10.0% | 0.0% | -31.6% |

## Singoli ETF
Dettaglio: decay_asset_events.csv; sintesi per strategia/categoria/stato: decay_asset_summary.csv.
