# DCR — recupero e decadimento assoluto degli ETF

Prezzi fino al 2026-11-30; universo sorgente 2751 strumenti più ACWI.
Prezzi disponibili 2666; simboli in batch falliti/vuoti 0. Copertura per simbolo in coverage.csv.
## Regola primaria: prezzo adjusted, non confronto con ACWI
Il riferimento è il prezzo adjusted all'ingresso (wealth=1). Il recupero parte dal minimo successivo.
La conferma del recupero del 50% della perdita è il livello a metà tra ingresso e minimo: esempio 100 -> 40 -> 70. Il recupero parte da 40, 70 è solo la conferma.
Dopo il minimo si misura il massimo raggiunto. Il decadimento scatta quando restituisce il 50% del guadagno tra minimo e massimo: minimo 40, massimo 120, soglia 80.
Sono misurati separatamente minimo-conferma, minimo-massimo, massimo-decadimento e ingresso-decadimento. Stati senza conferma o senza decadimento sono censurati, non forzati.
La regola è applicata ai singoli ETF selezionati e ai panieri statici delle coorti mensili. ACWI resta confronto secondario.
Prezzi Yahoo auto_adjust=True: il TER non viene sottratto una seconda volta perché è già incorporato nel valore/prezzo dell'ETF. Costo di ingresso panieri 10 bps; dati mensili a fine mese.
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
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 37 | 3.0 | 30.0 | 13.8 | 13.0 | 4.2 |
| CONTRARIAN | 5 | inverse_vol | mixed | 10 | 5.0 | 31.0 | 14.2 | 9.5 | 3.1 |
| CONTRARIAN | 10 | equal | leveraged_short | 49 | 2.0 | 33.0 | 12.7 | 10.0 | 3.0 |
| CONTRARIAN | 10 | equal | mixed | 7 | 12.0 | 23.0 | 17.4 | 18.0 | 2.9 |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 1 | 25.0 | 25.0 | 25.0 | 25.0 | 3.0 |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 33 | 3.0 | 26.0 | 10.4 | 8.0 | 3.2 |
| CONTRARIAN | 10 | inverse_vol | mixed | 16 | 5.0 | 33.0 | 17.0 | 16.0 | 4.8 |
| CONTRARIAN | 15 | equal | leveraged_short | 36 | 2.0 | 34.0 | 12.2 | 11.0 | 3.7 |
| CONTRARIAN | 15 | equal | mixed | 15 | 7.0 | 33.0 | 19.4 | 18.0 | 2.9 |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 21 | 3.0 | 26.0 | 13.1 | 13.0 | 3.2 |
| CONTRARIAN | 15 | inverse_vol | mixed | 25 | 2.0 | 34.0 | 19.8 | 17.0 | 5.2 |
| DYNAMIC | 5 | equal | equity_global_sector | 1 | 10.0 | 10.0 | 10.0 | 10.0 | 3.0 |
| DYNAMIC | 5 | equal | leveraged_short | 40 | 2.0 | 35.0 | 15.2 | 15.0 | 2.5 |
| DYNAMIC | 5 | equal | mixed | 5 | 6.0 | 16.0 | 10.6 | 10.0 | 1.6 |
| DYNAMIC | 5 | equal | thematic | 1 | 9.0 | 9.0 | 9.0 | 9.0 | 2.0 |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 1 | 14.0 | 14.0 | 14.0 | 14.0 | 6.0 |
| DYNAMIC | 5 | inverse_vol | geographic | 3 | 6.0 | 19.0 | 11.0 | 8.0 | 1.7 |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 30 | 3.0 | 33.0 | 15.3 | 15.5 | 3.3 |
| DYNAMIC | 5 | inverse_vol | mixed | 8 | 8.0 | 29.0 | 14.2 | 12.5 | 4.2 |
| DYNAMIC | 10 | equal | leveraged_short | 35 | 3.0 | 33.0 | 16.0 | 15.0 | 2.9 |
| DYNAMIC | 10 | equal | mixed | 18 | 2.0 | 26.0 | 14.2 | 14.0 | 4.2 |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 1 | 9.0 | 9.0 | 9.0 | 9.0 | 1.0 |
| DYNAMIC | 10 | inverse_vol | geographic | 2 | 21.0 | 27.0 | 24.0 | 24.0 | 2.5 |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 28 | 3.0 | 30.0 | 13.9 | 15.0 | 2.5 |
| DYNAMIC | 10 | inverse_vol | mixed | 13 | 8.0 | 33.0 | 19.8 | 16.0 | 5.5 |
| DYNAMIC | 15 | equal | leveraged_short | 35 | 3.0 | 30.0 | 12.6 | 12.0 | 2.5 |
| DYNAMIC | 15 | equal | mixed | 25 | 2.0 | 33.0 | 15.7 | 16.0 | 3.1 |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 1 | 14.0 | 14.0 | 14.0 | 14.0 | 1.0 |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 22 | 3.0 | 31.0 | 16.0 | 15.0 | 2.7 |
| DYNAMIC | 15 | inverse_vol | mixed | 26 | 3.0 | 34.0 | 19.2 | 17.5 | 5.3 |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 1 | 14.0 | 14.0 | 14.0 | 14.0 | 6.0 |
| DYNAMIC PLUS | 5 | equal | geographic | 3 | 6.0 | 19.0 | 11.0 | 8.0 | 1.7 |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 30 | 3.0 | 33.0 | 15.3 | 15.5 | 3.3 |
| DYNAMIC PLUS | 5 | equal | mixed | 8 | 8.0 | 29.0 | 14.2 | 12.5 | 4.2 |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 1 | 14.0 | 14.0 | 14.0 | 14.0 | 6.0 |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 3 | 6.0 | 19.0 | 11.0 | 8.0 | 1.7 |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 30 | 3.0 | 33.0 | 15.3 | 15.5 | 3.3 |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 8 | 8.0 | 29.0 | 14.2 | 12.5 | 4.2 |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 1 | 9.0 | 9.0 | 9.0 | 9.0 | 1.0 |
| DYNAMIC PLUS | 10 | equal | geographic | 2 | 21.0 | 27.0 | 24.0 | 24.0 | 2.5 |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 28 | 3.0 | 30.0 | 13.9 | 15.0 | 2.5 |
| DYNAMIC PLUS | 10 | equal | mixed | 13 | 8.0 | 33.0 | 19.8 | 16.0 | 5.5 |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 1 | 9.0 | 9.0 | 9.0 | 9.0 | 1.0 |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 2 | 21.0 | 27.0 | 24.0 | 24.0 | 2.5 |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 28 | 3.0 | 30.0 | 13.9 | 15.0 | 2.5 |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 13 | 8.0 | 33.0 | 19.8 | 16.0 | 5.5 |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 1 | 14.0 | 14.0 | 14.0 | 14.0 | 1.0 |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 22 | 3.0 | 31.0 | 16.0 | 15.0 | 2.7 |
| DYNAMIC PLUS | 15 | equal | mixed | 26 | 3.0 | 34.0 | 19.2 | 17.5 | 5.3 |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 1 | 14.0 | 14.0 | 14.0 | 14.0 | 1.0 |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 22 | 3.0 | 31.0 | 16.0 | 15.0 | 2.7 |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 26 | 3.0 | 34.0 | 19.2 | 17.5 | 5.3 |
| MOMENTUM | 5 | equal | equity_global_sector | 1 | 10.0 | 10.0 | 10.0 | 10.0 | 3.0 |
| MOMENTUM | 5 | equal | leveraged_short | 31 | 2.0 | 35.0 | 13.6 | 10.0 | 2.3 |
| MOMENTUM | 5 | equal | mixed | 5 | 6.0 | 16.0 | 10.6 | 10.0 | 1.6 |
| MOMENTUM | 5 | equal | thematic | 1 | 9.0 | 9.0 | 9.0 | 9.0 | 2.0 |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 1 | 14.0 | 14.0 | 14.0 | 14.0 | 6.0 |
| MOMENTUM | 5 | inverse_vol | geographic | 3 | 6.0 | 19.0 | 11.0 | 8.0 | 1.7 |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 21 | 3.0 | 33.0 | 14.5 | 15.0 | 2.6 |
| MOMENTUM | 5 | inverse_vol | mixed | 8 | 7.0 | 18.0 | 11.4 | 10.5 | 3.2 |
| MOMENTUM | 10 | equal | leveraged_short | 31 | 3.0 | 33.0 | 15.4 | 15.0 | 3.1 |
| MOMENTUM | 10 | equal | mixed | 17 | 2.0 | 26.0 | 13.6 | 14.0 | 3.9 |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 1 | 9.0 | 9.0 | 9.0 | 9.0 | 1.0 |
| MOMENTUM | 10 | inverse_vol | geographic | 2 | 21.0 | 27.0 | 24.0 | 24.0 | 2.5 |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 26 | 3.0 | 30.0 | 13.1 | 12.0 | 2.3 |
| MOMENTUM | 10 | inverse_vol | mixed | 10 | 8.0 | 33.0 | 18.6 | 17.0 | 4.4 |
| MOMENTUM | 15 | equal | leveraged_short | 33 | 3.0 | 30.0 | 13.2 | 12.0 | 2.6 |
| MOMENTUM | 15 | equal | mixed | 25 | 2.0 | 27.0 | 14.6 | 15.0 | 3.0 |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 1 | 14.0 | 14.0 | 14.0 | 14.0 | 1.0 |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 20 | 3.0 | 31.0 | 16.4 | 15.0 | 2.7 |
| MOMENTUM | 15 | inverse_vol | mixed | 22 | 3.0 | 32.0 | 18.0 | 17.0 | 4.8 |

## Stato panieri

| Strategia | Top N | Peso | Famiglia | Stato | Coorti |
|---|---:|---|---|---|---:|
| CONTRARIAN | 5 | equal | commodity | decayed_50pct | 1 |
| CONTRARIAN | 5 | equal | commodity | not_recovered_50pct_36m | 1 |
| CONTRARIAN | 5 | equal | commodity | recovery_not_decayed_36m | 1 |
| CONTRARIAN | 5 | equal | geographic | decayed_50pct | 1 |
| CONTRARIAN | 5 | equal | geographic | recovery_not_decayed_36m | 8 |
| CONTRARIAN | 5 | equal | leveraged_short | decayed_50pct | 49 |
| CONTRARIAN | 5 | equal | leveraged_short | no_drawdown | 15 |
| CONTRARIAN | 5 | equal | leveraged_short | not_recovered_50pct_36m | 65 |
| CONTRARIAN | 5 | equal | leveraged_short | not_recovered_50pct_censored | 7 |
| CONTRARIAN | 5 | equal | leveraged_short | recovery_not_decayed_36m | 49 |
| CONTRARIAN | 5 | equal | leveraged_short | recovery_not_decayed_censored | 8 |
| CONTRARIAN | 5 | equal | mixed | decayed_50pct | 4 |
| CONTRARIAN | 5 | equal | mixed | no_drawdown | 2 |
| CONTRARIAN | 5 | equal | mixed | recovery_not_decayed_36m | 2 |
| CONTRARIAN | 5 | inverse_vol | commodity | decayed_50pct | 1 |
| CONTRARIAN | 5 | inverse_vol | commodity | recovery_not_decayed_36m | 1 |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | no_drawdown | 1 |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | not_recovered_50pct_36m | 1 |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | recovery_not_decayed_36m | 2 |
| CONTRARIAN | 5 | inverse_vol | geographic | decayed_50pct | 3 |
| CONTRARIAN | 5 | inverse_vol | geographic | no_drawdown | 1 |
| CONTRARIAN | 5 | inverse_vol | geographic | not_recovered_50pct_36m | 1 |
| CONTRARIAN | 5 | inverse_vol | geographic | recovery_not_decayed_36m | 15 |
| CONTRARIAN | 5 | inverse_vol | leveraged_long | not_recovered_50pct_censored | 1 |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | decayed_50pct | 37 |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | no_drawdown | 17 |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | not_recovered_50pct_36m | 47 |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | not_recovered_50pct_censored | 7 |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | recovery_not_decayed_36m | 36 |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | recovery_not_decayed_censored | 8 |
| CONTRARIAN | 5 | inverse_vol | mixed | decayed_50pct | 10 |
| CONTRARIAN | 5 | inverse_vol | mixed | no_drawdown | 4 |
| CONTRARIAN | 5 | inverse_vol | mixed | not_recovered_50pct_36m | 7 |
| CONTRARIAN | 5 | inverse_vol | mixed | recovery_not_decayed_36m | 13 |
| CONTRARIAN | 10 | equal | commodity | recovery_not_decayed_36m | 1 |
| CONTRARIAN | 10 | equal | geographic | recovery_not_decayed_36m | 3 |
| CONTRARIAN | 10 | equal | leveraged_short | decayed_50pct | 49 |
| CONTRARIAN | 10 | equal | leveraged_short | no_drawdown | 20 |
| CONTRARIAN | 10 | equal | leveraged_short | not_recovered_50pct_36m | 46 |
| CONTRARIAN | 10 | equal | leveraged_short | not_recovered_50pct_censored | 5 |
| CONTRARIAN | 10 | equal | leveraged_short | recovery_not_decayed_36m | 48 |
| CONTRARIAN | 10 | equal | leveraged_short | recovery_not_decayed_censored | 6 |
| CONTRARIAN | 10 | equal | mixed | decayed_50pct | 7 |
| CONTRARIAN | 10 | equal | mixed | no_drawdown | 5 |
| CONTRARIAN | 10 | equal | mixed | not_recovered_50pct_36m | 8 |
| CONTRARIAN | 10 | equal | mixed | recovery_not_decayed_36m | 15 |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | decayed_50pct | 1 |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | not_recovered_50pct_36m | 1 |
| CONTRARIAN | 10 | inverse_vol | geographic | recovery_not_decayed_36m | 10 |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | decayed_50pct | 33 |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | no_drawdown | 18 |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | not_recovered_50pct_36m | 36 |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | not_recovered_50pct_censored | 7 |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | recovery_not_decayed_36m | 33 |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | recovery_not_decayed_censored | 6 |
| CONTRARIAN | 10 | inverse_vol | mixed | decayed_50pct | 16 |
| CONTRARIAN | 10 | inverse_vol | mixed | no_drawdown | 8 |
| CONTRARIAN | 10 | inverse_vol | mixed | not_recovered_50pct_36m | 14 |
| CONTRARIAN | 10 | inverse_vol | mixed | recovery_not_decayed_36m | 30 |
| CONTRARIAN | 15 | equal | commodity | recovery_not_decayed_36m | 1 |
| CONTRARIAN | 15 | equal | geographic | recovery_not_decayed_36m | 2 |
| CONTRARIAN | 15 | equal | leveraged_short | decayed_50pct | 36 |
| CONTRARIAN | 15 | equal | leveraged_short | no_drawdown | 15 |
| CONTRARIAN | 15 | equal | leveraged_short | not_recovered_50pct_36m | 44 |
| CONTRARIAN | 15 | equal | leveraged_short | not_recovered_50pct_censored | 3 |
| CONTRARIAN | 15 | equal | leveraged_short | recovery_not_decayed_36m | 39 |
| CONTRARIAN | 15 | equal | leveraged_short | recovery_not_decayed_censored | 13 |
| CONTRARIAN | 15 | equal | mixed | decayed_50pct | 15 |
| CONTRARIAN | 15 | equal | mixed | no_drawdown | 9 |
| CONTRARIAN | 15 | equal | mixed | not_recovered_50pct_36m | 11 |
| CONTRARIAN | 15 | equal | mixed | recovery_not_decayed_36m | 25 |
| CONTRARIAN | 15 | inverse_vol | bond | recovery_not_decayed_36m | 1 |
| CONTRARIAN | 15 | inverse_vol | commodity | recovery_not_decayed_36m | 1 |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | not_recovered_50pct_36m | 1 |
| CONTRARIAN | 15 | inverse_vol | geographic | recovery_not_decayed_36m | 7 |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | decayed_50pct | 21 |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | no_drawdown | 14 |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | not_recovered_50pct_36m | 30 |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | not_recovered_50pct_censored | 5 |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | recovery_not_decayed_36m | 28 |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | recovery_not_decayed_censored | 14 |
| CONTRARIAN | 15 | inverse_vol | mixed | decayed_50pct | 25 |
| CONTRARIAN | 15 | inverse_vol | mixed | no_drawdown | 14 |
| CONTRARIAN | 15 | inverse_vol | mixed | not_recovered_50pct_36m | 14 |
| CONTRARIAN | 15 | inverse_vol | mixed | recovery_not_decayed_36m | 38 |
| DYNAMIC | 5 | equal | commodity | not_recovered_50pct_36m | 13 |
| DYNAMIC | 5 | equal | equity_global_sector | decayed_50pct | 1 |
| DYNAMIC | 5 | equal | geographic | recovery_not_decayed_36m | 2 |
| DYNAMIC | 5 | equal | leveraged_short | decayed_50pct | 40 |
| DYNAMIC | 5 | equal | leveraged_short | no_drawdown | 17 |
| DYNAMIC | 5 | equal | leveraged_short | not_recovered_50pct_36m | 43 |
| DYNAMIC | 5 | equal | leveraged_short | not_recovered_50pct_censored | 16 |
| DYNAMIC | 5 | equal | leveraged_short | recovery_not_decayed_36m | 52 |
| DYNAMIC | 5 | equal | leveraged_short | recovery_not_decayed_censored | 6 |
| DYNAMIC | 5 | equal | mixed | decayed_50pct | 5 |
| DYNAMIC | 5 | equal | mixed | no_drawdown | 3 |
| DYNAMIC | 5 | equal | mixed | not_recovered_50pct_36m | 7 |
| DYNAMIC | 5 | equal | mixed | recovery_not_decayed_36m | 5 |
| DYNAMIC | 5 | equal | thematic | decayed_50pct | 1 |
| DYNAMIC | 5 | equal | thematic | recovery_not_decayed_36m | 2 |
| DYNAMIC | 5 | inverse_vol | commodity | not_recovered_50pct_36m | 11 |
| DYNAMIC | 5 | inverse_vol | commodity | recovery_not_decayed_36m | 3 |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | decayed_50pct | 1 |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | not_recovered_50pct_36m | 2 |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | recovery_not_decayed_36m | 1 |
| DYNAMIC | 5 | inverse_vol | geographic | decayed_50pct | 3 |
| DYNAMIC | 5 | inverse_vol | geographic | no_drawdown | 1 |
| DYNAMIC | 5 | inverse_vol | geographic | recovery_not_decayed_36m | 6 |
| DYNAMIC | 5 | inverse_vol | leveraged_short | decayed_50pct | 30 |
| DYNAMIC | 5 | inverse_vol | leveraged_short | no_drawdown | 17 |
| DYNAMIC | 5 | inverse_vol | leveraged_short | not_recovered_50pct_36m | 29 |
| DYNAMIC | 5 | inverse_vol | leveraged_short | not_recovered_50pct_censored | 16 |
| DYNAMIC | 5 | inverse_vol | leveraged_short | recovery_not_decayed_36m | 41 |
| DYNAMIC | 5 | inverse_vol | leveraged_short | recovery_not_decayed_censored | 7 |
| DYNAMIC | 5 | inverse_vol | mixed | decayed_50pct | 8 |
| DYNAMIC | 5 | inverse_vol | mixed | no_drawdown | 5 |
| DYNAMIC | 5 | inverse_vol | mixed | not_recovered_50pct_36m | 11 |
| DYNAMIC | 5 | inverse_vol | mixed | recovery_not_decayed_36m | 18 |
| DYNAMIC | 5 | inverse_vol | thematic | not_recovered_50pct_36m | 3 |
| DYNAMIC | 10 | equal | geographic | recovery_not_decayed_36m | 1 |
| DYNAMIC | 10 | equal | leveraged_short | decayed_50pct | 35 |
| DYNAMIC | 10 | equal | leveraged_short | no_drawdown | 16 |
| DYNAMIC | 10 | equal | leveraged_short | not_recovered_50pct_36m | 22 |
| DYNAMIC | 10 | equal | leveraged_short | not_recovered_50pct_censored | 7 |
| DYNAMIC | 10 | equal | leveraged_short | recovery_not_decayed_36m | 49 |
| DYNAMIC | 10 | equal | leveraged_short | recovery_not_decayed_censored | 8 |
| DYNAMIC | 10 | equal | mixed | decayed_50pct | 18 |
| DYNAMIC | 10 | equal | mixed | no_drawdown | 7 |
| DYNAMIC | 10 | equal | mixed | not_recovered_50pct_36m | 23 |
| DYNAMIC | 10 | equal | mixed | recovery_not_decayed_36m | 26 |
| DYNAMIC | 10 | equal | thematic | recovery_not_decayed_36m | 1 |
| DYNAMIC | 10 | inverse_vol | bond | recovery_not_decayed_36m | 1 |
| DYNAMIC | 10 | inverse_vol | commodity | not_recovered_50pct_36m | 2 |
| DYNAMIC | 10 | inverse_vol | commodity | recovery_not_decayed_36m | 3 |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | decayed_50pct | 1 |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | not_recovered_50pct_36m | 1 |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | recovery_not_decayed_36m | 2 |
| DYNAMIC | 10 | inverse_vol | geographic | decayed_50pct | 2 |
| DYNAMIC | 10 | inverse_vol | geographic | not_recovered_50pct_36m | 1 |
| DYNAMIC | 10 | inverse_vol | geographic | recovery_not_decayed_36m | 5 |
| DYNAMIC | 10 | inverse_vol | leveraged_short | decayed_50pct | 28 |
| DYNAMIC | 10 | inverse_vol | leveraged_short | no_drawdown | 11 |
| DYNAMIC | 10 | inverse_vol | leveraged_short | not_recovered_50pct_36m | 16 |
| DYNAMIC | 10 | inverse_vol | leveraged_short | not_recovered_50pct_censored | 8 |
| DYNAMIC | 10 | inverse_vol | leveraged_short | recovery_not_decayed_36m | 33 |
| DYNAMIC | 10 | inverse_vol | leveraged_short | recovery_not_decayed_censored | 13 |
| DYNAMIC | 10 | inverse_vol | mixed | decayed_50pct | 13 |
| DYNAMIC | 10 | inverse_vol | mixed | no_drawdown | 15 |
| DYNAMIC | 10 | inverse_vol | mixed | not_recovered_50pct_36m | 16 |
| DYNAMIC | 10 | inverse_vol | mixed | recovery_not_decayed_36m | 40 |
| DYNAMIC | 10 | inverse_vol | thematic | recovery_not_decayed_36m | 2 |
| DYNAMIC | 15 | equal | commodity | recovery_not_decayed_36m | 1 |
| DYNAMIC | 15 | equal | equity_global_sector | recovery_not_decayed_36m | 1 |
| DYNAMIC | 15 | equal | geographic | recovery_not_decayed_36m | 1 |
| DYNAMIC | 15 | equal | leveraged_short | decayed_50pct | 35 |
| DYNAMIC | 15 | equal | leveraged_short | no_drawdown | 13 |
| DYNAMIC | 15 | equal | leveraged_short | not_recovered_50pct_36m | 12 |
| DYNAMIC | 15 | equal | leveraged_short | not_recovered_50pct_censored | 6 |
| DYNAMIC | 15 | equal | leveraged_short | recovery_not_decayed_36m | 35 |
| DYNAMIC | 15 | equal | leveraged_short | recovery_not_decayed_censored | 10 |
| DYNAMIC | 15 | equal | mixed | decayed_50pct | 25 |
| DYNAMIC | 15 | equal | mixed | no_drawdown | 11 |
| DYNAMIC | 15 | equal | mixed | not_recovered_50pct_36m | 9 |
| DYNAMIC | 15 | equal | mixed | recovery_not_decayed_36m | 54 |
| DYNAMIC | 15 | inverse_vol | bond | recovery_not_decayed_36m | 1 |
| DYNAMIC | 15 | inverse_vol | commodity | recovery_not_decayed_36m | 2 |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | decayed_50pct | 1 |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | not_recovered_50pct_36m | 1 |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | recovery_not_decayed_36m | 4 |
| DYNAMIC | 15 | inverse_vol | geographic | recovery_not_decayed_36m | 3 |
| DYNAMIC | 15 | inverse_vol | leveraged_short | decayed_50pct | 22 |
| DYNAMIC | 15 | inverse_vol | leveraged_short | no_drawdown | 5 |
| DYNAMIC | 15 | inverse_vol | leveraged_short | not_recovered_50pct_36m | 8 |
| DYNAMIC | 15 | inverse_vol | leveraged_short | not_recovered_50pct_censored | 10 |
| DYNAMIC | 15 | inverse_vol | leveraged_short | recovery_not_decayed_36m | 25 |
| DYNAMIC | 15 | inverse_vol | leveraged_short | recovery_not_decayed_censored | 14 |
| DYNAMIC | 15 | inverse_vol | mixed | decayed_50pct | 26 |
| DYNAMIC | 15 | inverse_vol | mixed | no_drawdown | 16 |
| DYNAMIC | 15 | inverse_vol | mixed | not_recovered_50pct_36m | 12 |
| DYNAMIC | 15 | inverse_vol | mixed | not_recovered_50pct_censored | 1 |
| DYNAMIC | 15 | inverse_vol | mixed | recovery_not_decayed_36m | 61 |
| DYNAMIC | 15 | inverse_vol | thematic | recovery_not_decayed_36m | 1 |
| DYNAMIC PLUS | 5 | equal | commodity | not_recovered_50pct_36m | 11 |
| DYNAMIC PLUS | 5 | equal | commodity | recovery_not_decayed_36m | 3 |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | decayed_50pct | 1 |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | not_recovered_50pct_36m | 2 |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | recovery_not_decayed_36m | 1 |
| DYNAMIC PLUS | 5 | equal | geographic | decayed_50pct | 3 |
| DYNAMIC PLUS | 5 | equal | geographic | no_drawdown | 1 |
| DYNAMIC PLUS | 5 | equal | geographic | recovery_not_decayed_36m | 6 |
| DYNAMIC PLUS | 5 | equal | leveraged_short | decayed_50pct | 30 |
| DYNAMIC PLUS | 5 | equal | leveraged_short | no_drawdown | 17 |
| DYNAMIC PLUS | 5 | equal | leveraged_short | not_recovered_50pct_36m | 29 |
| DYNAMIC PLUS | 5 | equal | leveraged_short | not_recovered_50pct_censored | 16 |
| DYNAMIC PLUS | 5 | equal | leveraged_short | recovery_not_decayed_36m | 41 |
| DYNAMIC PLUS | 5 | equal | leveraged_short | recovery_not_decayed_censored | 7 |
| DYNAMIC PLUS | 5 | equal | mixed | decayed_50pct | 8 |
| DYNAMIC PLUS | 5 | equal | mixed | no_drawdown | 5 |
| DYNAMIC PLUS | 5 | equal | mixed | not_recovered_50pct_36m | 11 |
| DYNAMIC PLUS | 5 | equal | mixed | recovery_not_decayed_36m | 18 |
| DYNAMIC PLUS | 5 | equal | thematic | not_recovered_50pct_36m | 3 |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | not_recovered_50pct_36m | 11 |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | recovery_not_decayed_36m | 3 |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | decayed_50pct | 1 |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | not_recovered_50pct_36m | 2 |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | recovery_not_decayed_36m | 1 |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | decayed_50pct | 3 |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | no_drawdown | 1 |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | recovery_not_decayed_36m | 6 |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | decayed_50pct | 30 |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | no_drawdown | 17 |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | not_recovered_50pct_36m | 29 |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | not_recovered_50pct_censored | 16 |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | recovery_not_decayed_36m | 41 |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | recovery_not_decayed_censored | 7 |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | decayed_50pct | 8 |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | no_drawdown | 5 |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | not_recovered_50pct_36m | 11 |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | recovery_not_decayed_36m | 18 |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | not_recovered_50pct_36m | 3 |
| DYNAMIC PLUS | 10 | equal | bond | recovery_not_decayed_36m | 1 |
| DYNAMIC PLUS | 10 | equal | commodity | not_recovered_50pct_36m | 2 |
| DYNAMIC PLUS | 10 | equal | commodity | recovery_not_decayed_36m | 3 |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | decayed_50pct | 1 |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | not_recovered_50pct_36m | 1 |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | recovery_not_decayed_36m | 2 |
| DYNAMIC PLUS | 10 | equal | geographic | decayed_50pct | 2 |
| DYNAMIC PLUS | 10 | equal | geographic | not_recovered_50pct_36m | 1 |
| DYNAMIC PLUS | 10 | equal | geographic | recovery_not_decayed_36m | 5 |
| DYNAMIC PLUS | 10 | equal | leveraged_short | decayed_50pct | 28 |
| DYNAMIC PLUS | 10 | equal | leveraged_short | no_drawdown | 11 |
| DYNAMIC PLUS | 10 | equal | leveraged_short | not_recovered_50pct_36m | 16 |
| DYNAMIC PLUS | 10 | equal | leveraged_short | not_recovered_50pct_censored | 8 |
| DYNAMIC PLUS | 10 | equal | leveraged_short | recovery_not_decayed_36m | 33 |
| DYNAMIC PLUS | 10 | equal | leveraged_short | recovery_not_decayed_censored | 13 |
| DYNAMIC PLUS | 10 | equal | mixed | decayed_50pct | 13 |
| DYNAMIC PLUS | 10 | equal | mixed | no_drawdown | 15 |
| DYNAMIC PLUS | 10 | equal | mixed | not_recovered_50pct_36m | 16 |
| DYNAMIC PLUS | 10 | equal | mixed | recovery_not_decayed_36m | 40 |
| DYNAMIC PLUS | 10 | equal | thematic | recovery_not_decayed_36m | 2 |
| DYNAMIC PLUS | 10 | inverse_vol | bond | recovery_not_decayed_36m | 1 |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | not_recovered_50pct_36m | 2 |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | recovery_not_decayed_36m | 3 |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | decayed_50pct | 1 |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | not_recovered_50pct_36m | 1 |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | recovery_not_decayed_36m | 2 |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | decayed_50pct | 2 |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | not_recovered_50pct_36m | 1 |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | recovery_not_decayed_36m | 5 |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | decayed_50pct | 28 |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | no_drawdown | 11 |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | not_recovered_50pct_36m | 16 |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | not_recovered_50pct_censored | 8 |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | recovery_not_decayed_36m | 33 |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | recovery_not_decayed_censored | 13 |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | decayed_50pct | 13 |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | no_drawdown | 15 |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | not_recovered_50pct_36m | 16 |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | recovery_not_decayed_36m | 40 |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | recovery_not_decayed_36m | 2 |
| DYNAMIC PLUS | 15 | equal | bond | recovery_not_decayed_36m | 1 |
| DYNAMIC PLUS | 15 | equal | commodity | recovery_not_decayed_36m | 2 |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | decayed_50pct | 1 |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | not_recovered_50pct_36m | 1 |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | recovery_not_decayed_36m | 4 |
| DYNAMIC PLUS | 15 | equal | geographic | recovery_not_decayed_36m | 3 |
| DYNAMIC PLUS | 15 | equal | leveraged_short | decayed_50pct | 22 |
| DYNAMIC PLUS | 15 | equal | leveraged_short | no_drawdown | 5 |
| DYNAMIC PLUS | 15 | equal | leveraged_short | not_recovered_50pct_36m | 8 |
| DYNAMIC PLUS | 15 | equal | leveraged_short | not_recovered_50pct_censored | 10 |
| DYNAMIC PLUS | 15 | equal | leveraged_short | recovery_not_decayed_36m | 25 |
| DYNAMIC PLUS | 15 | equal | leveraged_short | recovery_not_decayed_censored | 14 |
| DYNAMIC PLUS | 15 | equal | mixed | decayed_50pct | 26 |
| DYNAMIC PLUS | 15 | equal | mixed | no_drawdown | 16 |
| DYNAMIC PLUS | 15 | equal | mixed | not_recovered_50pct_36m | 12 |
| DYNAMIC PLUS | 15 | equal | mixed | not_recovered_50pct_censored | 1 |
| DYNAMIC PLUS | 15 | equal | mixed | recovery_not_decayed_36m | 61 |
| DYNAMIC PLUS | 15 | equal | thematic | recovery_not_decayed_36m | 1 |
| DYNAMIC PLUS | 15 | inverse_vol | bond | recovery_not_decayed_36m | 1 |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | recovery_not_decayed_36m | 2 |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | decayed_50pct | 1 |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | not_recovered_50pct_36m | 1 |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | recovery_not_decayed_36m | 4 |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | recovery_not_decayed_36m | 3 |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | decayed_50pct | 22 |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | no_drawdown | 5 |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | not_recovered_50pct_36m | 8 |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | not_recovered_50pct_censored | 10 |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | recovery_not_decayed_36m | 25 |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | recovery_not_decayed_censored | 14 |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | decayed_50pct | 26 |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | no_drawdown | 16 |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | not_recovered_50pct_36m | 12 |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | not_recovered_50pct_censored | 1 |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | recovery_not_decayed_36m | 61 |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | recovery_not_decayed_36m | 1 |
| MOMENTUM | 5 | equal | bond | recovery_not_decayed_36m | 1 |
| MOMENTUM | 5 | equal | commodity | not_recovered_50pct_36m | 13 |
| MOMENTUM | 5 | equal | equity_global_sector | decayed_50pct | 1 |
| MOMENTUM | 5 | equal | leveraged_short | decayed_50pct | 31 |
| MOMENTUM | 5 | equal | leveraged_short | no_drawdown | 13 |
| MOMENTUM | 5 | equal | leveraged_short | not_recovered_50pct_36m | 58 |
| MOMENTUM | 5 | equal | leveraged_short | not_recovered_50pct_censored | 17 |
| MOMENTUM | 5 | equal | leveraged_short | recovery_not_decayed_36m | 49 |
| MOMENTUM | 5 | equal | leveraged_short | recovery_not_decayed_censored | 6 |
| MOMENTUM | 5 | equal | mixed | decayed_50pct | 5 |
| MOMENTUM | 5 | equal | mixed | no_drawdown | 1 |
| MOMENTUM | 5 | equal | mixed | not_recovered_50pct_36m | 8 |
| MOMENTUM | 5 | equal | mixed | recovery_not_decayed_36m | 7 |
| MOMENTUM | 5 | equal | thematic | decayed_50pct | 1 |
| MOMENTUM | 5 | equal | thematic | recovery_not_decayed_36m | 2 |
| MOMENTUM | 5 | inverse_vol | commodity | not_recovered_50pct_36m | 11 |
| MOMENTUM | 5 | inverse_vol | commodity | recovery_not_decayed_36m | 3 |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | decayed_50pct | 1 |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | not_recovered_50pct_36m | 3 |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | recovery_not_decayed_36m | 2 |
| MOMENTUM | 5 | inverse_vol | geographic | decayed_50pct | 3 |
| MOMENTUM | 5 | inverse_vol | geographic | recovery_not_decayed_36m | 2 |
| MOMENTUM | 5 | inverse_vol | leveraged_short | decayed_50pct | 21 |
| MOMENTUM | 5 | inverse_vol | leveraged_short | no_drawdown | 14 |
| MOMENTUM | 5 | inverse_vol | leveraged_short | not_recovered_50pct_36m | 42 |
| MOMENTUM | 5 | inverse_vol | leveraged_short | not_recovered_50pct_censored | 17 |
| MOMENTUM | 5 | inverse_vol | leveraged_short | recovery_not_decayed_36m | 42 |
| MOMENTUM | 5 | inverse_vol | leveraged_short | recovery_not_decayed_censored | 6 |
| MOMENTUM | 5 | inverse_vol | mixed | decayed_50pct | 8 |
| MOMENTUM | 5 | inverse_vol | mixed | no_drawdown | 3 |
| MOMENTUM | 5 | inverse_vol | mixed | not_recovered_50pct_36m | 13 |
| MOMENTUM | 5 | inverse_vol | mixed | recovery_not_decayed_36m | 19 |
| MOMENTUM | 5 | inverse_vol | thematic | not_recovered_50pct_36m | 3 |
| MOMENTUM | 10 | equal | bond | recovery_not_decayed_36m | 1 |
| MOMENTUM | 10 | equal | commodity | not_recovered_50pct_36m | 1 |
| MOMENTUM | 10 | equal | leveraged_short | decayed_50pct | 31 |
| MOMENTUM | 10 | equal | leveraged_short | no_drawdown | 14 |
| MOMENTUM | 10 | equal | leveraged_short | not_recovered_50pct_36m | 35 |
| MOMENTUM | 10 | equal | leveraged_short | not_recovered_50pct_censored | 8 |
| MOMENTUM | 10 | equal | leveraged_short | recovery_not_decayed_36m | 39 |
| MOMENTUM | 10 | equal | leveraged_short | recovery_not_decayed_censored | 7 |
| MOMENTUM | 10 | equal | mixed | decayed_50pct | 17 |
| MOMENTUM | 10 | equal | mixed | no_drawdown | 4 |
| MOMENTUM | 10 | equal | mixed | not_recovered_50pct_36m | 26 |
| MOMENTUM | 10 | equal | mixed | recovery_not_decayed_36m | 29 |
| MOMENTUM | 10 | equal | thematic | recovery_not_decayed_36m | 1 |
| MOMENTUM | 10 | inverse_vol | bond | recovery_not_decayed_36m | 2 |
| MOMENTUM | 10 | inverse_vol | commodity | not_recovered_50pct_36m | 3 |
| MOMENTUM | 10 | inverse_vol | commodity | recovery_not_decayed_36m | 4 |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | decayed_50pct | 1 |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | not_recovered_50pct_36m | 1 |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | recovery_not_decayed_36m | 2 |
| MOMENTUM | 10 | inverse_vol | geographic | decayed_50pct | 2 |
| MOMENTUM | 10 | inverse_vol | geographic | not_recovered_50pct_36m | 1 |
| MOMENTUM | 10 | inverse_vol | geographic | recovery_not_decayed_36m | 1 |
| MOMENTUM | 10 | inverse_vol | leveraged_short | decayed_50pct | 26 |
| MOMENTUM | 10 | inverse_vol | leveraged_short | no_drawdown | 9 |
| MOMENTUM | 10 | inverse_vol | leveraged_short | not_recovered_50pct_36m | 31 |
| MOMENTUM | 10 | inverse_vol | leveraged_short | not_recovered_50pct_censored | 9 |
| MOMENTUM | 10 | inverse_vol | leveraged_short | recovery_not_decayed_36m | 32 |
| MOMENTUM | 10 | inverse_vol | leveraged_short | recovery_not_decayed_censored | 11 |
| MOMENTUM | 10 | inverse_vol | mixed | decayed_50pct | 10 |
| MOMENTUM | 10 | inverse_vol | mixed | no_drawdown | 10 |
| MOMENTUM | 10 | inverse_vol | mixed | not_recovered_50pct_36m | 17 |
| MOMENTUM | 10 | inverse_vol | mixed | recovery_not_decayed_36m | 39 |
| MOMENTUM | 10 | inverse_vol | thematic | recovery_not_decayed_36m | 2 |
| MOMENTUM | 15 | equal | bond | recovery_not_decayed_36m | 1 |
| MOMENTUM | 15 | equal | commodity | not_recovered_50pct_36m | 1 |
| MOMENTUM | 15 | equal | commodity | recovery_not_decayed_36m | 1 |
| MOMENTUM | 15 | equal | equity_global_sector | recovery_not_decayed_36m | 1 |
| MOMENTUM | 15 | equal | leveraged_short | decayed_50pct | 33 |
| MOMENTUM | 15 | equal | leveraged_short | no_drawdown | 13 |
| MOMENTUM | 15 | equal | leveraged_short | not_recovered_50pct_36m | 19 |
| MOMENTUM | 15 | equal | leveraged_short | not_recovered_50pct_censored | 7 |
| MOMENTUM | 15 | equal | leveraged_short | recovery_not_decayed_36m | 29 |
| MOMENTUM | 15 | equal | leveraged_short | recovery_not_decayed_censored | 9 |
| MOMENTUM | 15 | equal | mixed | decayed_50pct | 25 |
| MOMENTUM | 15 | equal | mixed | no_drawdown | 5 |
| MOMENTUM | 15 | equal | mixed | not_recovered_50pct_36m | 11 |
| MOMENTUM | 15 | equal | mixed | recovery_not_decayed_36m | 58 |
| MOMENTUM | 15 | inverse_vol | bond | recovery_not_decayed_36m | 1 |
| MOMENTUM | 15 | inverse_vol | commodity | not_recovered_50pct_36m | 2 |
| MOMENTUM | 15 | inverse_vol | commodity | recovery_not_decayed_36m | 2 |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | decayed_50pct | 1 |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | not_recovered_50pct_36m | 1 |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | recovery_not_decayed_36m | 4 |
| MOMENTUM | 15 | inverse_vol | geographic | recovery_not_decayed_36m | 1 |
| MOMENTUM | 15 | inverse_vol | leveraged_short | decayed_50pct | 20 |
| MOMENTUM | 15 | inverse_vol | leveraged_short | no_drawdown | 8 |
| MOMENTUM | 15 | inverse_vol | leveraged_short | not_recovered_50pct_36m | 15 |
| MOMENTUM | 15 | inverse_vol | leveraged_short | not_recovered_50pct_censored | 11 |
| MOMENTUM | 15 | inverse_vol | leveraged_short | recovery_not_decayed_36m | 22 |
| MOMENTUM | 15 | inverse_vol | leveraged_short | recovery_not_decayed_censored | 12 |
| MOMENTUM | 15 | inverse_vol | mixed | decayed_50pct | 22 |
| MOMENTUM | 15 | inverse_vol | mixed | no_drawdown | 10 |
| MOMENTUM | 15 | inverse_vol | mixed | not_recovered_50pct_36m | 13 |
| MOMENTUM | 15 | inverse_vol | mixed | not_recovered_50pct_censored | 1 |
| MOMENTUM | 15 | inverse_vol | mixed | recovery_not_decayed_36m | 66 |
| MOMENTUM | 15 | inverse_vol | thematic | recovery_not_decayed_36m | 1 |

## Rendimento assoluto per orizzonte

| Strategia | Top N | Peso | Famiglia | Mesi | Coorti | Rendimento medio | Positivi | Extra vs ACWI |
|---|---:|---|---|---:|---:|---:|---:|---:|
| CONTRARIAN | 5 | equal | commodity | 1 | 3 | 1.6% | 33.3% | -1.5% |
| CONTRARIAN | 5 | equal | commodity | 2 | 3 | -6.1% | 0.0% | -10.0% |
| CONTRARIAN | 5 | equal | commodity | 3 | 3 | -7.2% | 33.3% | -13.3% |
| CONTRARIAN | 5 | equal | commodity | 4 | 3 | -11.9% | 0.0% | -18.0% |
| CONTRARIAN | 5 | equal | commodity | 5 | 3 | -11.4% | 0.0% | -17.8% |
| CONTRARIAN | 5 | equal | commodity | 6 | 3 | -10.9% | 0.0% | -18.9% |
| CONTRARIAN | 5 | equal | commodity | 7 | 3 | -8.0% | 0.0% | -18.8% |
| CONTRARIAN | 5 | equal | commodity | 8 | 3 | -8.3% | 0.0% | -20.5% |
| CONTRARIAN | 5 | equal | commodity | 9 | 3 | -10.2% | 0.0% | -24.7% |
| CONTRARIAN | 5 | equal | commodity | 10 | 3 | -11.6% | 33.3% | -26.4% |
| CONTRARIAN | 5 | equal | commodity | 11 | 3 | -12.2% | 33.3% | -25.0% |
| CONTRARIAN | 5 | equal | commodity | 12 | 3 | -8.8% | 33.3% | -25.1% |
| CONTRARIAN | 5 | equal | commodity | 13 | 3 | -10.0% | 33.3% | -24.3% |
| CONTRARIAN | 5 | equal | commodity | 14 | 3 | -7.6% | 33.3% | -22.4% |
| CONTRARIAN | 5 | equal | commodity | 15 | 3 | -8.9% | 33.3% | -27.0% |
| CONTRARIAN | 5 | equal | commodity | 16 | 3 | -9.3% | 33.3% | -26.7% |
| CONTRARIAN | 5 | equal | commodity | 17 | 3 | -10.2% | 0.0% | -27.4% |
| CONTRARIAN | 5 | equal | commodity | 18 | 3 | -9.7% | 33.3% | -30.2% |
| CONTRARIAN | 5 | equal | commodity | 19 | 3 | -13.5% | 0.0% | -31.0% |
| CONTRARIAN | 5 | equal | commodity | 20 | 3 | -16.9% | 0.0% | -36.3% |
| CONTRARIAN | 5 | equal | commodity | 21 | 3 | -17.0% | 0.0% | -34.6% |
| CONTRARIAN | 5 | equal | commodity | 22 | 3 | -22.6% | 0.0% | -36.8% |
| CONTRARIAN | 5 | equal | commodity | 23 | 3 | -24.2% | 0.0% | -40.8% |
| CONTRARIAN | 5 | equal | commodity | 24 | 3 | -28.9% | 0.0% | -44.8% |
| CONTRARIAN | 5 | equal | commodity | 25 | 3 | -30.0% | 0.0% | -43.2% |
| CONTRARIAN | 5 | equal | commodity | 26 | 3 | -28.3% | 0.0% | -43.7% |
| CONTRARIAN | 5 | equal | commodity | 27 | 3 | -31.2% | 0.0% | -45.9% |
| CONTRARIAN | 5 | equal | commodity | 28 | 3 | -31.6% | 0.0% | -46.8% |
| CONTRARIAN | 5 | equal | commodity | 29 | 3 | -27.5% | 0.0% | -41.5% |
| CONTRARIAN | 5 | equal | commodity | 30 | 3 | -28.1% | 0.0% | -38.8% |
| CONTRARIAN | 5 | equal | commodity | 31 | 3 | -23.6% | 0.0% | -35.7% |
| CONTRARIAN | 5 | equal | commodity | 32 | 3 | -19.1% | 0.0% | -35.9% |
| CONTRARIAN | 5 | equal | commodity | 33 | 3 | -26.1% | 0.0% | -43.0% |
| CONTRARIAN | 5 | equal | commodity | 34 | 3 | -20.6% | 0.0% | -36.9% |
| CONTRARIAN | 5 | equal | commodity | 35 | 3 | -19.9% | 0.0% | -34.9% |
| CONTRARIAN | 5 | equal | commodity | 36 | 3 | -25.9% | 0.0% | -40.9% |
| CONTRARIAN | 5 | equal | geographic | 1 | 9 | -2.0% | 33.3% | -2.9% |
| CONTRARIAN | 5 | equal | geographic | 2 | 9 | -2.7% | 33.3% | -1.8% |
| CONTRARIAN | 5 | equal | geographic | 3 | 9 | 2.5% | 44.4% | 1.7% |
| CONTRARIAN | 5 | equal | geographic | 4 | 9 | 4.8% | 55.6% | 2.9% |
| CONTRARIAN | 5 | equal | geographic | 5 | 9 | 0.9% | 55.6% | -3.4% |
| CONTRARIAN | 5 | equal | geographic | 6 | 9 | 0.4% | 55.6% | -3.8% |
| CONTRARIAN | 5 | equal | geographic | 7 | 9 | 2.3% | 44.4% | -1.2% |
| CONTRARIAN | 5 | equal | geographic | 8 | 9 | 0.4% | 22.2% | -3.8% |
| CONTRARIAN | 5 | equal | geographic | 9 | 9 | -0.5% | 44.4% | -5.3% |
| CONTRARIAN | 5 | equal | geographic | 10 | 9 | -4.2% | 11.1% | -7.7% |
| CONTRARIAN | 5 | equal | geographic | 11 | 9 | -6.4% | 22.2% | -9.7% |
| CONTRARIAN | 5 | equal | geographic | 12 | 9 | -7.9% | 33.3% | -13.5% |
| CONTRARIAN | 5 | equal | geographic | 13 | 9 | -4.9% | 33.3% | -14.0% |
| CONTRARIAN | 5 | equal | geographic | 14 | 9 | -3.6% | 44.4% | -14.3% |
| CONTRARIAN | 5 | equal | geographic | 15 | 9 | -3.9% | 55.6% | -17.2% |
| CONTRARIAN | 5 | equal | geographic | 16 | 9 | -3.3% | 33.3% | -18.9% |
| CONTRARIAN | 5 | equal | geographic | 17 | 9 | -4.4% | 55.6% | -20.2% |
| CONTRARIAN | 5 | equal | geographic | 18 | 9 | -3.2% | 55.6% | -21.1% |
| CONTRARIAN | 5 | equal | geographic | 19 | 9 | 1.5% | 55.6% | -18.3% |
| CONTRARIAN | 5 | equal | geographic | 20 | 9 | 0.2% | 44.4% | -24.7% |
| CONTRARIAN | 5 | equal | geographic | 21 | 9 | 2.0% | 44.4% | -26.7% |
| CONTRARIAN | 5 | equal | geographic | 22 | 9 | 3.8% | 44.4% | -27.0% |
| CONTRARIAN | 5 | equal | geographic | 23 | 9 | 5.3% | 44.4% | -28.3% |
| CONTRARIAN | 5 | equal | geographic | 24 | 9 | 8.2% | 44.4% | -28.2% |
| CONTRARIAN | 5 | equal | geographic | 25 | 9 | 12.6% | 44.4% | -26.7% |
| CONTRARIAN | 5 | equal | geographic | 26 | 9 | 14.5% | 44.4% | -25.7% |
| CONTRARIAN | 5 | equal | geographic | 27 | 9 | 18.9% | 44.4% | -24.0% |
| CONTRARIAN | 5 | equal | geographic | 28 | 9 | 21.3% | 55.6% | -22.4% |
| CONTRARIAN | 5 | equal | geographic | 29 | 9 | 19.1% | 55.6% | -26.0% |
| CONTRARIAN | 5 | equal | geographic | 30 | 9 | 20.8% | 55.6% | -23.3% |
| CONTRARIAN | 5 | equal | geographic | 31 | 9 | 22.7% | 66.7% | -24.1% |
| CONTRARIAN | 5 | equal | geographic | 32 | 9 | 21.6% | 66.7% | -24.5% |
| CONTRARIAN | 5 | equal | geographic | 33 | 9 | 23.4% | 66.7% | -20.7% |
| CONTRARIAN | 5 | equal | geographic | 34 | 9 | 22.8% | 66.7% | -18.7% |
| CONTRARIAN | 5 | equal | geographic | 35 | 9 | 20.9% | 66.7% | -19.4% |
| CONTRARIAN | 5 | equal | geographic | 36 | 9 | 22.0% | 88.9% | -18.7% |
| CONTRARIAN | 5 | equal | leveraged_short | 1 | 193 | 1107.7% | 47.2% | 1106.7% |
| CONTRARIAN | 5 | equal | leveraged_short | 2 | 192 | 2168.7% | 49.5% | 2166.6% |
| CONTRARIAN | 5 | equal | leveraged_short | 3 | 191 | 1923.4% | 45.5% | 1920.2% |
| CONTRARIAN | 5 | equal | leveraged_short | 4 | 190 | 1868.0% | 47.9% | 1863.8% |
| CONTRARIAN | 5 | equal | leveraged_short | 5 | 189 | 2026.1% | 46.6% | 2020.9% |
| CONTRARIAN | 5 | equal | leveraged_short | 6 | 188 | 1902.9% | 49.5% | 1896.6% |
| CONTRARIAN | 5 | equal | leveraged_short | 7 | 187 | 2275.3% | 43.9% | 2268.0% |
| CONTRARIAN | 5 | equal | leveraged_short | 8 | 186 | 3061.5% | 46.8% | 3053.3% |
| CONTRARIAN | 5 | equal | leveraged_short | 9 | 185 | 2839.0% | 49.7% | 2829.9% |
| CONTRARIAN | 5 | equal | leveraged_short | 10 | 184 | 4360.6% | 50.0% | 4350.4% |
| CONTRARIAN | 5 | equal | leveraged_short | 11 | 183 | 6262.3% | 49.7% | 6251.1% |
| CONTRARIAN | 5 | equal | leveraged_short | 12 | 182 | 3443.5% | 48.4% | 3431.5% |
| CONTRARIAN | 5 | equal | leveraged_short | 13 | 181 | 3812.6% | 47.0% | 3799.7% |
| CONTRARIAN | 5 | equal | leveraged_short | 14 | 180 | 3047.4% | 46.1% | 3033.3% |
| CONTRARIAN | 5 | equal | leveraged_short | 15 | 179 | 3068.2% | 46.9% | 3053.2% |
| CONTRARIAN | 5 | equal | leveraged_short | 16 | 178 | 1960.8% | 46.6% | 1944.9% |
| CONTRARIAN | 5 | equal | leveraged_short | 17 | 177 | 1978.9% | 45.8% | 1961.9% |
| CONTRARIAN | 5 | equal | leveraged_short | 18 | 176 | 2482.3% | 44.9% | 2464.5% |
| CONTRARIAN | 5 | equal | leveraged_short | 19 | 175 | 3110.9% | 42.9% | 3092.2% |
| CONTRARIAN | 5 | equal | leveraged_short | 20 | 174 | 2008.4% | 43.1% | 1989.0% |
| CONTRARIAN | 5 | equal | leveraged_short | 21 | 173 | 2082.7% | 43.4% | 2062.5% |
| CONTRARIAN | 5 | equal | leveraged_short | 22 | 172 | 1719.0% | 46.5% | 1698.0% |
| CONTRARIAN | 5 | equal | leveraged_short | 23 | 171 | 1460.7% | 45.6% | 1439.0% |
| CONTRARIAN | 5 | equal | leveraged_short | 24 | 170 | 1505.9% | 45.3% | 1483.4% |
| CONTRARIAN | 5 | equal | leveraged_short | 25 | 169 | 1578.4% | 44.4% | 1555.1% |
| CONTRARIAN | 5 | equal | leveraged_short | 26 | 168 | 1742.1% | 42.9% | 1718.0% |
| CONTRARIAN | 5 | equal | leveraged_short | 27 | 167 | 1594.4% | 43.7% | 1569.4% |
| CONTRARIAN | 5 | equal | leveraged_short | 28 | 166 | 1494.7% | 44.0% | 1468.8% |
| CONTRARIAN | 5 | equal | leveraged_short | 29 | 165 | 1410.6% | 44.8% | 1383.8% |
| CONTRARIAN | 5 | equal | leveraged_short | 30 | 164 | 1193.5% | 45.1% | 1165.4% |
| CONTRARIAN | 5 | equal | leveraged_short | 31 | 163 | 1046.7% | 46.0% | 1017.7% |
| CONTRARIAN | 5 | equal | leveraged_short | 32 | 162 | 1078.0% | 42.6% | 1047.9% |
| CONTRARIAN | 5 | equal | leveraged_short | 33 | 161 | 1009.1% | 40.4% | 977.8% |
| CONTRARIAN | 5 | equal | leveraged_short | 34 | 160 | 970.9% | 41.2% | 938.4% |
| CONTRARIAN | 5 | equal | leveraged_short | 35 | 159 | 988.1% | 41.5% | 954.4% |
| CONTRARIAN | 5 | equal | leveraged_short | 36 | 158 | 1090.0% | 42.4% | 1055.4% |
| CONTRARIAN | 5 | equal | mixed | 1 | 8 | 307.6% | 37.5% | 306.2% |
| CONTRARIAN | 5 | equal | mixed | 2 | 8 | 286.1% | 50.0% | 280.2% |
| CONTRARIAN | 5 | equal | mixed | 3 | 8 | 645.9% | 50.0% | 639.8% |
| CONTRARIAN | 5 | equal | mixed | 4 | 8 | 636.0% | 50.0% | 631.2% |
| CONTRARIAN | 5 | equal | mixed | 5 | 8 | 264.2% | 37.5% | 258.1% |
| CONTRARIAN | 5 | equal | mixed | 6 | 8 | -4.3% | 25.0% | -10.2% |
| CONTRARIAN | 5 | equal | mixed | 7 | 8 | 262.7% | 37.5% | 255.5% |
| CONTRARIAN | 5 | equal | mixed | 8 | 8 | 96.6% | 50.0% | 87.1% |
| CONTRARIAN | 5 | equal | mixed | 9 | 8 | 248.6% | 37.5% | 237.5% |
| CONTRARIAN | 5 | equal | mixed | 10 | 8 | 263.3% | 50.0% | 252.3% |
| CONTRARIAN | 5 | equal | mixed | 11 | 8 | -2.7% | 25.0% | -15.5% |
| CONTRARIAN | 5 | equal | mixed | 12 | 8 | 4.4% | 37.5% | -10.3% |
| CONTRARIAN | 5 | equal | mixed | 13 | 8 | 6.5% | 50.0% | -10.0% |
| CONTRARIAN | 5 | equal | mixed | 14 | 8 | 1.5% | 25.0% | -11.3% |
| CONTRARIAN | 5 | equal | mixed | 15 | 8 | -0.6% | 25.0% | -11.8% |
| CONTRARIAN | 5 | equal | mixed | 16 | 8 | 5.3% | 37.5% | -7.7% |
| CONTRARIAN | 5 | equal | mixed | 17 | 8 | 277.2% | 62.5% | 261.5% |
| CONTRARIAN | 5 | equal | mixed | 18 | 8 | 277.6% | 50.0% | 259.5% |
| CONTRARIAN | 5 | equal | mixed | 19 | 8 | 354.6% | 50.0% | 332.8% |
| CONTRARIAN | 5 | equal | mixed | 20 | 8 | 1686.0% | 50.0% | 1662.3% |
| CONTRARIAN | 5 | equal | mixed | 21 | 8 | 2136.8% | 62.5% | 2111.6% |
| CONTRARIAN | 5 | equal | mixed | 22 | 8 | 2496.5% | 62.5% | 2467.0% |
| CONTRARIAN | 5 | equal | mixed | 23 | 8 | 4671.2% | 87.5% | 4639.2% |
| CONTRARIAN | 5 | equal | mixed | 24 | 8 | 3907.3% | 62.5% | 3874.2% |
| CONTRARIAN | 5 | equal | mixed | 25 | 8 | 3989.0% | 62.5% | 3953.8% |
| CONTRARIAN | 5 | equal | mixed | 26 | 8 | 3964.9% | 62.5% | 3927.2% |
| CONTRARIAN | 5 | equal | mixed | 27 | 8 | 3852.5% | 62.5% | 3816.1% |
| CONTRARIAN | 5 | equal | mixed | 28 | 8 | 3450.5% | 62.5% | 3413.2% |
| CONTRARIAN | 5 | equal | mixed | 29 | 8 | 3312.5% | 62.5% | 3275.8% |
| CONTRARIAN | 5 | equal | mixed | 30 | 8 | 3932.6% | 75.0% | 3899.5% |
| CONTRARIAN | 5 | equal | mixed | 31 | 8 | 3537.2% | 62.5% | 3502.3% |
| CONTRARIAN | 5 | equal | mixed | 32 | 8 | 3693.1% | 62.5% | 3656.2% |
| CONTRARIAN | 5 | equal | mixed | 33 | 8 | 3804.4% | 62.5% | 3765.9% |
| CONTRARIAN | 5 | equal | mixed | 34 | 8 | 3908.2% | 62.5% | 3869.0% |
| CONTRARIAN | 5 | equal | mixed | 35 | 8 | 4283.8% | 62.5% | 4242.3% |
| CONTRARIAN | 5 | equal | mixed | 36 | 8 | 4188.3% | 62.5% | 4143.5% |
| CONTRARIAN | 5 | inverse_vol | commodity | 1 | 2 | -4.3% | 0.0% | -8.2% |
| CONTRARIAN | 5 | inverse_vol | commodity | 2 | 2 | -9.3% | 0.0% | -12.8% |
| CONTRARIAN | 5 | inverse_vol | commodity | 3 | 2 | -8.7% | 0.0% | -15.6% |
| CONTRARIAN | 5 | inverse_vol | commodity | 4 | 2 | -12.3% | 0.0% | -20.6% |
| CONTRARIAN | 5 | inverse_vol | commodity | 5 | 2 | -12.3% | 0.0% | -18.7% |
| CONTRARIAN | 5 | inverse_vol | commodity | 6 | 2 | -9.7% | 0.0% | -19.9% |
| CONTRARIAN | 5 | inverse_vol | commodity | 7 | 2 | -8.4% | 0.0% | -19.9% |
| CONTRARIAN | 5 | inverse_vol | commodity | 8 | 2 | -8.9% | 0.0% | -20.3% |
| CONTRARIAN | 5 | inverse_vol | commodity | 9 | 2 | -11.1% | 0.0% | -25.1% |
| CONTRARIAN | 5 | inverse_vol | commodity | 10 | 2 | -12.0% | 0.0% | -25.2% |
| CONTRARIAN | 5 | inverse_vol | commodity | 11 | 2 | -14.5% | 0.0% | -27.4% |
| CONTRARIAN | 5 | inverse_vol | commodity | 12 | 2 | -15.1% | 0.0% | -30.3% |
| CONTRARIAN | 5 | inverse_vol | commodity | 13 | 2 | -18.2% | 0.0% | -30.2% |
| CONTRARIAN | 5 | inverse_vol | commodity | 14 | 2 | -19.5% | 0.0% | -31.4% |
| CONTRARIAN | 5 | inverse_vol | commodity | 15 | 2 | -20.0% | 0.0% | -35.6% |
| CONTRARIAN | 5 | inverse_vol | commodity | 16 | 2 | -17.8% | 0.0% | -31.2% |
| CONTRARIAN | 5 | inverse_vol | commodity | 17 | 2 | -18.4% | 0.0% | -32.6% |
| CONTRARIAN | 5 | inverse_vol | commodity | 18 | 2 | -18.2% | 0.0% | -35.6% |
| CONTRARIAN | 5 | inverse_vol | commodity | 19 | 2 | -20.8% | 0.0% | -35.9% |
| CONTRARIAN | 5 | inverse_vol | commodity | 20 | 2 | -24.9% | 0.0% | -42.2% |
| CONTRARIAN | 5 | inverse_vol | commodity | 21 | 2 | -26.0% | 0.0% | -39.5% |
| CONTRARIAN | 5 | inverse_vol | commodity | 22 | 2 | -28.7% | 0.0% | -38.8% |
| CONTRARIAN | 5 | inverse_vol | commodity | 23 | 2 | -28.7% | 0.0% | -43.1% |
| CONTRARIAN | 5 | inverse_vol | commodity | 24 | 2 | -32.5% | 0.0% | -42.5% |
| CONTRARIAN | 5 | inverse_vol | commodity | 25 | 2 | -33.8% | 0.0% | -40.7% |
| CONTRARIAN | 5 | inverse_vol | commodity | 26 | 2 | -30.7% | 0.0% | -39.1% |
| CONTRARIAN | 5 | inverse_vol | commodity | 27 | 2 | -33.6% | 0.0% | -41.1% |
| CONTRARIAN | 5 | inverse_vol | commodity | 28 | 2 | -33.5% | 0.0% | -43.3% |
| CONTRARIAN | 5 | inverse_vol | commodity | 29 | 2 | -26.1% | 0.0% | -33.5% |
| CONTRARIAN | 5 | inverse_vol | commodity | 30 | 2 | -25.9% | 0.0% | -32.9% |
| CONTRARIAN | 5 | inverse_vol | commodity | 31 | 2 | -19.5% | 0.0% | -30.4% |
| CONTRARIAN | 5 | inverse_vol | commodity | 32 | 2 | -12.2% | 50.0% | -25.8% |
| CONTRARIAN | 5 | inverse_vol | commodity | 33 | 2 | -20.5% | 0.0% | -34.5% |
| CONTRARIAN | 5 | inverse_vol | commodity | 34 | 2 | -12.2% | 0.0% | -26.7% |
| CONTRARIAN | 5 | inverse_vol | commodity | 35 | 2 | -11.7% | 0.0% | -27.3% |
| CONTRARIAN | 5 | inverse_vol | commodity | 36 | 2 | -17.7% | 0.0% | -34.2% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 1 | 4 | 0.2% | 50.0% | -0.6% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 2 | 4 | 1.2% | 25.0% | 2.5% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 3 | 4 | 8.6% | 75.0% | 8.0% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 4 | 4 | 11.1% | 100.0% | 12.6% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 5 | 4 | 12.3% | 100.0% | 9.4% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 6 | 4 | 16.8% | 100.0% | 13.2% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 7 | 4 | 16.5% | 75.0% | 10.6% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 8 | 4 | 11.5% | 75.0% | 6.7% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 9 | 4 | 10.3% | 75.0% | 6.9% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 10 | 4 | 11.5% | 50.0% | 8.2% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 11 | 4 | 13.8% | 75.0% | 9.3% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 12 | 4 | 20.3% | 100.0% | 15.0% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 13 | 4 | 24.5% | 100.0% | 19.8% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 14 | 4 | 33.1% | 100.0% | 26.1% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 15 | 4 | 18.6% | 100.0% | 15.1% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 16 | 4 | 25.2% | 100.0% | 16.7% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 17 | 4 | 27.1% | 100.0% | 21.2% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 18 | 4 | 13.1% | 75.0% | 11.5% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 19 | 4 | 15.7% | 75.0% | 15.3% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 20 | 4 | 6.4% | 50.0% | 1.9% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 21 | 4 | 2.6% | 50.0% | -2.3% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 22 | 4 | 4.0% | 50.0% | -5.8% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 23 | 4 | 4.1% | 50.0% | -5.5% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 24 | 4 | 3.0% | 75.0% | -7.8% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 25 | 4 | 0.3% | 75.0% | -6.5% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 26 | 4 | -0.8% | 50.0% | -8.1% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 27 | 4 | 0.4% | 75.0% | -13.1% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 28 | 4 | 1.3% | 75.0% | -13.3% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 29 | 4 | 0.1% | 75.0% | -14.1% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 30 | 4 | 4.3% | 75.0% | -13.3% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 31 | 4 | 6.0% | 75.0% | -10.9% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 32 | 4 | 5.5% | 75.0% | -13.7% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 33 | 4 | 7.2% | 75.0% | -15.6% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 34 | 4 | 9.9% | 75.0% | -14.6% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 35 | 4 | 13.1% | 75.0% | -14.9% |
| CONTRARIAN | 5 | inverse_vol | equity_global_sector | 36 | 4 | 18.2% | 75.0% | -12.7% |
| CONTRARIAN | 5 | inverse_vol | geographic | 1 | 20 | 265.0% | 55.0% | 263.2% |
| CONTRARIAN | 5 | inverse_vol | geographic | 2 | 20 | 453.9% | 55.0% | 452.3% |
| CONTRARIAN | 5 | inverse_vol | geographic | 3 | 20 | 728.1% | 50.0% | 724.2% |
| CONTRARIAN | 5 | inverse_vol | geographic | 4 | 20 | 291.5% | 55.0% | 286.3% |
| CONTRARIAN | 5 | inverse_vol | geographic | 5 | 20 | 1.0% | 50.0% | -4.4% |
| CONTRARIAN | 5 | inverse_vol | geographic | 6 | 20 | 476.8% | 60.0% | 471.2% |
| CONTRARIAN | 5 | inverse_vol | geographic | 7 | 20 | 447.4% | 50.0% | 441.4% |
| CONTRARIAN | 5 | inverse_vol | geographic | 8 | 20 | 11.7% | 55.0% | 5.2% |
| CONTRARIAN | 5 | inverse_vol | geographic | 9 | 20 | 1.1% | 50.0% | -5.8% |
| CONTRARIAN | 5 | inverse_vol | geographic | 10 | 20 | -0.0% | 35.0% | -6.8% |
| CONTRARIAN | 5 | inverse_vol | geographic | 11 | 20 | -0.6% | 40.0% | -9.2% |
| CONTRARIAN | 5 | inverse_vol | geographic | 12 | 20 | -1.0% | 40.0% | -10.3% |
| CONTRARIAN | 5 | inverse_vol | geographic | 13 | 20 | -0.2% | 40.0% | -11.5% |
| CONTRARIAN | 5 | inverse_vol | geographic | 14 | 20 | 0.8% | 40.0% | -11.6% |
| CONTRARIAN | 5 | inverse_vol | geographic | 15 | 20 | 0.5% | 45.0% | -14.1% |
| CONTRARIAN | 5 | inverse_vol | geographic | 16 | 20 | 3.1% | 50.0% | -14.0% |
| CONTRARIAN | 5 | inverse_vol | geographic | 17 | 20 | 3.1% | 50.0% | -15.1% |
| CONTRARIAN | 5 | inverse_vol | geographic | 18 | 20 | 4.1% | 60.0% | -16.8% |
| CONTRARIAN | 5 | inverse_vol | geographic | 19 | 20 | 298.3% | 60.0% | 274.6% |
| CONTRARIAN | 5 | inverse_vol | geographic | 20 | 20 | 8.1% | 60.0% | -18.2% |
| CONTRARIAN | 5 | inverse_vol | geographic | 21 | 20 | 9.2% | 55.0% | -19.5% |
| CONTRARIAN | 5 | inverse_vol | geographic | 22 | 20 | 9.2% | 65.0% | -20.3% |
| CONTRARIAN | 5 | inverse_vol | geographic | 23 | 20 | 317.5% | 65.0% | 285.9% |
| CONTRARIAN | 5 | inverse_vol | geographic | 24 | 20 | 10.7% | 60.0% | -21.6% |
| CONTRARIAN | 5 | inverse_vol | geographic | 25 | 20 | 13.3% | 65.0% | -21.1% |
| CONTRARIAN | 5 | inverse_vol | geographic | 26 | 20 | 13.5% | 65.0% | -22.7% |
| CONTRARIAN | 5 | inverse_vol | geographic | 27 | 20 | 16.5% | 65.0% | -19.9% |
| CONTRARIAN | 5 | inverse_vol | geographic | 28 | 20 | 18.3% | 70.0% | -19.2% |
| CONTRARIAN | 5 | inverse_vol | geographic | 29 | 20 | 18.5% | 75.0% | -20.2% |
| CONTRARIAN | 5 | inverse_vol | geographic | 30 | 20 | 18.4% | 80.0% | -21.0% |
| CONTRARIAN | 5 | inverse_vol | geographic | 31 | 20 | 20.1% | 75.0% | -19.5% |
| CONTRARIAN | 5 | inverse_vol | geographic | 32 | 20 | 21.2% | 75.0% | -18.6% |
| CONTRARIAN | 5 | inverse_vol | geographic | 33 | 20 | 20.8% | 85.0% | -17.2% |
| CONTRARIAN | 5 | inverse_vol | geographic | 34 | 20 | 22.0% | 80.0% | -17.1% |
| CONTRARIAN | 5 | inverse_vol | geographic | 35 | 20 | 20.7% | 80.0% | -16.6% |
| CONTRARIAN | 5 | inverse_vol | geographic | 36 | 20 | 20.5% | 80.0% | -17.6% |
| CONTRARIAN | 5 | inverse_vol | leveraged_long | 1 | 1 | -12.8% | 0.0% | -9.9% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 1 | 152 | 655.7% | 45.4% | 654.7% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 2 | 152 | 2423.9% | 45.4% | 2421.8% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 3 | 151 | 2042.4% | 45.7% | 2039.3% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 4 | 150 | 2282.9% | 46.7% | 2278.8% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 5 | 149 | 2272.5% | 44.3% | 2267.4% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 6 | 148 | 1820.9% | 48.0% | 1814.8% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 7 | 147 | 2223.8% | 49.0% | 2216.5% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 8 | 146 | 3407.8% | 46.6% | 3399.4% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 9 | 145 | 3880.8% | 46.9% | 3871.3% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 10 | 144 | 4748.7% | 45.8% | 4737.8% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 11 | 143 | 5746.6% | 49.0% | 5735.0% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 12 | 142 | 3731.7% | 44.4% | 3719.1% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 13 | 141 | 3053.0% | 45.4% | 3039.4% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 14 | 140 | 2540.4% | 43.6% | 2526.0% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 15 | 139 | 2849.0% | 43.2% | 2833.8% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 16 | 138 | 2061.7% | 44.9% | 2045.6% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 17 | 137 | 1997.3% | 46.7% | 1980.0% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 18 | 136 | 2190.9% | 44.1% | 2172.9% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 19 | 135 | 2406.7% | 41.5% | 2387.8% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 20 | 134 | 1826.0% | 44.0% | 1806.2% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 21 | 133 | 1737.4% | 46.6% | 1716.9% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 22 | 132 | 1546.7% | 46.2% | 1525.6% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 23 | 131 | 1424.2% | 48.1% | 1402.2% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 24 | 130 | 1300.0% | 47.7% | 1277.0% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 25 | 129 | 1491.1% | 46.5% | 1467.0% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 26 | 128 | 1616.1% | 46.9% | 1590.8% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 27 | 127 | 1540.1% | 48.0% | 1514.2% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 28 | 126 | 1650.4% | 47.6% | 1623.7% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 29 | 125 | 1643.8% | 48.8% | 1616.0% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 30 | 124 | 1483.3% | 47.6% | 1454.5% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 31 | 123 | 1249.4% | 44.7% | 1219.6% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 32 | 122 | 1373.5% | 42.6% | 1342.5% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 33 | 121 | 1330.3% | 44.6% | 1297.8% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 34 | 120 | 1245.9% | 46.7% | 1212.1% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 35 | 119 | 1269.4% | 42.0% | 1234.7% |
| CONTRARIAN | 5 | inverse_vol | leveraged_short | 36 | 118 | 1370.2% | 44.1% | 1334.5% |
| CONTRARIAN | 5 | inverse_vol | mixed | 1 | 34 | 1.8% | 55.9% | 0.5% |
| CONTRARIAN | 5 | inverse_vol | mixed | 2 | 34 | 168.8% | 58.8% | 165.5% |
| CONTRARIAN | 5 | inverse_vol | mixed | 3 | 34 | 2.8% | 55.9% | -0.4% |
| CONTRARIAN | 5 | inverse_vol | mixed | 4 | 34 | 168.0% | 58.8% | 163.5% |
| CONTRARIAN | 5 | inverse_vol | mixed | 5 | 34 | 1423.0% | 58.8% | 1417.3% |
| CONTRARIAN | 5 | inverse_vol | mixed | 6 | 34 | 1523.0% | 64.7% | 1516.2% |
| CONTRARIAN | 5 | inverse_vol | mixed | 7 | 34 | 1923.5% | 55.9% | 1916.3% |
| CONTRARIAN | 5 | inverse_vol | mixed | 8 | 34 | 1976.5% | 52.9% | 1968.7% |
| CONTRARIAN | 5 | inverse_vol | mixed | 9 | 34 | 1847.3% | 55.9% | 1838.0% |
| CONTRARIAN | 5 | inverse_vol | mixed | 10 | 34 | 1282.7% | 61.8% | 1274.0% |
| CONTRARIAN | 5 | inverse_vol | mixed | 11 | 34 | 1221.1% | 58.8% | 1210.7% |
| CONTRARIAN | 5 | inverse_vol | mixed | 12 | 34 | 1687.8% | 61.8% | 1676.6% |
| CONTRARIAN | 5 | inverse_vol | mixed | 13 | 34 | 1370.4% | 64.7% | 1358.4% |
| CONTRARIAN | 5 | inverse_vol | mixed | 14 | 34 | 1340.8% | 58.8% | 1327.5% |
| CONTRARIAN | 5 | inverse_vol | mixed | 15 | 34 | 1229.8% | 47.1% | 1215.5% |
| CONTRARIAN | 5 | inverse_vol | mixed | 16 | 34 | 1370.4% | 44.1% | 1355.8% |
| CONTRARIAN | 5 | inverse_vol | mixed | 17 | 34 | 1517.2% | 47.1% | 1501.4% |
| CONTRARIAN | 5 | inverse_vol | mixed | 18 | 34 | 1517.9% | 52.9% | 1500.3% |
| CONTRARIAN | 5 | inverse_vol | mixed | 19 | 34 | 1446.9% | 47.1% | 1428.4% |
| CONTRARIAN | 5 | inverse_vol | mixed | 20 | 34 | 1832.7% | 50.0% | 1814.9% |
| CONTRARIAN | 5 | inverse_vol | mixed | 21 | 34 | 1808.8% | 50.0% | 1789.3% |
| CONTRARIAN | 5 | inverse_vol | mixed | 22 | 34 | 1990.8% | 58.8% | 1969.6% |
| CONTRARIAN | 5 | inverse_vol | mixed | 23 | 34 | 1676.6% | 47.1% | 1654.7% |
| CONTRARIAN | 5 | inverse_vol | mixed | 24 | 34 | 2086.8% | 52.9% | 2064.1% |
| CONTRARIAN | 5 | inverse_vol | mixed | 25 | 34 | 2129.0% | 52.9% | 2106.2% |
| CONTRARIAN | 5 | inverse_vol | mixed | 26 | 34 | 2277.5% | 50.0% | 2255.1% |
| CONTRARIAN | 5 | inverse_vol | mixed | 27 | 34 | 2210.2% | 50.0% | 2186.6% |
| CONTRARIAN | 5 | inverse_vol | mixed | 28 | 34 | 1808.5% | 52.9% | 1783.7% |
| CONTRARIAN | 5 | inverse_vol | mixed | 29 | 34 | 1668.5% | 50.0% | 1643.5% |
| CONTRARIAN | 5 | inverse_vol | mixed | 30 | 34 | 1689.4% | 52.9% | 1663.8% |
| CONTRARIAN | 5 | inverse_vol | mixed | 31 | 34 | 1737.6% | 52.9% | 1710.6% |
| CONTRARIAN | 5 | inverse_vol | mixed | 32 | 34 | 1695.0% | 52.9% | 1667.1% |
| CONTRARIAN | 5 | inverse_vol | mixed | 33 | 34 | 1656.9% | 55.9% | 1628.3% |
| CONTRARIAN | 5 | inverse_vol | mixed | 34 | 34 | 1678.3% | 52.9% | 1649.7% |
| CONTRARIAN | 5 | inverse_vol | mixed | 35 | 34 | 1744.8% | 55.9% | 1713.2% |
| CONTRARIAN | 5 | inverse_vol | mixed | 36 | 34 | 1886.4% | 58.8% | 1854.0% |
| CONTRARIAN | 10 | equal | commodity | 1 | 1 | 2.0% | 100.0% | -2.0% |
| CONTRARIAN | 10 | equal | commodity | 2 | 1 | -7.6% | 0.0% | -13.1% |
| CONTRARIAN | 10 | equal | commodity | 3 | 1 | -12.4% | 0.0% | -20.1% |
| CONTRARIAN | 10 | equal | commodity | 4 | 1 | -13.5% | 0.0% | -16.3% |
| CONTRARIAN | 10 | equal | commodity | 5 | 1 | -5.2% | 0.0% | -13.3% |
| CONTRARIAN | 10 | equal | commodity | 6 | 1 | -10.3% | 0.0% | -19.0% |
| CONTRARIAN | 10 | equal | commodity | 7 | 1 | -11.0% | 0.0% | -21.0% |
| CONTRARIAN | 10 | equal | commodity | 8 | 1 | -13.7% | 0.0% | -25.9% |
| CONTRARIAN | 10 | equal | commodity | 9 | 1 | -6.2% | 0.0% | -20.4% |
| CONTRARIAN | 10 | equal | commodity | 10 | 1 | -8.5% | 0.0% | -21.1% |
| CONTRARIAN | 10 | equal | commodity | 11 | 1 | -10.2% | 0.0% | -25.7% |
| CONTRARIAN | 10 | equal | commodity | 12 | 1 | -20.3% | 0.0% | -32.0% |
| CONTRARIAN | 10 | equal | commodity | 13 | 1 | -25.5% | 0.0% | -38.5% |
| CONTRARIAN | 10 | equal | commodity | 14 | 1 | -25.9% | 0.0% | -40.5% |
| CONTRARIAN | 10 | equal | commodity | 15 | 1 | -21.1% | 0.0% | -33.0% |
| CONTRARIAN | 10 | equal | commodity | 16 | 1 | -12.3% | 0.0% | -22.7% |
| CONTRARIAN | 10 | equal | commodity | 17 | 1 | -15.0% | 0.0% | -31.5% |
| CONTRARIAN | 10 | equal | commodity | 18 | 1 | -13.7% | 0.0% | -28.4% |
| CONTRARIAN | 10 | equal | commodity | 19 | 1 | -19.3% | 0.0% | -37.3% |
| CONTRARIAN | 10 | equal | commodity | 20 | 1 | -16.9% | 0.0% | -35.0% |
| CONTRARIAN | 10 | equal | commodity | 21 | 1 | -20.4% | 0.0% | -35.4% |
| CONTRARIAN | 10 | equal | commodity | 22 | 1 | -28.0% | 0.0% | -44.0% |
| CONTRARIAN | 10 | equal | commodity | 23 | 1 | -29.0% | 0.0% | -37.1% |
| CONTRARIAN | 10 | equal | commodity | 24 | 1 | -28.7% | 0.0% | -33.0% |
| CONTRARIAN | 10 | equal | commodity | 25 | 1 | -23.3% | 0.0% | -35.7% |
| CONTRARIAN | 10 | equal | commodity | 26 | 1 | -28.2% | 0.0% | -40.0% |
| CONTRARIAN | 10 | equal | commodity | 27 | 1 | -29.9% | 0.0% | -39.3% |
| CONTRARIAN | 10 | equal | commodity | 28 | 1 | -27.6% | 0.0% | -31.2% |
| CONTRARIAN | 10 | equal | commodity | 29 | 1 | -20.4% | 0.0% | -22.7% |
| CONTRARIAN | 10 | equal | commodity | 30 | 1 | -21.0% | 0.0% | -30.9% |
| CONTRARIAN | 10 | equal | commodity | 31 | 1 | -8.1% | 0.0% | -19.5% |
| CONTRARIAN | 10 | equal | commodity | 32 | 1 | -15.1% | 0.0% | -26.8% |
| CONTRARIAN | 10 | equal | commodity | 33 | 1 | 0.2% | 100.0% | -11.4% |
| CONTRARIAN | 10 | equal | commodity | 34 | 1 | 5.0% | 100.0% | -10.9% |
| CONTRARIAN | 10 | equal | commodity | 35 | 1 | -4.8% | 0.0% | -21.1% |
| CONTRARIAN | 10 | equal | commodity | 36 | 1 | -0.8% | 0.0% | -18.1% |
| CONTRARIAN | 10 | equal | geographic | 1 | 3 | -5.4% | 33.3% | -5.1% |
| CONTRARIAN | 10 | equal | geographic | 2 | 3 | -2.4% | 33.3% | -2.4% |
| CONTRARIAN | 10 | equal | geographic | 3 | 3 | -0.2% | 33.3% | -2.7% |
| CONTRARIAN | 10 | equal | geographic | 4 | 3 | 6.8% | 100.0% | 2.3% |
| CONTRARIAN | 10 | equal | geographic | 5 | 3 | 8.9% | 100.0% | 2.1% |
| CONTRARIAN | 10 | equal | geographic | 6 | 3 | 11.0% | 100.0% | 3.9% |
| CONTRARIAN | 10 | equal | geographic | 7 | 3 | 10.6% | 100.0% | 3.6% |
| CONTRARIAN | 10 | equal | geographic | 8 | 3 | 8.8% | 66.7% | 6.6% |
| CONTRARIAN | 10 | equal | geographic | 9 | 3 | 4.7% | 66.7% | 2.3% |
| CONTRARIAN | 10 | equal | geographic | 10 | 3 | -2.5% | 33.3% | -1.1% |
| CONTRARIAN | 10 | equal | geographic | 11 | 3 | -3.2% | 33.3% | -6.1% |
| CONTRARIAN | 10 | equal | geographic | 12 | 3 | 1.4% | 33.3% | -5.8% |
| CONTRARIAN | 10 | equal | geographic | 13 | 3 | 6.1% | 33.3% | -5.3% |
| CONTRARIAN | 10 | equal | geographic | 14 | 3 | 5.9% | 33.3% | -7.2% |
| CONTRARIAN | 10 | equal | geographic | 15 | 3 | 4.4% | 33.3% | -10.7% |
| CONTRARIAN | 10 | equal | geographic | 16 | 3 | 6.7% | 33.3% | -12.1% |
| CONTRARIAN | 10 | equal | geographic | 17 | 3 | 6.1% | 66.7% | -14.6% |
| CONTRARIAN | 10 | equal | geographic | 18 | 3 | 7.8% | 66.7% | -17.6% |
| CONTRARIAN | 10 | equal | geographic | 19 | 3 | 11.3% | 66.7% | -18.2% |
| CONTRARIAN | 10 | equal | geographic | 20 | 3 | 11.5% | 66.7% | -19.3% |
| CONTRARIAN | 10 | equal | geographic | 21 | 3 | 17.9% | 66.7% | -16.5% |
| CONTRARIAN | 10 | equal | geographic | 22 | 3 | 20.7% | 100.0% | -16.6% |
| CONTRARIAN | 10 | equal | geographic | 23 | 3 | 18.2% | 100.0% | -22.5% |
| CONTRARIAN | 10 | equal | geographic | 24 | 3 | 25.2% | 100.0% | -17.4% |
| CONTRARIAN | 10 | equal | geographic | 25 | 3 | 29.8% | 100.0% | -17.0% |
| CONTRARIAN | 10 | equal | geographic | 26 | 3 | 28.6% | 100.0% | -14.5% |
| CONTRARIAN | 10 | equal | geographic | 27 | 3 | 28.6% | 100.0% | -17.5% |
| CONTRARIAN | 10 | equal | geographic | 28 | 3 | 35.8% | 100.0% | -7.1% |
| CONTRARIAN | 10 | equal | geographic | 29 | 3 | 34.4% | 100.0% | -13.3% |
| CONTRARIAN | 10 | equal | geographic | 30 | 3 | 29.5% | 100.0% | -14.4% |
| CONTRARIAN | 10 | equal | geographic | 31 | 3 | 35.3% | 100.0% | -10.5% |
| CONTRARIAN | 10 | equal | geographic | 32 | 3 | 32.0% | 100.0% | -12.6% |
| CONTRARIAN | 10 | equal | geographic | 33 | 3 | 34.0% | 100.0% | -5.5% |
| CONTRARIAN | 10 | equal | geographic | 34 | 3 | 37.7% | 100.0% | 0.5% |
| CONTRARIAN | 10 | equal | geographic | 35 | 3 | 29.7% | 100.0% | -0.6% |
| CONTRARIAN | 10 | equal | geographic | 36 | 3 | 24.7% | 100.0% | -5.5% |
| CONTRARIAN | 10 | equal | leveraged_short | 1 | 174 | 618.6% | 48.9% | 617.7% |
| CONTRARIAN | 10 | equal | leveraged_short | 2 | 173 | 1313.5% | 48.6% | 1311.6% |
| CONTRARIAN | 10 | equal | leveraged_short | 3 | 172 | 1198.9% | 48.3% | 1195.9% |
| CONTRARIAN | 10 | equal | leveraged_short | 4 | 171 | 1651.1% | 48.5% | 1647.0% |
| CONTRARIAN | 10 | equal | leveraged_short | 5 | 170 | 1507.6% | 48.2% | 1502.5% |
| CONTRARIAN | 10 | equal | leveraged_short | 6 | 169 | 1203.3% | 49.1% | 1197.1% |
| CONTRARIAN | 10 | equal | leveraged_short | 7 | 168 | 1434.0% | 49.4% | 1426.7% |
| CONTRARIAN | 10 | equal | leveraged_short | 8 | 167 | 1942.0% | 49.7% | 1933.6% |
| CONTRARIAN | 10 | equal | leveraged_short | 9 | 166 | 1991.8% | 50.6% | 1982.4% |
| CONTRARIAN | 10 | equal | leveraged_short | 10 | 165 | 2617.5% | 50.3% | 2606.9% |
| CONTRARIAN | 10 | equal | leveraged_short | 11 | 164 | 4454.6% | 51.8% | 4443.0% |
| CONTRARIAN | 10 | equal | leveraged_short | 12 | 163 | 4067.1% | 52.8% | 4054.5% |
| CONTRARIAN | 10 | equal | leveraged_short | 13 | 162 | 2494.2% | 50.0% | 2480.6% |
| CONTRARIAN | 10 | equal | leveraged_short | 14 | 161 | 2352.5% | 49.7% | 2338.0% |
| CONTRARIAN | 10 | equal | leveraged_short | 15 | 160 | 2556.3% | 46.9% | 2540.8% |
| CONTRARIAN | 10 | equal | leveraged_short | 16 | 159 | 1963.1% | 45.9% | 1946.6% |
| CONTRARIAN | 10 | equal | leveraged_short | 17 | 158 | 1331.6% | 49.4% | 1314.3% |
| CONTRARIAN | 10 | equal | leveraged_short | 18 | 157 | 1593.2% | 49.0% | 1575.2% |
| CONTRARIAN | 10 | equal | leveraged_short | 19 | 156 | 2120.3% | 48.7% | 2101.2% |
| CONTRARIAN | 10 | equal | leveraged_short | 20 | 155 | 1983.0% | 46.5% | 1962.9% |
| CONTRARIAN | 10 | equal | leveraged_short | 21 | 154 | 1468.6% | 47.4% | 1447.8% |
| CONTRARIAN | 10 | equal | leveraged_short | 22 | 153 | 1238.9% | 47.1% | 1217.3% |
| CONTRARIAN | 10 | equal | leveraged_short | 23 | 152 | 926.7% | 46.1% | 904.4% |
| CONTRARIAN | 10 | equal | leveraged_short | 24 | 151 | 942.0% | 45.7% | 918.7% |
| CONTRARIAN | 10 | equal | leveraged_short | 25 | 150 | 998.5% | 45.3% | 974.4% |
| CONTRARIAN | 10 | equal | leveraged_short | 26 | 149 | 1073.3% | 47.7% | 1048.4% |
| CONTRARIAN | 10 | equal | leveraged_short | 27 | 148 | 1002.1% | 46.6% | 976.1% |
| CONTRARIAN | 10 | equal | leveraged_short | 28 | 147 | 999.4% | 49.7% | 972.6% |
| CONTRARIAN | 10 | equal | leveraged_short | 29 | 146 | 919.8% | 50.0% | 892.3% |
| CONTRARIAN | 10 | equal | leveraged_short | 30 | 145 | 764.9% | 51.0% | 736.1% |
| CONTRARIAN | 10 | equal | leveraged_short | 31 | 144 | 675.4% | 51.4% | 645.8% |
| CONTRARIAN | 10 | equal | leveraged_short | 32 | 143 | 712.6% | 50.3% | 681.9% |
| CONTRARIAN | 10 | equal | leveraged_short | 33 | 143 | 667.3% | 49.0% | 635.1% |
| CONTRARIAN | 10 | equal | leveraged_short | 34 | 142 | 680.7% | 50.0% | 647.6% |
| CONTRARIAN | 10 | equal | leveraged_short | 35 | 141 | 706.9% | 52.5% | 672.5% |
| CONTRARIAN | 10 | equal | leveraged_short | 36 | 140 | 816.8% | 52.1% | 781.6% |
| CONTRARIAN | 10 | equal | mixed | 1 | 35 | 68.7% | 54.3% | 66.8% |
| CONTRARIAN | 10 | equal | mixed | 2 | 35 | 95.0% | 62.9% | 91.4% |
| CONTRARIAN | 10 | equal | mixed | 3 | 35 | 136.2% | 60.0% | 132.2% |
| CONTRARIAN | 10 | equal | mixed | 4 | 35 | 186.9% | 62.9% | 182.6% |
| CONTRARIAN | 10 | equal | mixed | 5 | 35 | 150.3% | 45.7% | 144.7% |
| CONTRARIAN | 10 | equal | mixed | 6 | 35 | 640.3% | 51.4% | 634.4% |
| CONTRARIAN | 10 | equal | mixed | 7 | 35 | 633.0% | 51.4% | 626.9% |
| CONTRARIAN | 10 | equal | mixed | 8 | 35 | 653.4% | 54.3% | 646.2% |
| CONTRARIAN | 10 | equal | mixed | 9 | 35 | 643.9% | 51.4% | 635.8% |
| CONTRARIAN | 10 | equal | mixed | 10 | 35 | 682.7% | 54.3% | 674.9% |
| CONTRARIAN | 10 | equal | mixed | 11 | 35 | 656.8% | 45.7% | 648.2% |
| CONTRARIAN | 10 | equal | mixed | 12 | 35 | 604.3% | 42.9% | 595.2% |
| CONTRARIAN | 10 | equal | mixed | 13 | 35 | 556.0% | 51.4% | 545.9% |
| CONTRARIAN | 10 | equal | mixed | 14 | 35 | 554.5% | 48.6% | 543.6% |
| CONTRARIAN | 10 | equal | mixed | 15 | 35 | 525.8% | 45.7% | 514.2% |
| CONTRARIAN | 10 | equal | mixed | 16 | 35 | 540.5% | 45.7% | 527.7% |
| CONTRARIAN | 10 | equal | mixed | 17 | 35 | 643.3% | 51.4% | 628.8% |
| CONTRARIAN | 10 | equal | mixed | 18 | 35 | 946.4% | 48.6% | 930.0% |
| CONTRARIAN | 10 | equal | mixed | 19 | 35 | 891.5% | 51.4% | 874.4% |
| CONTRARIAN | 10 | equal | mixed | 20 | 35 | 888.7% | 45.7% | 871.3% |
| CONTRARIAN | 10 | equal | mixed | 21 | 35 | 933.5% | 51.4% | 913.8% |
| CONTRARIAN | 10 | equal | mixed | 22 | 35 | 1056.6% | 51.4% | 1035.5% |
| CONTRARIAN | 10 | equal | mixed | 23 | 35 | 1192.4% | 60.0% | 1169.9% |
| CONTRARIAN | 10 | equal | mixed | 24 | 35 | 1150.0% | 57.1% | 1126.7% |
| CONTRARIAN | 10 | equal | mixed | 25 | 35 | 1246.4% | 57.1% | 1222.4% |
| CONTRARIAN | 10 | equal | mixed | 26 | 35 | 1256.6% | 51.4% | 1231.0% |
| CONTRARIAN | 10 | equal | mixed | 27 | 35 | 1198.0% | 51.4% | 1172.4% |
| CONTRARIAN | 10 | equal | mixed | 28 | 35 | 1170.6% | 48.6% | 1142.9% |
| CONTRARIAN | 10 | equal | mixed | 29 | 35 | 1046.5% | 57.1% | 1017.8% |
| CONTRARIAN | 10 | equal | mixed | 30 | 35 | 1037.2% | 57.1% | 1008.6% |
| CONTRARIAN | 10 | equal | mixed | 31 | 35 | 991.7% | 57.1% | 961.5% |
| CONTRARIAN | 10 | equal | mixed | 32 | 35 | 985.2% | 54.3% | 953.7% |
| CONTRARIAN | 10 | equal | mixed | 33 | 34 | 980.3% | 50.0% | 949.2% |
| CONTRARIAN | 10 | equal | mixed | 34 | 34 | 999.0% | 47.1% | 966.1% |
| CONTRARIAN | 10 | equal | mixed | 35 | 34 | 1072.4% | 47.1% | 1038.6% |
| CONTRARIAN | 10 | equal | mixed | 36 | 34 | 1075.5% | 47.1% | 1040.0% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 1 | 2 | 0.2% | 50.0% | -0.4% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 2 | 2 | -2.1% | 0.0% | -4.9% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 3 | 2 | -1.2% | 50.0% | -3.7% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 4 | 2 | -0.1% | 0.0% | -6.9% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 5 | 2 | 0.2% | 50.0% | -8.5% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 6 | 2 | 0.5% | 50.0% | -7.6% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 7 | 2 | -3.1% | 0.0% | -14.7% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 8 | 2 | -3.4% | 0.0% | -11.2% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 9 | 2 | -0.6% | 50.0% | -14.2% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 10 | 2 | -2.1% | 50.0% | -18.2% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 11 | 2 | -1.6% | 50.0% | -19.3% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 12 | 2 | -0.8% | 50.0% | -20.9% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 13 | 2 | -0.8% | 50.0% | -19.1% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 14 | 2 | 0.8% | 50.0% | -19.7% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 15 | 2 | 3.0% | 50.0% | -19.4% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 16 | 2 | 2.6% | 50.0% | -18.5% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 17 | 2 | -0.1% | 50.0% | -23.2% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 18 | 2 | -0.2% | 50.0% | -25.2% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 19 | 2 | 0.6% | 50.0% | -22.1% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 20 | 2 | 3.5% | 50.0% | -20.1% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 21 | 2 | 6.2% | 50.0% | -18.4% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 22 | 2 | 3.1% | 50.0% | -21.4% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 23 | 2 | 4.6% | 50.0% | -22.5% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 24 | 2 | 2.8% | 50.0% | -22.7% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 25 | 2 | 4.2% | 50.0% | -18.9% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 26 | 2 | 3.3% | 50.0% | -23.7% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 27 | 2 | 0.8% | 50.0% | -21.1% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 28 | 2 | 1.3% | 50.0% | -20.6% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 29 | 2 | 3.2% | 50.0% | -22.8% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 30 | 2 | 3.7% | 50.0% | -20.3% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 31 | 2 | -2.1% | 50.0% | -25.4% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 32 | 2 | -11.6% | 0.0% | -27.4% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 33 | 2 | -11.7% | 0.0% | -24.7% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 34 | 2 | -10.1% | 0.0% | -31.6% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 35 | 2 | -5.9% | 50.0% | -27.8% |
| CONTRARIAN | 10 | inverse_vol | equity_global_sector | 36 | 2 | -8.8% | 50.0% | -29.6% |
| CONTRARIAN | 10 | inverse_vol | geographic | 1 | 10 | -2.1% | 40.0% | -3.2% |
| CONTRARIAN | 10 | inverse_vol | geographic | 2 | 10 | -0.3% | 50.0% | -1.5% |
| CONTRARIAN | 10 | inverse_vol | geographic | 3 | 10 | 0.1% | 50.0% | -2.3% |
| CONTRARIAN | 10 | inverse_vol | geographic | 4 | 10 | 0.9% | 60.0% | -4.0% |
| CONTRARIAN | 10 | inverse_vol | geographic | 5 | 10 | 0.8% | 60.0% | -3.8% |
| CONTRARIAN | 10 | inverse_vol | geographic | 6 | 10 | 4.0% | 70.0% | -1.4% |
| CONTRARIAN | 10 | inverse_vol | geographic | 7 | 10 | 4.1% | 70.0% | 1.2% |
| CONTRARIAN | 10 | inverse_vol | geographic | 8 | 10 | 0.4% | 40.0% | -2.8% |
| CONTRARIAN | 10 | inverse_vol | geographic | 9 | 10 | 0.9% | 50.0% | -1.5% |
| CONTRARIAN | 10 | inverse_vol | geographic | 10 | 10 | -4.3% | 30.0% | -5.6% |
| CONTRARIAN | 10 | inverse_vol | geographic | 11 | 10 | -7.5% | 30.0% | -10.5% |
| CONTRARIAN | 10 | inverse_vol | geographic | 12 | 10 | -5.0% | 40.0% | -11.7% |
| CONTRARIAN | 10 | inverse_vol | geographic | 13 | 10 | 0.3% | 40.0% | -6.6% |
| CONTRARIAN | 10 | inverse_vol | geographic | 14 | 10 | 2.1% | 40.0% | -7.0% |
| CONTRARIAN | 10 | inverse_vol | geographic | 15 | 10 | -3.1% | 20.0% | -12.8% |
| CONTRARIAN | 10 | inverse_vol | geographic | 16 | 10 | 0.4% | 40.0% | -12.1% |
| CONTRARIAN | 10 | inverse_vol | geographic | 17 | 10 | -0.3% | 40.0% | -14.1% |
| CONTRARIAN | 10 | inverse_vol | geographic | 18 | 10 | -0.1% | 50.0% | -17.8% |
| CONTRARIAN | 10 | inverse_vol | geographic | 19 | 10 | 2.1% | 60.0% | -19.7% |
| CONTRARIAN | 10 | inverse_vol | geographic | 20 | 10 | 6.4% | 60.0% | -18.4% |
| CONTRARIAN | 10 | inverse_vol | geographic | 21 | 10 | 9.2% | 60.0% | -18.5% |
| CONTRARIAN | 10 | inverse_vol | geographic | 22 | 10 | 10.5% | 80.0% | -19.7% |
| CONTRARIAN | 10 | inverse_vol | geographic | 23 | 10 | 11.6% | 90.0% | -21.1% |
| CONTRARIAN | 10 | inverse_vol | geographic | 24 | 10 | 15.2% | 90.0% | -20.7% |
| CONTRARIAN | 10 | inverse_vol | geographic | 25 | 10 | 18.1% | 90.0% | -20.9% |
| CONTRARIAN | 10 | inverse_vol | geographic | 26 | 10 | 19.7% | 100.0% | -21.0% |
| CONTRARIAN | 10 | inverse_vol | geographic | 27 | 10 | 19.2% | 100.0% | -22.7% |
| CONTRARIAN | 10 | inverse_vol | geographic | 28 | 10 | 24.6% | 100.0% | -19.5% |
| CONTRARIAN | 10 | inverse_vol | geographic | 29 | 10 | 26.4% | 100.0% | -17.9% |
| CONTRARIAN | 10 | inverse_vol | geographic | 30 | 10 | 28.9% | 100.0% | -16.8% |
| CONTRARIAN | 10 | inverse_vol | geographic | 31 | 10 | 28.9% | 100.0% | -16.5% |
| CONTRARIAN | 10 | inverse_vol | geographic | 32 | 10 | 28.8% | 100.0% | -16.7% |
| CONTRARIAN | 10 | inverse_vol | geographic | 33 | 10 | 28.3% | 100.0% | -14.7% |
| CONTRARIAN | 10 | inverse_vol | geographic | 34 | 10 | 31.4% | 100.0% | -10.3% |
| CONTRARIAN | 10 | inverse_vol | geographic | 35 | 10 | 29.3% | 100.0% | -9.5% |
| CONTRARIAN | 10 | inverse_vol | geographic | 36 | 10 | 27.3% | 100.0% | -10.2% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 1 | 133 | 287.6% | 49.6% | 286.8% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 2 | 132 | 1036.0% | 54.5% | 1033.9% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 3 | 131 | 930.5% | 48.1% | 927.3% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 4 | 130 | 1218.4% | 53.8% | 1214.2% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 5 | 129 | 1125.2% | 55.8% | 1119.8% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 6 | 128 | 786.3% | 52.3% | 779.9% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 7 | 127 | 1034.5% | 58.3% | 1026.6% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 8 | 126 | 1373.0% | 54.8% | 1364.0% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 9 | 125 | 1614.8% | 54.4% | 1604.8% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 10 | 124 | 1894.1% | 50.8% | 1882.7% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 11 | 123 | 3009.7% | 56.1% | 2997.4% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 12 | 122 | 2844.7% | 54.1% | 2831.4% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 13 | 121 | 1639.8% | 53.7% | 1625.6% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 14 | 120 | 1617.1% | 50.8% | 1602.3% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 15 | 119 | 1528.3% | 50.4% | 1512.1% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 16 | 118 | 1380.2% | 54.2% | 1363.6% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 17 | 117 | 1064.4% | 53.8% | 1046.9% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 18 | 116 | 1199.5% | 50.0% | 1181.5% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 19 | 115 | 1431.6% | 51.3% | 1412.4% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 20 | 114 | 1449.5% | 49.1% | 1429.5% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 21 | 113 | 1037.2% | 48.7% | 1016.6% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 22 | 112 | 948.7% | 49.1% | 927.8% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 23 | 111 | 688.7% | 50.5% | 666.8% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 24 | 110 | 625.5% | 52.7% | 602.9% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 25 | 109 | 697.1% | 50.5% | 673.6% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 26 | 108 | 779.0% | 50.0% | 755.2% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 27 | 107 | 799.1% | 51.4% | 774.0% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 28 | 106 | 817.2% | 51.9% | 791.1% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 29 | 105 | 767.9% | 52.4% | 741.0% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 30 | 104 | 704.1% | 51.9% | 676.0% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 31 | 103 | 582.5% | 52.4% | 553.3% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 32 | 102 | 656.5% | 51.0% | 625.6% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 33 | 101 | 628.8% | 50.5% | 596.9% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 34 | 100 | 614.7% | 52.0% | 581.6% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 35 | 99 | 593.8% | 48.5% | 559.5% |
| CONTRARIAN | 10 | inverse_vol | leveraged_short | 36 | 98 | 674.9% | 50.0% | 639.6% |
| CONTRARIAN | 10 | inverse_vol | mixed | 1 | 68 | 37.4% | 54.4% | 35.8% |
| CONTRARIAN | 10 | inverse_vol | mixed | 2 | 68 | 99.5% | 47.1% | 97.0% |
| CONTRARIAN | 10 | inverse_vol | mixed | 3 | 68 | 40.8% | 47.1% | 37.6% |
| CONTRARIAN | 10 | inverse_vol | mixed | 4 | 68 | 80.3% | 52.9% | 76.4% |
| CONTRARIAN | 10 | inverse_vol | mixed | 5 | 68 | 401.7% | 48.5% | 396.9% |
| CONTRARIAN | 10 | inverse_vol | mixed | 6 | 68 | 838.4% | 50.0% | 832.6% |
| CONTRARIAN | 10 | inverse_vol | mixed | 7 | 68 | 862.4% | 44.1% | 856.0% |
| CONTRARIAN | 10 | inverse_vol | mixed | 8 | 68 | 928.8% | 45.6% | 921.6% |
| CONTRARIAN | 10 | inverse_vol | mixed | 9 | 68 | 802.3% | 45.6% | 794.2% |
| CONTRARIAN | 10 | inverse_vol | mixed | 10 | 68 | 679.0% | 45.6% | 670.4% |
| CONTRARIAN | 10 | inverse_vol | mixed | 11 | 68 | 626.2% | 45.6% | 616.7% |
| CONTRARIAN | 10 | inverse_vol | mixed | 12 | 68 | 695.5% | 48.5% | 685.4% |
| CONTRARIAN | 10 | inverse_vol | mixed | 13 | 68 | 611.1% | 50.0% | 599.8% |
| CONTRARIAN | 10 | inverse_vol | mixed | 14 | 68 | 585.0% | 50.0% | 572.3% |
| CONTRARIAN | 10 | inverse_vol | mixed | 15 | 68 | 613.3% | 55.9% | 600.4% |
| CONTRARIAN | 10 | inverse_vol | mixed | 16 | 68 | 674.1% | 52.9% | 659.3% |
| CONTRARIAN | 10 | inverse_vol | mixed | 17 | 68 | 748.1% | 52.9% | 732.0% |
| CONTRARIAN | 10 | inverse_vol | mixed | 18 | 68 | 773.5% | 50.0% | 756.1% |
| CONTRARIAN | 10 | inverse_vol | mixed | 19 | 68 | 792.5% | 54.4% | 774.6% |
| CONTRARIAN | 10 | inverse_vol | mixed | 20 | 68 | 814.9% | 52.9% | 796.2% |
| CONTRARIAN | 10 | inverse_vol | mixed | 21 | 68 | 813.4% | 51.5% | 793.5% |
| CONTRARIAN | 10 | inverse_vol | mixed | 22 | 68 | 838.2% | 54.4% | 816.6% |
| CONTRARIAN | 10 | inverse_vol | mixed | 23 | 68 | 895.7% | 54.4% | 873.6% |
| CONTRARIAN | 10 | inverse_vol | mixed | 24 | 68 | 947.2% | 55.9% | 924.1% |
| CONTRARIAN | 10 | inverse_vol | mixed | 25 | 68 | 1003.2% | 52.9% | 979.4% |
| CONTRARIAN | 10 | inverse_vol | mixed | 26 | 68 | 1055.9% | 55.9% | 1030.6% |
| CONTRARIAN | 10 | inverse_vol | mixed | 27 | 68 | 1016.3% | 55.9% | 990.8% |
| CONTRARIAN | 10 | inverse_vol | mixed | 28 | 68 | 879.4% | 57.4% | 853.2% |
| CONTRARIAN | 10 | inverse_vol | mixed | 29 | 68 | 890.5% | 58.8% | 863.2% |
| CONTRARIAN | 10 | inverse_vol | mixed | 30 | 68 | 894.2% | 57.4% | 866.6% |
| CONTRARIAN | 10 | inverse_vol | mixed | 31 | 68 | 964.3% | 58.8% | 935.6% |
| CONTRARIAN | 10 | inverse_vol | mixed | 32 | 68 | 963.0% | 60.3% | 933.6% |
| CONTRARIAN | 10 | inverse_vol | mixed | 33 | 68 | 933.5% | 61.8% | 902.5% |
| CONTRARIAN | 10 | inverse_vol | mixed | 34 | 68 | 933.2% | 63.2% | 901.3% |
| CONTRARIAN | 10 | inverse_vol | mixed | 35 | 68 | 951.6% | 58.8% | 918.3% |
| CONTRARIAN | 10 | inverse_vol | mixed | 36 | 68 | 978.0% | 60.3% | 943.3% |
| CONTRARIAN | 15 | equal | commodity | 1 | 1 | -3.0% | 0.0% | -8.5% |
| CONTRARIAN | 15 | equal | commodity | 2 | 1 | -4.6% | 0.0% | -14.3% |
| CONTRARIAN | 15 | equal | commodity | 3 | 1 | -13.6% | 0.0% | -25.0% |
| CONTRARIAN | 15 | equal | commodity | 4 | 1 | -16.9% | 0.0% | -30.6% |
| CONTRARIAN | 15 | equal | commodity | 5 | 1 | -14.6% | 0.0% | -23.0% |
| CONTRARIAN | 15 | equal | commodity | 6 | 1 | -8.7% | 0.0% | -22.8% |
| CONTRARIAN | 15 | equal | commodity | 7 | 1 | -10.7% | 0.0% | -25.4% |
| CONTRARIAN | 15 | equal | commodity | 8 | 1 | -8.4% | 0.0% | -24.5% |
| CONTRARIAN | 15 | equal | commodity | 9 | 1 | -8.8% | 0.0% | -27.3% |
| CONTRARIAN | 15 | equal | commodity | 10 | 1 | -5.9% | 0.0% | -26.5% |
| CONTRARIAN | 15 | equal | commodity | 11 | 1 | -4.5% | 0.0% | -23.4% |
| CONTRARIAN | 15 | equal | commodity | 12 | 1 | -4.3% | 0.0% | -26.2% |
| CONTRARIAN | 15 | equal | commodity | 13 | 1 | -13.8% | 0.0% | -31.6% |
| CONTRARIAN | 15 | equal | commodity | 14 | 1 | -18.6% | 0.0% | -37.9% |
| CONTRARIAN | 15 | equal | commodity | 15 | 1 | -17.1% | 0.0% | -38.0% |
| CONTRARIAN | 15 | equal | commodity | 16 | 1 | -14.5% | 0.0% | -32.6% |
| CONTRARIAN | 15 | equal | commodity | 17 | 1 | -5.5% | 0.0% | -22.0% |
| CONTRARIAN | 15 | equal | commodity | 18 | 1 | -10.0% | 0.0% | -33.0% |
| CONTRARIAN | 15 | equal | commodity | 19 | 1 | -11.5% | 0.0% | -32.7% |
| CONTRARIAN | 15 | equal | commodity | 20 | 1 | -12.3% | 0.0% | -36.9% |
| CONTRARIAN | 15 | equal | commodity | 21 | 1 | -12.6% | 0.0% | -37.2% |
| CONTRARIAN | 15 | equal | commodity | 22 | 1 | -17.4% | 0.0% | -38.8% |
| CONTRARIAN | 15 | equal | commodity | 23 | 1 | -23.9% | 0.0% | -46.3% |
| CONTRARIAN | 15 | equal | commodity | 24 | 1 | -24.8% | 0.0% | -38.8% |
| CONTRARIAN | 15 | equal | commodity | 25 | 1 | -25.1% | 0.0% | -35.3% |
| CONTRARIAN | 15 | equal | commodity | 26 | 1 | -21.8% | 0.0% | -40.4% |
| CONTRARIAN | 15 | equal | commodity | 27 | 1 | -26.6% | 0.0% | -44.6% |
| CONTRARIAN | 15 | equal | commodity | 28 | 1 | -28.0% | 0.0% | -43.5% |
| CONTRARIAN | 15 | equal | commodity | 29 | 1 | -25.5% | 0.0% | -34.9% |
| CONTRARIAN | 15 | equal | commodity | 30 | 1 | -18.1% | 0.0% | -26.1% |
| CONTRARIAN | 15 | equal | commodity | 31 | 1 | -19.6% | 0.0% | -35.5% |
| CONTRARIAN | 15 | equal | commodity | 32 | 1 | -12.1% | 0.0% | -29.7% |
| CONTRARIAN | 15 | equal | commodity | 33 | 1 | -18.6% | 0.0% | -36.6% |
| CONTRARIAN | 15 | equal | commodity | 34 | 1 | -8.5% | 0.0% | -26.4% |
| CONTRARIAN | 15 | equal | commodity | 35 | 1 | -3.7% | 0.0% | -26.0% |
| CONTRARIAN | 15 | equal | commodity | 36 | 1 | -9.3% | 0.0% | -32.0% |
| CONTRARIAN | 15 | equal | geographic | 1 | 2 | -4.0% | 50.0% | -4.6% |
| CONTRARIAN | 15 | equal | geographic | 2 | 2 | -3.6% | 50.0% | -3.7% |
| CONTRARIAN | 15 | equal | geographic | 3 | 2 | -2.0% | 0.0% | -4.3% |
| CONTRARIAN | 15 | equal | geographic | 4 | 2 | 4.4% | 100.0% | 0.2% |
| CONTRARIAN | 15 | equal | geographic | 5 | 2 | 4.4% | 100.0% | -1.4% |
| CONTRARIAN | 15 | equal | geographic | 6 | 2 | 10.6% | 100.0% | 3.6% |
| CONTRARIAN | 15 | equal | geographic | 7 | 2 | 13.1% | 100.0% | 2.2% |
| CONTRARIAN | 15 | equal | geographic | 8 | 2 | 14.6% | 100.0% | 4.4% |
| CONTRARIAN | 15 | equal | geographic | 9 | 2 | 10.0% | 50.0% | 3.5% |
| CONTRARIAN | 15 | equal | geographic | 10 | 2 | -0.9% | 50.0% | 0.8% |
| CONTRARIAN | 15 | equal | geographic | 11 | 2 | -0.7% | 50.0% | -4.1% |
| CONTRARIAN | 15 | equal | geographic | 12 | 2 | 2.5% | 50.0% | -4.5% |
| CONTRARIAN | 15 | equal | geographic | 13 | 2 | 5.5% | 50.0% | -4.6% |
| CONTRARIAN | 15 | equal | geographic | 14 | 2 | 8.2% | 50.0% | -6.3% |
| CONTRARIAN | 15 | equal | geographic | 15 | 2 | 8.7% | 50.0% | -10.0% |
| CONTRARIAN | 15 | equal | geographic | 16 | 2 | 6.5% | 50.0% | -11.3% |
| CONTRARIAN | 15 | equal | geographic | 17 | 2 | 1.7% | 50.0% | -16.1% |
| CONTRARIAN | 15 | equal | geographic | 18 | 2 | 5.8% | 50.0% | -19.3% |
| CONTRARIAN | 15 | equal | geographic | 19 | 2 | 8.3% | 50.0% | -21.4% |
| CONTRARIAN | 15 | equal | geographic | 20 | 2 | 9.8% | 50.0% | -20.0% |
| CONTRARIAN | 15 | equal | geographic | 21 | 2 | 14.2% | 50.0% | -18.2% |
| CONTRARIAN | 15 | equal | geographic | 22 | 2 | 17.3% | 100.0% | -18.5% |
| CONTRARIAN | 15 | equal | geographic | 23 | 2 | 15.7% | 100.0% | -24.4% |
| CONTRARIAN | 15 | equal | geographic | 24 | 2 | 20.4% | 100.0% | -21.7% |
| CONTRARIAN | 15 | equal | geographic | 25 | 2 | 24.8% | 100.0% | -22.2% |
| CONTRARIAN | 15 | equal | geographic | 26 | 2 | 22.2% | 100.0% | -22.2% |
| CONTRARIAN | 15 | equal | geographic | 27 | 2 | 20.3% | 100.0% | -24.8% |
| CONTRARIAN | 15 | equal | geographic | 28 | 2 | 24.5% | 100.0% | -17.6% |
| CONTRARIAN | 15 | equal | geographic | 29 | 2 | 24.7% | 100.0% | -21.7% |
| CONTRARIAN | 15 | equal | geographic | 30 | 2 | 18.0% | 100.0% | -26.2% |
| CONTRARIAN | 15 | equal | geographic | 31 | 2 | 23.8% | 100.0% | -25.4% |
| CONTRARIAN | 15 | equal | geographic | 32 | 2 | 19.6% | 100.0% | -26.5% |
| CONTRARIAN | 15 | equal | geographic | 33 | 2 | 22.6% | 100.0% | -21.6% |
| CONTRARIAN | 15 | equal | geographic | 34 | 2 | 26.4% | 100.0% | -14.0% |
| CONTRARIAN | 15 | equal | geographic | 35 | 2 | 24.5% | 100.0% | -10.8% |
| CONTRARIAN | 15 | equal | geographic | 36 | 2 | 21.4% | 100.0% | -9.5% |
| CONTRARIAN | 15 | equal | leveraged_short | 1 | 150 | 503.3% | 43.3% | 502.2% |
| CONTRARIAN | 15 | equal | leveraged_short | 2 | 149 | 1043.7% | 49.0% | 1041.9% |
| CONTRARIAN | 15 | equal | leveraged_short | 3 | 148 | 1020.3% | 50.7% | 1017.3% |
| CONTRARIAN | 15 | equal | leveraged_short | 4 | 147 | 1376.2% | 52.4% | 1372.1% |
| CONTRARIAN | 15 | equal | leveraged_short | 5 | 146 | 1275.9% | 52.7% | 1270.7% |
| CONTRARIAN | 15 | equal | leveraged_short | 6 | 145 | 1057.3% | 53.1% | 1051.0% |
| CONTRARIAN | 15 | equal | leveraged_short | 7 | 144 | 1172.1% | 47.9% | 1164.6% |
| CONTRARIAN | 15 | equal | leveraged_short | 8 | 143 | 1573.5% | 49.7% | 1564.9% |
| CONTRARIAN | 15 | equal | leveraged_short | 9 | 142 | 1580.0% | 49.3% | 1570.3% |
| CONTRARIAN | 15 | equal | leveraged_short | 10 | 141 | 2081.0% | 48.2% | 2070.1% |
| CONTRARIAN | 15 | equal | leveraged_short | 11 | 140 | 3525.9% | 48.6% | 3514.1% |
| CONTRARIAN | 15 | equal | leveraged_short | 12 | 139 | 3252.6% | 50.4% | 3239.8% |
| CONTRARIAN | 15 | equal | leveraged_short | 13 | 138 | 2041.5% | 50.0% | 2027.7% |
| CONTRARIAN | 15 | equal | leveraged_short | 14 | 137 | 1931.2% | 48.9% | 1916.4% |
| CONTRARIAN | 15 | equal | leveraged_short | 15 | 136 | 2098.3% | 47.1% | 2082.6% |
| CONTRARIAN | 15 | equal | leveraged_short | 16 | 135 | 1645.4% | 44.4% | 1628.7% |
| CONTRARIAN | 15 | equal | leveraged_short | 17 | 134 | 1133.9% | 47.0% | 1116.3% |
| CONTRARIAN | 15 | equal | leveraged_short | 18 | 133 | 1342.1% | 49.6% | 1323.8% |
| CONTRARIAN | 15 | equal | leveraged_short | 19 | 132 | 1787.0% | 49.2% | 1767.7% |
| CONTRARIAN | 15 | equal | leveraged_short | 20 | 131 | 1702.1% | 46.6% | 1681.7% |
| CONTRARIAN | 15 | equal | leveraged_short | 21 | 130 | 1281.3% | 46.2% | 1260.3% |
| CONTRARIAN | 15 | equal | leveraged_short | 22 | 129 | 1134.5% | 45.7% | 1112.7% |
| CONTRARIAN | 15 | equal | leveraged_short | 23 | 128 | 917.4% | 44.5% | 894.7% |
| CONTRARIAN | 15 | equal | leveraged_short | 24 | 127 | 909.3% | 45.7% | 885.4% |
| CONTRARIAN | 15 | equal | leveraged_short | 25 | 126 | 956.6% | 46.8% | 932.0% |
| CONTRARIAN | 15 | equal | leveraged_short | 26 | 125 | 983.6% | 47.2% | 958.4% |
| CONTRARIAN | 15 | equal | leveraged_short | 27 | 124 | 952.7% | 48.4% | 926.3% |
| CONTRARIAN | 15 | equal | leveraged_short | 28 | 123 | 939.6% | 49.6% | 912.4% |
| CONTRARIAN | 15 | equal | leveraged_short | 29 | 122 | 910.2% | 51.6% | 882.2% |
| CONTRARIAN | 15 | equal | leveraged_short | 30 | 121 | 806.4% | 49.6% | 777.1% |
| CONTRARIAN | 15 | equal | leveraged_short | 31 | 120 | 680.1% | 48.3% | 649.9% |
| CONTRARIAN | 15 | equal | leveraged_short | 32 | 119 | 659.6% | 51.3% | 628.1% |
| CONTRARIAN | 15 | equal | leveraged_short | 33 | 119 | 643.9% | 50.4% | 611.3% |
| CONTRARIAN | 15 | equal | leveraged_short | 34 | 118 | 654.7% | 50.8% | 621.3% |
| CONTRARIAN | 15 | equal | leveraged_short | 35 | 117 | 651.6% | 48.7% | 616.7% |
| CONTRARIAN | 15 | equal | leveraged_short | 36 | 116 | 680.2% | 52.6% | 644.6% |
| CONTRARIAN | 15 | equal | mixed | 1 | 60 | 248.0% | 65.0% | 247.0% |
| CONTRARIAN | 15 | equal | mixed | 2 | 60 | 281.8% | 55.0% | 279.0% |
| CONTRARIAN | 15 | equal | mixed | 3 | 60 | 296.7% | 58.3% | 293.2% |
| CONTRARIAN | 15 | equal | mixed | 4 | 60 | 323.5% | 53.3% | 319.2% |
| CONTRARIAN | 15 | equal | mixed | 5 | 60 | 303.8% | 55.0% | 298.7% |
| CONTRARIAN | 15 | equal | mixed | 6 | 60 | 478.7% | 48.3% | 472.9% |
| CONTRARIAN | 15 | equal | mixed | 7 | 60 | 623.2% | 48.3% | 617.1% |
| CONTRARIAN | 15 | equal | mixed | 8 | 60 | 667.6% | 58.3% | 660.9% |
| CONTRARIAN | 15 | equal | mixed | 9 | 60 | 732.1% | 55.0% | 724.5% |
| CONTRARIAN | 15 | equal | mixed | 10 | 60 | 716.7% | 58.3% | 708.6% |
| CONTRARIAN | 15 | equal | mixed | 11 | 60 | 704.3% | 55.0% | 695.4% |
| CONTRARIAN | 15 | equal | mixed | 12 | 60 | 645.6% | 53.3% | 635.7% |
| CONTRARIAN | 15 | equal | mixed | 13 | 60 | 639.2% | 55.0% | 628.2% |
| CONTRARIAN | 15 | equal | mixed | 14 | 60 | 647.6% | 55.0% | 636.0% |
| CONTRARIAN | 15 | equal | mixed | 15 | 60 | 613.7% | 51.7% | 601.4% |
| CONTRARIAN | 15 | equal | mixed | 16 | 60 | 645.6% | 46.7% | 632.0% |
| CONTRARIAN | 15 | equal | mixed | 17 | 60 | 698.4% | 51.7% | 683.2% |
| CONTRARIAN | 15 | equal | mixed | 18 | 60 | 813.8% | 51.7% | 797.2% |
| CONTRARIAN | 15 | equal | mixed | 19 | 60 | 791.5% | 55.0% | 774.0% |
| CONTRARIAN | 15 | equal | mixed | 20 | 60 | 805.3% | 53.3% | 787.3% |
| CONTRARIAN | 15 | equal | mixed | 21 | 60 | 839.5% | 53.3% | 819.9% |
| CONTRARIAN | 15 | equal | mixed | 22 | 60 | 874.2% | 58.3% | 853.2% |
| CONTRARIAN | 15 | equal | mixed | 23 | 60 | 934.6% | 58.3% | 912.9% |
| CONTRARIAN | 15 | equal | mixed | 24 | 60 | 871.4% | 65.0% | 849.3% |
| CONTRARIAN | 15 | equal | mixed | 25 | 60 | 862.8% | 61.7% | 839.3% |
| CONTRARIAN | 15 | equal | mixed | 26 | 60 | 881.3% | 60.0% | 856.3% |
| CONTRARIAN | 15 | equal | mixed | 27 | 60 | 864.8% | 58.3% | 839.5% |
| CONTRARIAN | 15 | equal | mixed | 28 | 60 | 852.6% | 61.7% | 826.1% |
| CONTRARIAN | 15 | equal | mixed | 29 | 60 | 796.4% | 60.0% | 768.9% |
| CONTRARIAN | 15 | equal | mixed | 30 | 60 | 745.4% | 61.7% | 717.7% |
| CONTRARIAN | 15 | equal | mixed | 31 | 60 | 775.9% | 70.0% | 747.2% |
| CONTRARIAN | 15 | equal | mixed | 32 | 60 | 834.3% | 68.3% | 804.6% |
| CONTRARIAN | 15 | equal | mixed | 33 | 59 | 833.5% | 67.8% | 803.0% |
| CONTRARIAN | 15 | equal | mixed | 34 | 59 | 824.1% | 66.1% | 791.9% |
| CONTRARIAN | 15 | equal | mixed | 35 | 59 | 846.2% | 64.4% | 813.6% |
| CONTRARIAN | 15 | equal | mixed | 36 | 59 | 880.8% | 62.7% | 846.5% |
| CONTRARIAN | 15 | inverse_vol | bond | 1 | 1 | -1.5% | 0.0% | 0.2% |
| CONTRARIAN | 15 | inverse_vol | bond | 2 | 1 | -1.9% | 0.0% | 2.1% |
| CONTRARIAN | 15 | inverse_vol | bond | 3 | 1 | -0.5% | 0.0% | 10.6% |
| CONTRARIAN | 15 | inverse_vol | bond | 4 | 1 | -0.1% | 0.0% | 20.2% |
| CONTRARIAN | 15 | inverse_vol | bond | 5 | 1 | -1.4% | 0.0% | 9.9% |
| CONTRARIAN | 15 | inverse_vol | bond | 6 | 1 | -4.4% | 0.0% | 8.0% |
| CONTRARIAN | 15 | inverse_vol | bond | 7 | 1 | -1.4% | 0.0% | 11.8% |
| CONTRARIAN | 15 | inverse_vol | bond | 8 | 1 | -0.0% | 0.0% | 8.4% |
| CONTRARIAN | 15 | inverse_vol | bond | 9 | 1 | 1.6% | 100.0% | 5.5% |
| CONTRARIAN | 15 | inverse_vol | bond | 10 | 1 | 2.1% | 100.0% | 4.9% |
| CONTRARIAN | 15 | inverse_vol | bond | 11 | 1 | 1.5% | 100.0% | 5.4% |
| CONTRARIAN | 15 | inverse_vol | bond | 12 | 1 | 3.4% | 100.0% | 16.2% |
| CONTRARIAN | 15 | inverse_vol | bond | 13 | 1 | 2.5% | 100.0% | 10.9% |
| CONTRARIAN | 15 | inverse_vol | bond | 14 | 1 | 3.5% | 100.0% | 11.2% |
| CONTRARIAN | 15 | inverse_vol | bond | 15 | 1 | 4.3% | 100.0% | 9.4% |
| CONTRARIAN | 15 | inverse_vol | bond | 16 | 1 | 5.3% | 100.0% | 7.9% |
| CONTRARIAN | 15 | inverse_vol | bond | 17 | 1 | 6.5% | 100.0% | 9.6% |
| CONTRARIAN | 15 | inverse_vol | bond | 18 | 1 | 7.9% | 100.0% | 9.4% |
| CONTRARIAN | 15 | inverse_vol | bond | 19 | 1 | 8.1% | 100.0% | 6.7% |
| CONTRARIAN | 15 | inverse_vol | bond | 20 | 1 | 1004.9% | 100.0% | 999.7% |
| CONTRARIAN | 15 | inverse_vol | bond | 21 | 1 | 1081.3% | 100.0% | 1076.3% |
| CONTRARIAN | 15 | inverse_vol | bond | 22 | 1 | 1282.0% | 100.0% | 1275.0% |
| CONTRARIAN | 15 | inverse_vol | bond | 23 | 1 | 1321.2% | 100.0% | 1311.1% |
| CONTRARIAN | 15 | inverse_vol | bond | 24 | 1 | 1216.5% | 100.0% | 1206.9% |
| CONTRARIAN | 15 | inverse_vol | bond | 25 | 1 | 1058.0% | 100.0% | 1051.3% |
| CONTRARIAN | 15 | inverse_vol | bond | 26 | 1 | 1007.1% | 100.0% | 995.5% |
| CONTRARIAN | 15 | inverse_vol | bond | 27 | 1 | 1116.9% | 100.0% | 1107.9% |
| CONTRARIAN | 15 | inverse_vol | bond | 28 | 1 | 967.7% | 100.0% | 952.5% |
| CONTRARIAN | 15 | inverse_vol | bond | 29 | 1 | 942.3% | 100.0% | 922.7% |
| CONTRARIAN | 15 | inverse_vol | bond | 30 | 1 | 1007.4% | 100.0% | 985.8% |
| CONTRARIAN | 15 | inverse_vol | bond | 31 | 1 | 1116.2% | 100.0% | 1092.1% |
| CONTRARIAN | 15 | inverse_vol | bond | 32 | 1 | 1240.9% | 100.0% | 1222.6% |
| CONTRARIAN | 15 | inverse_vol | bond | 33 | 1 | 1241.4% | 100.0% | 1217.0% |
| CONTRARIAN | 15 | inverse_vol | bond | 34 | 1 | 1187.7% | 100.0% | 1162.5% |
| CONTRARIAN | 15 | inverse_vol | bond | 35 | 1 | 1284.3% | 100.0% | 1257.6% |
| CONTRARIAN | 15 | inverse_vol | bond | 36 | 1 | 1230.8% | 100.0% | 1201.6% |
| CONTRARIAN | 15 | inverse_vol | commodity | 1 | 1 | -5.1% | 0.0% | -10.7% |
| CONTRARIAN | 15 | inverse_vol | commodity | 2 | 1 | -6.1% | 0.0% | -15.8% |
| CONTRARIAN | 15 | inverse_vol | commodity | 3 | 1 | -14.2% | 0.0% | -25.6% |
| CONTRARIAN | 15 | inverse_vol | commodity | 4 | 1 | -17.6% | 0.0% | -31.3% |
| CONTRARIAN | 15 | inverse_vol | commodity | 5 | 1 | -15.4% | 0.0% | -23.8% |
| CONTRARIAN | 15 | inverse_vol | commodity | 6 | 1 | -9.5% | 0.0% | -23.6% |
| CONTRARIAN | 15 | inverse_vol | commodity | 7 | 1 | -12.5% | 0.0% | -27.2% |
| CONTRARIAN | 15 | inverse_vol | commodity | 8 | 1 | -11.8% | 0.0% | -27.9% |
| CONTRARIAN | 15 | inverse_vol | commodity | 9 | 1 | -12.9% | 0.0% | -31.3% |
| CONTRARIAN | 15 | inverse_vol | commodity | 10 | 1 | -8.2% | 0.0% | -28.8% |
| CONTRARIAN | 15 | inverse_vol | commodity | 11 | 1 | -8.4% | 0.0% | -27.2% |
| CONTRARIAN | 15 | inverse_vol | commodity | 12 | 1 | -7.9% | 0.0% | -29.8% |
| CONTRARIAN | 15 | inverse_vol | commodity | 13 | 1 | -15.7% | 0.0% | -33.5% |
| CONTRARIAN | 15 | inverse_vol | commodity | 14 | 1 | -20.1% | 0.0% | -39.3% |
| CONTRARIAN | 15 | inverse_vol | commodity | 15 | 1 | -19.0% | 0.0% | -39.9% |
| CONTRARIAN | 15 | inverse_vol | commodity | 16 | 1 | -16.3% | 0.0% | -34.4% |
| CONTRARIAN | 15 | inverse_vol | commodity | 17 | 1 | -7.4% | 0.0% | -23.9% |
| CONTRARIAN | 15 | inverse_vol | commodity | 18 | 1 | -11.4% | 0.0% | -34.3% |
| CONTRARIAN | 15 | inverse_vol | commodity | 19 | 1 | -11.8% | 0.0% | -33.0% |
| CONTRARIAN | 15 | inverse_vol | commodity | 20 | 1 | -14.2% | 0.0% | -38.8% |
| CONTRARIAN | 15 | inverse_vol | commodity | 21 | 1 | -13.0% | 0.0% | -37.6% |
| CONTRARIAN | 15 | inverse_vol | commodity | 22 | 1 | -17.3% | 0.0% | -38.7% |
| CONTRARIAN | 15 | inverse_vol | commodity | 23 | 1 | -23.0% | 0.0% | -45.4% |
| CONTRARIAN | 15 | inverse_vol | commodity | 24 | 1 | -23.2% | 0.0% | -37.2% |
| CONTRARIAN | 15 | inverse_vol | commodity | 25 | 1 | -23.7% | 0.0% | -33.8% |
| CONTRARIAN | 15 | inverse_vol | commodity | 26 | 1 | -20.2% | 0.0% | -38.8% |
| CONTRARIAN | 15 | inverse_vol | commodity | 27 | 1 | -25.1% | 0.0% | -43.0% |
| CONTRARIAN | 15 | inverse_vol | commodity | 28 | 1 | -26.7% | 0.0% | -42.2% |
| CONTRARIAN | 15 | inverse_vol | commodity | 29 | 1 | -23.6% | 0.0% | -32.9% |
| CONTRARIAN | 15 | inverse_vol | commodity | 30 | 1 | -16.2% | 0.0% | -24.2% |
| CONTRARIAN | 15 | inverse_vol | commodity | 31 | 1 | -17.8% | 0.0% | -33.8% |
| CONTRARIAN | 15 | inverse_vol | commodity | 32 | 1 | -11.1% | 0.0% | -28.6% |
| CONTRARIAN | 15 | inverse_vol | commodity | 33 | 1 | -17.0% | 0.0% | -34.9% |
| CONTRARIAN | 15 | inverse_vol | commodity | 34 | 1 | -7.4% | 0.0% | -25.3% |
| CONTRARIAN | 15 | inverse_vol | commodity | 35 | 1 | -3.1% | 0.0% | -25.4% |
| CONTRARIAN | 15 | inverse_vol | commodity | 36 | 1 | -8.4% | 0.0% | -31.1% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 1 | 1 | -3.6% | 0.0% | -4.9% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 2 | 1 | -0.8% | 0.0% | 0.2% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 3 | 1 | -2.9% | 0.0% | -0.6% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 4 | 1 | -7.0% | 0.0% | -10.1% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 5 | 1 | -7.3% | 0.0% | -8.8% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 6 | 1 | -8.2% | 0.0% | -12.7% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 7 | 1 | -8.5% | 0.0% | -13.0% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 8 | 1 | -7.0% | 0.0% | -8.8% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 9 | 1 | -8.9% | 0.0% | -11.5% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 10 | 1 | -4.6% | 0.0% | -0.2% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 11 | 1 | -1.5% | 0.0% | 6.1% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 12 | 1 | -7.7% | 0.0% | -7.1% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 13 | 1 | -7.3% | 0.0% | -6.2% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 14 | 1 | -5.7% | 0.0% | -2.5% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 15 | 1 | -1.8% | 0.0% | 6.5% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 16 | 1 | 0.7% | 100.0% | 10.2% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 17 | 1 | -6.1% | 0.0% | -3.3% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 18 | 1 | -7.4% | 0.0% | -5.9% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 19 | 1 | -8.2% | 0.0% | -7.0% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 20 | 1 | -7.4% | 0.0% | -6.2% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 21 | 1 | -11.6% | 0.0% | -14.1% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 22 | 1 | -12.4% | 0.0% | -15.2% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 23 | 1 | -12.9% | 0.0% | -16.8% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 24 | 1 | -13.2% | 0.0% | -15.1% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 25 | 1 | -13.2% | 0.0% | -16.1% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 26 | 1 | -17.0% | 0.0% | -21.9% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 27 | 1 | -17.3% | 0.0% | -25.3% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 28 | 1 | -18.1% | 0.0% | -28.8% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 29 | 1 | -20.7% | 0.0% | -32.9% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 30 | 1 | -22.2% | 0.0% | -36.2% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 31 | 1 | -23.5% | 0.0% | -40.0% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 32 | 1 | -23.6% | 0.0% | -41.0% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 33 | 1 | -24.6% | 0.0% | -45.2% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 34 | 1 | -25.1% | 0.0% | -46.2% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 35 | 1 | -26.9% | 0.0% | -50.3% |
| CONTRARIAN | 15 | inverse_vol | equity_global_sector | 36 | 1 | -27.9% | 0.0% | -54.0% |
| CONTRARIAN | 15 | inverse_vol | geographic | 1 | 7 | -1.2% | 28.6% | -2.5% |
| CONTRARIAN | 15 | inverse_vol | geographic | 2 | 7 | 0.4% | 42.9% | -0.8% |
| CONTRARIAN | 15 | inverse_vol | geographic | 3 | 7 | 0.2% | 57.1% | -1.2% |
| CONTRARIAN | 15 | inverse_vol | geographic | 4 | 7 | 1.3% | 57.1% | -3.3% |
| CONTRARIAN | 15 | inverse_vol | geographic | 5 | 7 | 2.4% | 57.1% | -2.4% |
| CONTRARIAN | 15 | inverse_vol | geographic | 6 | 7 | 5.5% | 85.7% | -0.9% |
| CONTRARIAN | 15 | inverse_vol | geographic | 7 | 7 | 4.1% | 57.1% | 0.5% |
| CONTRARIAN | 15 | inverse_vol | geographic | 8 | 7 | 0.1% | 42.9% | -2.2% |
| CONTRARIAN | 15 | inverse_vol | geographic | 9 | 7 | -1.0% | 42.9% | -0.8% |
| CONTRARIAN | 15 | inverse_vol | geographic | 10 | 7 | -7.4% | 28.6% | -5.0% |
| CONTRARIAN | 15 | inverse_vol | geographic | 11 | 7 | -10.4% | 28.6% | -9.7% |
| CONTRARIAN | 15 | inverse_vol | geographic | 12 | 7 | -8.2% | 28.6% | -11.1% |
| CONTRARIAN | 15 | inverse_vol | geographic | 13 | 7 | -4.2% | 42.9% | -6.9% |
| CONTRARIAN | 15 | inverse_vol | geographic | 14 | 7 | -3.1% | 28.6% | -9.7% |
| CONTRARIAN | 15 | inverse_vol | geographic | 15 | 7 | -5.9% | 28.6% | -13.4% |
| CONTRARIAN | 15 | inverse_vol | geographic | 16 | 7 | -4.1% | 28.6% | -12.9% |
| CONTRARIAN | 15 | inverse_vol | geographic | 17 | 7 | -5.8% | 28.6% | -16.0% |
| CONTRARIAN | 15 | inverse_vol | geographic | 18 | 7 | -5.1% | 42.9% | -20.0% |
| CONTRARIAN | 15 | inverse_vol | geographic | 19 | 7 | -5.9% | 42.9% | -21.5% |
| CONTRARIAN | 15 | inverse_vol | geographic | 20 | 7 | -3.1% | 28.6% | -20.9% |
| CONTRARIAN | 15 | inverse_vol | geographic | 21 | 7 | 1.8% | 57.1% | -20.3% |
| CONTRARIAN | 15 | inverse_vol | geographic | 22 | 7 | 3.8% | 71.4% | -21.5% |
| CONTRARIAN | 15 | inverse_vol | geographic | 23 | 7 | 2.5% | 71.4% | -23.8% |
| CONTRARIAN | 15 | inverse_vol | geographic | 24 | 7 | 4.1% | 71.4% | -24.1% |
| CONTRARIAN | 15 | inverse_vol | geographic | 25 | 7 | 6.8% | 71.4% | -25.8% |
| CONTRARIAN | 15 | inverse_vol | geographic | 26 | 7 | 7.7% | 71.4% | -26.8% |
| CONTRARIAN | 15 | inverse_vol | geographic | 27 | 7 | 8.9% | 71.4% | -27.8% |
| CONTRARIAN | 15 | inverse_vol | geographic | 28 | 7 | 12.7% | 85.7% | -24.8% |
| CONTRARIAN | 15 | inverse_vol | geographic | 29 | 7 | 16.0% | 85.7% | -23.5% |
| CONTRARIAN | 15 | inverse_vol | geographic | 30 | 7 | 18.9% | 85.7% | -22.5% |
| CONTRARIAN | 15 | inverse_vol | geographic | 31 | 7 | 19.0% | 85.7% | -21.3% |
| CONTRARIAN | 15 | inverse_vol | geographic | 32 | 7 | 18.2% | 85.7% | -22.0% |
| CONTRARIAN | 15 | inverse_vol | geographic | 33 | 7 | 18.8% | 85.7% | -20.4% |
| CONTRARIAN | 15 | inverse_vol | geographic | 34 | 7 | 23.3% | 85.7% | -16.0% |
| CONTRARIAN | 15 | inverse_vol | geographic | 35 | 7 | 21.2% | 85.7% | -13.6% |
| CONTRARIAN | 15 | inverse_vol | geographic | 36 | 7 | 19.3% | 85.7% | -17.3% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 1 | 112 | 274.6% | 42.0% | 273.4% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 2 | 111 | 786.3% | 51.4% | 784.1% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 3 | 110 | 712.7% | 47.3% | 709.3% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 4 | 109 | 895.3% | 48.6% | 890.8% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 5 | 108 | 858.9% | 49.1% | 853.3% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 6 | 107 | 667.0% | 48.6% | 660.3% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 7 | 106 | 804.5% | 51.9% | 796.3% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 8 | 105 | 1009.4% | 51.4% | 1000.0% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 9 | 104 | 1162.8% | 51.9% | 1152.5% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 10 | 103 | 1382.7% | 50.5% | 1370.9% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 11 | 102 | 2266.7% | 48.0% | 2254.0% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 12 | 101 | 2168.7% | 52.5% | 2155.0% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 13 | 100 | 1220.6% | 50.0% | 1205.6% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 14 | 99 | 1212.5% | 48.5% | 1196.7% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 15 | 98 | 1124.6% | 49.0% | 1107.4% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 16 | 97 | 1010.9% | 50.5% | 993.4% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 17 | 96 | 719.7% | 52.1% | 701.0% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 18 | 95 | 821.0% | 50.5% | 801.3% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 19 | 94 | 1181.9% | 50.0% | 1161.2% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 20 | 93 | 1232.1% | 48.4% | 1210.9% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 21 | 92 | 928.5% | 51.1% | 906.7% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 22 | 91 | 902.8% | 49.5% | 880.7% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 23 | 90 | 719.0% | 48.9% | 696.2% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 24 | 89 | 647.9% | 47.2% | 624.2% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 25 | 88 | 660.1% | 45.5% | 635.5% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 26 | 87 | 727.7% | 43.7% | 702.6% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 27 | 86 | 748.4% | 47.7% | 722.2% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 28 | 85 | 757.3% | 48.2% | 730.2% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 29 | 84 | 809.4% | 53.6% | 781.1% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 30 | 83 | 758.1% | 50.6% | 728.8% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 31 | 82 | 672.8% | 51.2% | 642.5% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 32 | 81 | 669.4% | 51.9% | 637.9% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 33 | 80 | 664.9% | 48.8% | 632.2% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 34 | 79 | 689.6% | 46.8% | 656.0% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 35 | 78 | 638.8% | 47.4% | 604.0% |
| CONTRARIAN | 15 | inverse_vol | leveraged_short | 36 | 77 | 656.5% | 46.8% | 620.6% |
| CONTRARIAN | 15 | inverse_vol | mixed | 1 | 91 | 88.3% | 61.5% | 87.4% |
| CONTRARIAN | 15 | inverse_vol | mixed | 2 | 91 | 149.6% | 58.2% | 147.4% |
| CONTRARIAN | 15 | inverse_vol | mixed | 3 | 91 | 171.4% | 53.8% | 168.3% |
| CONTRARIAN | 15 | inverse_vol | mixed | 4 | 91 | 198.3% | 60.4% | 194.4% |
| CONTRARIAN | 15 | inverse_vol | mixed | 5 | 91 | 385.4% | 54.9% | 380.5% |
| CONTRARIAN | 15 | inverse_vol | mixed | 6 | 91 | 592.9% | 60.4% | 587.2% |
| CONTRARIAN | 15 | inverse_vol | mixed | 7 | 91 | 681.3% | 54.9% | 674.8% |
| CONTRARIAN | 15 | inverse_vol | mixed | 8 | 91 | 709.6% | 53.8% | 702.5% |
| CONTRARIAN | 15 | inverse_vol | mixed | 9 | 91 | 681.8% | 57.1% | 673.3% |
| CONTRARIAN | 15 | inverse_vol | mixed | 10 | 91 | 612.0% | 52.7% | 602.8% |
| CONTRARIAN | 15 | inverse_vol | mixed | 11 | 91 | 580.2% | 60.4% | 570.0% |
| CONTRARIAN | 15 | inverse_vol | mixed | 12 | 91 | 619.0% | 56.0% | 608.0% |
| CONTRARIAN | 15 | inverse_vol | mixed | 13 | 91 | 589.0% | 56.0% | 577.2% |
| CONTRARIAN | 15 | inverse_vol | mixed | 14 | 91 | 584.3% | 54.9% | 571.7% |
| CONTRARIAN | 15 | inverse_vol | mixed | 15 | 91 | 575.1% | 57.1% | 561.9% |
| CONTRARIAN | 15 | inverse_vol | mixed | 16 | 91 | 612.9% | 53.8% | 597.9% |
| CONTRARIAN | 15 | inverse_vol | mixed | 17 | 91 | 660.3% | 57.1% | 644.3% |
| CONTRARIAN | 15 | inverse_vol | mixed | 18 | 91 | 691.1% | 58.2% | 674.6% |
| CONTRARIAN | 15 | inverse_vol | mixed | 19 | 91 | 702.9% | 58.2% | 685.2% |
| CONTRARIAN | 15 | inverse_vol | mixed | 20 | 91 | 695.9% | 59.3% | 677.1% |
| CONTRARIAN | 15 | inverse_vol | mixed | 21 | 91 | 689.0% | 60.4% | 669.1% |
| CONTRARIAN | 15 | inverse_vol | mixed | 22 | 91 | 702.5% | 59.3% | 681.2% |
| CONTRARIAN | 15 | inverse_vol | mixed | 23 | 91 | 752.0% | 62.6% | 729.5% |
| CONTRARIAN | 15 | inverse_vol | mixed | 24 | 91 | 746.2% | 65.9% | 722.8% |
| CONTRARIAN | 15 | inverse_vol | mixed | 25 | 91 | 810.8% | 68.1% | 786.6% |
| CONTRARIAN | 15 | inverse_vol | mixed | 26 | 91 | 828.9% | 69.2% | 803.6% |
| CONTRARIAN | 15 | inverse_vol | mixed | 27 | 91 | 809.0% | 71.4% | 783.1% |
| CONTRARIAN | 15 | inverse_vol | mixed | 28 | 91 | 730.1% | 68.1% | 703.5% |
| CONTRARIAN | 15 | inverse_vol | mixed | 29 | 91 | 671.4% | 65.9% | 644.1% |
| CONTRARIAN | 15 | inverse_vol | mixed | 30 | 91 | 667.9% | 70.3% | 640.0% |
| CONTRARIAN | 15 | inverse_vol | mixed | 31 | 91 | 688.3% | 69.2% | 659.3% |
| CONTRARIAN | 15 | inverse_vol | mixed | 32 | 91 | 703.5% | 70.3% | 673.3% |
| CONTRARIAN | 15 | inverse_vol | mixed | 33 | 91 | 693.4% | 72.5% | 662.2% |
| CONTRARIAN | 15 | inverse_vol | mixed | 34 | 91 | 708.5% | 70.3% | 676.2% |
| CONTRARIAN | 15 | inverse_vol | mixed | 35 | 91 | 721.2% | 73.6% | 687.5% |
| CONTRARIAN | 15 | inverse_vol | mixed | 36 | 91 | 715.3% | 69.2% | 680.8% |
| DYNAMIC | 5 | equal | commodity | 1 | 13 | 1.0% | 38.5% | -0.5% |
| DYNAMIC | 5 | equal | commodity | 2 | 13 | 1.0% | 38.5% | -1.4% |
| DYNAMIC | 5 | equal | commodity | 3 | 13 | 2.6% | 38.5% | -1.3% |
| DYNAMIC | 5 | equal | commodity | 4 | 13 | 0.9% | 46.2% | -4.5% |
| DYNAMIC | 5 | equal | commodity | 5 | 13 | 206.4% | 46.2% | 199.5% |
| DYNAMIC | 5 | equal | commodity | 6 | 13 | 216.8% | 53.8% | 208.4% |
| DYNAMIC | 5 | equal | commodity | 7 | 13 | 2.1% | 53.8% | -7.0% |
| DYNAMIC | 5 | equal | commodity | 8 | 13 | 212.6% | 61.5% | 203.5% |
| DYNAMIC | 5 | equal | commodity | 9 | 13 | 210.3% | 61.5% | 199.6% |
| DYNAMIC | 5 | equal | commodity | 10 | 13 | 221.3% | 69.2% | 210.1% |
| DYNAMIC | 5 | equal | commodity | 11 | 13 | -0.5% | 61.5% | -12.6% |
| DYNAMIC | 5 | equal | commodity | 12 | 13 | -0.7% | 61.5% | -13.4% |
| DYNAMIC | 5 | equal | commodity | 13 | 13 | -1.6% | 46.2% | -15.4% |
| DYNAMIC | 5 | equal | commodity | 14 | 13 | -2.9% | 38.5% | -17.4% |
| DYNAMIC | 5 | equal | commodity | 15 | 13 | 219.2% | 53.8% | 204.1% |
| DYNAMIC | 5 | equal | commodity | 16 | 13 | 447.8% | 38.5% | 433.0% |
| DYNAMIC | 5 | equal | commodity | 17 | 13 | 454.2% | 38.5% | 438.4% |
| DYNAMIC | 5 | equal | commodity | 18 | 13 | 232.9% | 15.4% | 217.4% |
| DYNAMIC | 5 | equal | commodity | 19 | 13 | -10.7% | 7.7% | -26.0% |
| DYNAMIC | 5 | equal | commodity | 20 | 13 | -11.8% | 7.7% | -26.7% |
| DYNAMIC | 5 | equal | commodity | 21 | 13 | -13.8% | 7.7% | -28.6% |
| DYNAMIC | 5 | equal | commodity | 22 | 13 | -14.6% | 7.7% | -29.5% |
| DYNAMIC | 5 | equal | commodity | 23 | 13 | -16.6% | 7.7% | -31.9% |
| DYNAMIC | 5 | equal | commodity | 24 | 13 | -17.2% | 7.7% | -31.9% |
| DYNAMIC | 5 | equal | commodity | 25 | 13 | -19.1% | 7.7% | -33.0% |
| DYNAMIC | 5 | equal | commodity | 26 | 13 | -20.0% | 7.7% | -32.6% |
| DYNAMIC | 5 | equal | commodity | 27 | 13 | -22.5% | 0.0% | -34.9% |
| DYNAMIC | 5 | equal | commodity | 28 | 13 | -23.5% | 0.0% | -34.9% |
| DYNAMIC | 5 | equal | commodity | 29 | 13 | -24.6% | 0.0% | -36.0% |
| DYNAMIC | 5 | equal | commodity | 30 | 13 | -25.2% | 0.0% | -37.8% |
| DYNAMIC | 5 | equal | commodity | 31 | 13 | -25.6% | 0.0% | -39.1% |
| DYNAMIC | 5 | equal | commodity | 32 | 13 | -27.0% | 0.0% | -41.7% |
| DYNAMIC | 5 | equal | commodity | 33 | 13 | -27.5% | 0.0% | -42.2% |
| DYNAMIC | 5 | equal | commodity | 34 | 13 | -28.0% | 0.0% | -44.0% |
| DYNAMIC | 5 | equal | commodity | 35 | 13 | -28.7% | 0.0% | -46.1% |
| DYNAMIC | 5 | equal | commodity | 36 | 13 | -28.7% | 0.0% | -46.9% |
| DYNAMIC | 5 | equal | equity_global_sector | 1 | 1 | -15.4% | 0.0% | -6.1% |
| DYNAMIC | 5 | equal | equity_global_sector | 2 | 1 | -16.8% | 0.0% | -4.2% |
| DYNAMIC | 5 | equal | equity_global_sector | 3 | 1 | -3.6% | 0.0% | 0.8% |
| DYNAMIC | 5 | equal | equity_global_sector | 4 | 1 | -4.8% | 0.0% | 3.7% |
| DYNAMIC | 5 | equal | equity_global_sector | 5 | 1 | 16.3% | 100.0% | 15.9% |
| DYNAMIC | 5 | equal | equity_global_sector | 6 | 1 | 41.2% | 100.0% | 37.0% |
| DYNAMIC | 5 | equal | equity_global_sector | 7 | 1 | 33.1% | 100.0% | 31.2% |
| DYNAMIC | 5 | equal | equity_global_sector | 8 | 1 | 49.3% | 100.0% | 39.4% |
| DYNAMIC | 5 | equal | equity_global_sector | 9 | 1 | 70.4% | 100.0% | 59.3% |
| DYNAMIC | 5 | equal | equity_global_sector | 10 | 1 | 60.8% | 100.0% | 46.3% |
| DYNAMIC | 5 | equal | equity_global_sector | 11 | 1 | 40.2% | 100.0% | 26.7% |
| DYNAMIC | 5 | equal | equity_global_sector | 12 | 1 | 24.1% | 100.0% | 5.2% |
| DYNAMIC | 5 | equal | equity_global_sector | 13 | 1 | 20.8% | 100.0% | 4.1% |
| DYNAMIC | 5 | equal | equity_global_sector | 14 | 1 | 36.6% | 100.0% | 22.0% |
| DYNAMIC | 5 | equal | equity_global_sector | 15 | 1 | 55.3% | 100.0% | 43.3% |
| DYNAMIC | 5 | equal | equity_global_sector | 16 | 1 | 41.1% | 100.0% | 37.4% |
| DYNAMIC | 5 | equal | equity_global_sector | 17 | 1 | 16.6% | 100.0% | 23.6% |
| DYNAMIC | 5 | equal | equity_global_sector | 18 | 1 | 22.9% | 100.0% | 19.5% |
| DYNAMIC | 5 | equal | equity_global_sector | 19 | 1 | 8.2% | 100.0% | 5.9% |
| DYNAMIC | 5 | equal | equity_global_sector | 20 | 1 | 9.0% | 100.0% | 7.7% |
| DYNAMIC | 5 | equal | equity_global_sector | 21 | 1 | 3.0% | 100.0% | -3.8% |
| DYNAMIC | 5 | equal | equity_global_sector | 22 | 1 | 23.4% | 100.0% | 11.3% |
| DYNAMIC | 5 | equal | equity_global_sector | 23 | 1 | 4.3% | 100.0% | -9.1% |
| DYNAMIC | 5 | equal | equity_global_sector | 24 | 1 | -4.6% | 0.0% | -16.7% |
| DYNAMIC | 5 | equal | equity_global_sector | 25 | 1 | -11.8% | 0.0% | -13.4% |
| DYNAMIC | 5 | equal | equity_global_sector | 26 | 1 | -7.7% | 0.0% | -14.5% |
| DYNAMIC | 5 | equal | equity_global_sector | 27 | 1 | 4.8% | 100.0% | -2.9% |
| DYNAMIC | 5 | equal | equity_global_sector | 28 | 1 | -7.4% | 0.0% | -18.1% |
| DYNAMIC | 5 | equal | equity_global_sector | 29 | 1 | -7.0% | 0.0% | -20.7% |
| DYNAMIC | 5 | equal | equity_global_sector | 30 | 1 | -13.4% | 0.0% | -26.5% |
| DYNAMIC | 5 | equal | equity_global_sector | 31 | 1 | -12.4% | 0.0% | -27.3% |
| DYNAMIC | 5 | equal | equity_global_sector | 32 | 1 | -11.9% | 0.0% | -30.1% |
| DYNAMIC | 5 | equal | equity_global_sector | 33 | 1 | -11.2% | 0.0% | -33.9% |
| DYNAMIC | 5 | equal | equity_global_sector | 34 | 1 | -9.5% | 0.0% | -32.1% |
| DYNAMIC | 5 | equal | equity_global_sector | 35 | 1 | -6.8% | 0.0% | -31.6% |
| DYNAMIC | 5 | equal | equity_global_sector | 36 | 1 | -11.0% | 0.0% | -39.4% |
| DYNAMIC | 5 | equal | geographic | 1 | 2 | -8.3% | 0.0% | -9.2% |
| DYNAMIC | 5 | equal | geographic | 2 | 2 | -5.7% | 0.0% | -3.7% |
| DYNAMIC | 5 | equal | geographic | 3 | 2 | -4.6% | 50.0% | -1.2% |
| DYNAMIC | 5 | equal | geographic | 4 | 2 | -4.2% | 50.0% | -4.4% |
| DYNAMIC | 5 | equal | geographic | 5 | 2 | -4.8% | 50.0% | -9.3% |
| DYNAMIC | 5 | equal | geographic | 6 | 2 | 3.7% | 50.0% | 1.7% |
| DYNAMIC | 5 | equal | geographic | 7 | 2 | 11.6% | 50.0% | 3.9% |
| DYNAMIC | 5 | equal | geographic | 8 | 2 | 8.8% | 50.0% | 2.6% |
| DYNAMIC | 5 | equal | geographic | 9 | 2 | 11.9% | 50.0% | 3.5% |
| DYNAMIC | 5 | equal | geographic | 10 | 2 | 18.0% | 50.0% | 9.8% |
| DYNAMIC | 5 | equal | geographic | 11 | 2 | 12.5% | 50.0% | 4.3% |
| DYNAMIC | 5 | equal | geographic | 12 | 2 | 13.9% | 50.0% | 1.5% |
| DYNAMIC | 5 | equal | geographic | 13 | 2 | 22.7% | 50.0% | 6.7% |
| DYNAMIC | 5 | equal | geographic | 14 | 2 | 25.4% | 50.0% | 9.6% |
| DYNAMIC | 5 | equal | geographic | 15 | 2 | 22.9% | 50.0% | 8.9% |
| DYNAMIC | 5 | equal | geographic | 16 | 2 | 20.5% | 50.0% | 7.0% |
| DYNAMIC | 5 | equal | geographic | 17 | 2 | 17.3% | 50.0% | -2.3% |
| DYNAMIC | 5 | equal | geographic | 18 | 2 | 14.1% | 50.0% | -8.9% |
| DYNAMIC | 5 | equal | geographic | 19 | 2 | 13.5% | 50.0% | -11.3% |
| DYNAMIC | 5 | equal | geographic | 20 | 2 | 19.1% | 50.0% | -8.8% |
| DYNAMIC | 5 | equal | geographic | 21 | 2 | 23.5% | 50.0% | -7.7% |
| DYNAMIC | 5 | equal | geographic | 22 | 2 | 22.8% | 50.0% | -7.4% |
| DYNAMIC | 5 | equal | geographic | 23 | 2 | 18.1% | 50.0% | -16.4% |
| DYNAMIC | 5 | equal | geographic | 24 | 2 | 24.1% | 50.0% | -12.7% |
| DYNAMIC | 5 | equal | geographic | 25 | 2 | 29.9% | 50.0% | -11.8% |
| DYNAMIC | 5 | equal | geographic | 26 | 2 | 28.7% | 50.0% | -11.6% |
| DYNAMIC | 5 | equal | geographic | 27 | 2 | 30.1% | 50.0% | -10.8% |
| DYNAMIC | 5 | equal | geographic | 28 | 2 | 31.6% | 50.0% | -8.0% |
| DYNAMIC | 5 | equal | geographic | 29 | 2 | 23.2% | 50.0% | -19.6% |
| DYNAMIC | 5 | equal | geographic | 30 | 2 | 17.9% | 50.0% | -22.5% |
| DYNAMIC | 5 | equal | geographic | 31 | 2 | 24.2% | 50.0% | -20.6% |
| DYNAMIC | 5 | equal | geographic | 32 | 2 | 22.2% | 50.0% | -22.8% |
| DYNAMIC | 5 | equal | geographic | 33 | 2 | 25.5% | 50.0% | -17.3% |
| DYNAMIC | 5 | equal | geographic | 34 | 2 | 31.6% | 50.0% | -6.2% |
| DYNAMIC | 5 | equal | geographic | 35 | 2 | 32.8% | 50.0% | -10.2% |
| DYNAMIC | 5 | equal | geographic | 36 | 2 | 29.7% | 100.0% | -12.3% |
| DYNAMIC | 5 | equal | leveraged_short | 1 | 174 | 74.3% | 47.7% | 73.3% |
| DYNAMIC | 5 | equal | leveraged_short | 2 | 173 | 115.7% | 49.1% | 113.8% |
| DYNAMIC | 5 | equal | leveraged_short | 3 | 172 | 2063.3% | 48.3% | 2060.5% |
| DYNAMIC | 5 | equal | leveraged_short | 4 | 171 | 872.6% | 43.9% | 868.9% |
| DYNAMIC | 5 | equal | leveraged_short | 5 | 170 | 1162.5% | 44.1% | 1158.1% |
| DYNAMIC | 5 | equal | leveraged_short | 6 | 169 | 456.8% | 44.4% | 451.4% |
| DYNAMIC | 5 | equal | leveraged_short | 7 | 168 | 541.0% | 48.8% | 534.5% |
| DYNAMIC | 5 | equal | leveraged_short | 8 | 167 | 692.8% | 47.9% | 685.1% |
| DYNAMIC | 5 | equal | leveraged_short | 9 | 166 | 593.5% | 53.6% | 585.0% |
| DYNAMIC | 5 | equal | leveraged_short | 10 | 165 | 569.2% | 49.7% | 559.8% |
| DYNAMIC | 5 | equal | leveraged_short | 11 | 164 | 586.2% | 46.3% | 575.9% |
| DYNAMIC | 5 | equal | leveraged_short | 12 | 163 | 453.9% | 49.1% | 442.7% |
| DYNAMIC | 5 | equal | leveraged_short | 13 | 162 | 412.0% | 48.1% | 399.8% |
| DYNAMIC | 5 | equal | leveraged_short | 14 | 161 | 2162.9% | 48.4% | 2149.4% |
| DYNAMIC | 5 | equal | leveraged_short | 15 | 160 | 1636.4% | 48.8% | 1621.6% |
| DYNAMIC | 5 | equal | leveraged_short | 16 | 159 | 1360.0% | 43.4% | 1343.9% |
| DYNAMIC | 5 | equal | leveraged_short | 17 | 158 | 1775.9% | 44.9% | 1758.7% |
| DYNAMIC | 5 | equal | leveraged_short | 18 | 157 | 1929.3% | 45.2% | 1910.9% |
| DYNAMIC | 5 | equal | leveraged_short | 19 | 156 | 2075.2% | 41.7% | 2055.7% |
| DYNAMIC | 5 | equal | leveraged_short | 20 | 155 | 4754.9% | 45.2% | 4734.2% |
| DYNAMIC | 5 | equal | leveraged_short | 21 | 154 | 5723.0% | 46.8% | 5701.2% |
| DYNAMIC | 5 | equal | leveraged_short | 22 | 153 | 5791.3% | 49.0% | 5768.4% |
| DYNAMIC | 5 | equal | leveraged_short | 23 | 152 | 4125.7% | 47.4% | 4101.9% |
| DYNAMIC | 5 | equal | leveraged_short | 24 | 151 | 3971.9% | 47.7% | 3947.0% |
| DYNAMIC | 5 | equal | leveraged_short | 25 | 150 | 1249.0% | 49.3% | 1223.2% |
| DYNAMIC | 5 | equal | leveraged_short | 26 | 149 | 1194.2% | 49.0% | 1167.3% |
| DYNAMIC | 5 | equal | leveraged_short | 27 | 148 | 3596.6% | 51.4% | 3568.8% |
| DYNAMIC | 5 | equal | leveraged_short | 28 | 147 | 2586.7% | 51.0% | 2557.9% |
| DYNAMIC | 5 | equal | leveraged_short | 29 | 146 | 1100.2% | 52.1% | 1070.4% |
| DYNAMIC | 5 | equal | leveraged_short | 30 | 145 | 644.2% | 47.6% | 613.1% |
| DYNAMIC | 5 | equal | leveraged_short | 31 | 144 | 647.4% | 48.6% | 615.2% |
| DYNAMIC | 5 | equal | leveraged_short | 32 | 143 | 907.8% | 49.0% | 874.5% |
| DYNAMIC | 5 | equal | leveraged_short | 33 | 142 | 500.5% | 50.7% | 466.0% |
| DYNAMIC | 5 | equal | leveraged_short | 34 | 141 | 458.5% | 46.8% | 423.1% |
| DYNAMIC | 5 | equal | leveraged_short | 35 | 140 | 479.2% | 50.7% | 443.0% |
| DYNAMIC | 5 | equal | leveraged_short | 36 | 139 | 603.6% | 52.5% | 566.4% |
| DYNAMIC | 5 | equal | mixed | 1 | 20 | 143.8% | 40.0% | 142.5% |
| DYNAMIC | 5 | equal | mixed | 2 | 20 | -0.7% | 55.0% | -5.3% |
| DYNAMIC | 5 | equal | mixed | 3 | 20 | -1.3% | 50.0% | -7.1% |
| DYNAMIC | 5 | equal | mixed | 4 | 20 | 110.4% | 45.0% | 102.3% |
| DYNAMIC | 5 | equal | mixed | 5 | 20 | 110.0% | 55.0% | 99.8% |
| DYNAMIC | 5 | equal | mixed | 6 | 20 | -1.1% | 35.0% | -11.8% |
| DYNAMIC | 5 | equal | mixed | 7 | 20 | 0.8% | 35.0% | -10.0% |
| DYNAMIC | 5 | equal | mixed | 8 | 20 | 1.5% | 50.0% | -8.6% |
| DYNAMIC | 5 | equal | mixed | 9 | 20 | 0.7% | 35.0% | -10.9% |
| DYNAMIC | 5 | equal | mixed | 10 | 20 | 146.9% | 45.0% | 133.7% |
| DYNAMIC | 5 | equal | mixed | 11 | 20 | 4.0% | 45.0% | -10.5% |
| DYNAMIC | 5 | equal | mixed | 12 | 20 | 171.2% | 45.0% | 154.3% |
| DYNAMIC | 5 | equal | mixed | 13 | 20 | 165.0% | 40.0% | 148.1% |
| DYNAMIC | 5 | equal | mixed | 14 | 20 | 3.4% | 35.0% | -12.6% |
| DYNAMIC | 5 | equal | mixed | 15 | 20 | -1.7% | 35.0% | -17.5% |
| DYNAMIC | 5 | equal | mixed | 16 | 20 | -3.0% | 35.0% | -19.3% |
| DYNAMIC | 5 | equal | mixed | 17 | 20 | -4.8% | 30.0% | -22.9% |
| DYNAMIC | 5 | equal | mixed | 18 | 20 | -5.3% | 30.0% | -23.7% |
| DYNAMIC | 5 | equal | mixed | 19 | 20 | -4.2% | 35.0% | -23.9% |
| DYNAMIC | 5 | equal | mixed | 20 | 20 | -2.1% | 35.0% | -21.9% |
| DYNAMIC | 5 | equal | mixed | 21 | 20 | 0.3% | 35.0% | -18.9% |
| DYNAMIC | 5 | equal | mixed | 22 | 20 | 1.2% | 30.0% | -18.9% |
| DYNAMIC | 5 | equal | mixed | 23 | 20 | 2.6% | 30.0% | -17.9% |
| DYNAMIC | 5 | equal | mixed | 24 | 20 | 2.0% | 35.0% | -18.7% |
| DYNAMIC | 5 | equal | mixed | 25 | 20 | 0.8% | 35.0% | -23.0% |
| DYNAMIC | 5 | equal | mixed | 26 | 20 | 0.7% | 25.0% | -23.5% |
| DYNAMIC | 5 | equal | mixed | 27 | 20 | 4.0% | 25.0% | -22.2% |
| DYNAMIC | 5 | equal | mixed | 28 | 20 | 167.4% | 30.0% | 140.3% |
| DYNAMIC | 5 | equal | mixed | 29 | 20 | 2.4% | 25.0% | -24.9% |
| DYNAMIC | 5 | equal | mixed | 30 | 20 | -0.1% | 30.0% | -25.4% |
| DYNAMIC | 5 | equal | mixed | 31 | 20 | 0.8% | 30.0% | -24.7% |
| DYNAMIC | 5 | equal | mixed | 32 | 20 | 173.1% | 35.0% | 145.9% |
| DYNAMIC | 5 | equal | mixed | 33 | 20 | 3.6% | 30.0% | -24.2% |
| DYNAMIC | 5 | equal | mixed | 34 | 20 | 4.7% | 30.0% | -25.5% |
| DYNAMIC | 5 | equal | mixed | 35 | 20 | 6.5% | 25.0% | -25.5% |
| DYNAMIC | 5 | equal | mixed | 36 | 20 | 2.5% | 30.0% | -30.8% |
| DYNAMIC | 5 | equal | thematic | 1 | 3 | 2.8% | 66.7% | -0.4% |
| DYNAMIC | 5 | equal | thematic | 2 | 3 | 7.8% | 100.0% | 2.2% |
| DYNAMIC | 5 | equal | thematic | 3 | 3 | 5.4% | 100.0% | -3.0% |
| DYNAMIC | 5 | equal | thematic | 4 | 3 | 3.0% | 66.7% | -7.4% |
| DYNAMIC | 5 | equal | thematic | 5 | 3 | 8.9% | 100.0% | -3.9% |
| DYNAMIC | 5 | equal | thematic | 6 | 3 | 8.7% | 100.0% | -5.8% |
| DYNAMIC | 5 | equal | thematic | 7 | 3 | 11.5% | 100.0% | -2.7% |
| DYNAMIC | 5 | equal | thematic | 8 | 3 | 14.9% | 100.0% | 0.0% |
| DYNAMIC | 5 | equal | thematic | 9 | 3 | 22.0% | 100.0% | 5.1% |
| DYNAMIC | 5 | equal | thematic | 10 | 3 | 20.3% | 100.0% | 4.6% |
| DYNAMIC | 5 | equal | thematic | 11 | 3 | 15.3% | 66.7% | -2.2% |
| DYNAMIC | 5 | equal | thematic | 12 | 3 | 9.7% | 33.3% | -4.0% |
| DYNAMIC | 5 | equal | thematic | 13 | 3 | 10.3% | 66.7% | -4.4% |
| DYNAMIC | 5 | equal | thematic | 14 | 3 | -1.2% | 66.7% | -11.7% |
| DYNAMIC | 5 | equal | thematic | 15 | 3 | -10.9% | 0.0% | -17.4% |
| DYNAMIC | 5 | equal | thematic | 16 | 3 | -16.9% | 33.3% | -21.6% |
| DYNAMIC | 5 | equal | thematic | 17 | 3 | -21.3% | 0.0% | -22.2% |
| DYNAMIC | 5 | equal | thematic | 18 | 3 | -20.6% | 0.0% | -22.4% |
| DYNAMIC | 5 | equal | thematic | 19 | 3 | -26.2% | 0.0% | -20.7% |
| DYNAMIC | 5 | equal | thematic | 20 | 3 | -26.7% | 0.0% | -22.3% |
| DYNAMIC | 5 | equal | thematic | 21 | 3 | -27.9% | 0.0% | -26.3% |
| DYNAMIC | 5 | equal | thematic | 22 | 3 | -32.6% | 0.0% | -28.9% |
| DYNAMIC | 5 | equal | thematic | 23 | 3 | -32.0% | 0.0% | -31.1% |
| DYNAMIC | 5 | equal | thematic | 24 | 3 | -30.5% | 0.0% | -33.7% |
| DYNAMIC | 5 | equal | thematic | 25 | 3 | -32.3% | 0.0% | -33.7% |
| DYNAMIC | 5 | equal | thematic | 26 | 3 | -31.4% | 0.0% | -37.0% |
| DYNAMIC | 5 | equal | thematic | 27 | 3 | -31.0% | 0.0% | -35.6% |
| DYNAMIC | 5 | equal | thematic | 28 | 3 | -25.8% | 0.0% | -33.2% |
| DYNAMIC | 5 | equal | thematic | 29 | 3 | -23.5% | 0.0% | -34.8% |
| DYNAMIC | 5 | equal | thematic | 30 | 3 | -21.7% | 0.0% | -32.8% |
| DYNAMIC | 5 | equal | thematic | 31 | 3 | -24.6% | 0.0% | -35.2% |
| DYNAMIC | 5 | equal | thematic | 32 | 3 | -26.8% | 0.0% | -36.3% |
| DYNAMIC | 5 | equal | thematic | 33 | 3 | -27.0% | 0.0% | -37.5% |
| DYNAMIC | 5 | equal | thematic | 34 | 3 | -22.6% | 0.0% | -36.3% |
| DYNAMIC | 5 | equal | thematic | 35 | 3 | -21.1% | 0.0% | -35.7% |
| DYNAMIC | 5 | equal | thematic | 36 | 3 | -16.6% | 0.0% | -36.3% |
| DYNAMIC | 5 | inverse_vol | commodity | 1 | 14 | 0.4% | 35.7% | -0.8% |
| DYNAMIC | 5 | inverse_vol | commodity | 2 | 14 | 0.5% | 42.9% | -2.6% |
| DYNAMIC | 5 | inverse_vol | commodity | 3 | 14 | 0.6% | 42.9% | -3.1% |
| DYNAMIC | 5 | inverse_vol | commodity | 4 | 14 | 0.7% | 42.9% | -4.6% |
| DYNAMIC | 5 | inverse_vol | commodity | 5 | 14 | 0.5% | 50.0% | -5.0% |
| DYNAMIC | 5 | inverse_vol | commodity | 6 | 14 | 96.0% | 57.1% | 90.1% |
| DYNAMIC | 5 | inverse_vol | commodity | 7 | 14 | 1.8% | 57.1% | -5.6% |
| DYNAMIC | 5 | inverse_vol | commodity | 8 | 14 | -1.9% | 42.9% | -8.0% |
| DYNAMIC | 5 | inverse_vol | commodity | 9 | 14 | -0.2% | 57.1% | -7.6% |
| DYNAMIC | 5 | inverse_vol | commodity | 10 | 14 | -1.1% | 57.1% | -8.7% |
| DYNAMIC | 5 | inverse_vol | commodity | 11 | 14 | -1.3% | 57.1% | -9.2% |
| DYNAMIC | 5 | inverse_vol | commodity | 12 | 14 | 0.1% | 57.1% | -8.7% |
| DYNAMIC | 5 | inverse_vol | commodity | 13 | 14 | -0.5% | 57.1% | -9.9% |
| DYNAMIC | 5 | inverse_vol | commodity | 14 | 14 | -2.2% | 50.0% | -11.0% |
| DYNAMIC | 5 | inverse_vol | commodity | 15 | 14 | -2.3% | 57.1% | -13.2% |
| DYNAMIC | 5 | inverse_vol | commodity | 16 | 14 | 97.5% | 57.1% | 86.8% |
| DYNAMIC | 5 | inverse_vol | commodity | 17 | 14 | 93.2% | 57.1% | 80.9% |
| DYNAMIC | 5 | inverse_vol | commodity | 18 | 14 | 98.2% | 57.1% | 86.1% |
| DYNAMIC | 5 | inverse_vol | commodity | 19 | 14 | -10.1% | 35.7% | -21.5% |
| DYNAMIC | 5 | inverse_vol | commodity | 20 | 14 | -11.2% | 28.6% | -22.6% |
| DYNAMIC | 5 | inverse_vol | commodity | 21 | 14 | -12.1% | 28.6% | -23.9% |
| DYNAMIC | 5 | inverse_vol | commodity | 22 | 14 | -11.8% | 14.3% | -23.4% |
| DYNAMIC | 5 | inverse_vol | commodity | 23 | 14 | -14.6% | 14.3% | -27.0% |
| DYNAMIC | 5 | inverse_vol | commodity | 24 | 14 | -16.1% | 7.1% | -28.1% |
| DYNAMIC | 5 | inverse_vol | commodity | 25 | 14 | -17.3% | 14.3% | -29.0% |
| DYNAMIC | 5 | inverse_vol | commodity | 26 | 14 | -17.8% | 14.3% | -29.5% |
| DYNAMIC | 5 | inverse_vol | commodity | 27 | 14 | -19.3% | 7.1% | -31.3% |
| DYNAMIC | 5 | inverse_vol | commodity | 28 | 14 | -20.3% | 7.1% | -31.8% |
| DYNAMIC | 5 | inverse_vol | commodity | 29 | 14 | -20.8% | 7.1% | -32.9% |
| DYNAMIC | 5 | inverse_vol | commodity | 30 | 14 | -23.0% | 7.1% | -36.4% |
| DYNAMIC | 5 | inverse_vol | commodity | 31 | 14 | -23.0% | 14.3% | -38.3% |
| DYNAMIC | 5 | inverse_vol | commodity | 32 | 14 | -25.4% | 0.0% | -42.0% |
| DYNAMIC | 5 | inverse_vol | commodity | 33 | 14 | -24.9% | 7.1% | -42.1% |
| DYNAMIC | 5 | inverse_vol | commodity | 34 | 14 | -24.4% | 7.1% | -42.4% |
| DYNAMIC | 5 | inverse_vol | commodity | 35 | 14 | -24.5% | 7.1% | -44.3% |
| DYNAMIC | 5 | inverse_vol | commodity | 36 | 14 | -24.0% | 14.3% | -45.1% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 1 | 4 | -4.2% | 25.0% | -2.2% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 2 | 4 | -7.0% | 25.0% | -4.0% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 3 | 4 | -4.8% | 25.0% | -4.9% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 4 | 4 | -9.9% | 25.0% | -13.6% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 5 | 4 | -8.0% | 25.0% | -16.4% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 6 | 4 | -6.2% | 50.0% | -15.9% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 7 | 4 | -6.7% | 50.0% | -15.5% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 8 | 4 | -3.5% | 75.0% | -17.3% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 9 | 4 | -1.5% | 50.0% | -18.1% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 10 | 4 | -0.5% | 50.0% | -18.8% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 11 | 4 | -5.3% | 50.0% | -24.8% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 12 | 4 | -6.5% | 50.0% | -29.0% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 13 | 4 | -10.8% | 50.0% | -32.9% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 14 | 4 | -11.9% | 50.0% | -32.1% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 15 | 4 | -9.6% | 50.0% | -31.2% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 16 | 4 | -13.5% | 25.0% | -31.9% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 17 | 4 | -17.1% | 25.0% | -36.1% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 18 | 4 | -17.7% | 25.0% | -38.2% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 19 | 4 | -20.5% | 0.0% | -39.8% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 20 | 4 | -22.4% | 0.0% | -44.3% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 21 | 4 | -19.7% | 0.0% | -38.4% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 22 | 4 | -18.7% | 0.0% | -41.4% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 23 | 4 | -19.5% | 0.0% | -40.2% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 24 | 4 | -23.1% | 0.0% | -45.0% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 25 | 4 | -23.1% | 0.0% | -42.0% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 26 | 4 | -21.6% | 0.0% | -37.6% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 27 | 4 | -19.6% | 0.0% | -35.9% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 28 | 4 | -21.4% | 0.0% | -43.9% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 29 | 4 | -22.3% | 0.0% | -42.8% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 30 | 4 | -23.8% | 0.0% | -46.0% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 31 | 4 | -21.8% | 0.0% | -42.4% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 32 | 4 | -20.4% | 0.0% | -41.7% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 33 | 4 | -17.2% | 25.0% | -41.7% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 34 | 4 | -17.8% | 50.0% | -44.1% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 35 | 4 | -17.6% | 50.0% | -45.8% |
| DYNAMIC | 5 | inverse_vol | equity_global_sector | 36 | 4 | -18.2% | 50.0% | -49.5% |
| DYNAMIC | 5 | inverse_vol | geographic | 1 | 10 | -1.4% | 40.0% | -2.7% |
| DYNAMIC | 5 | inverse_vol | geographic | 2 | 10 | 1.2% | 40.0% | -1.0% |
| DYNAMIC | 5 | inverse_vol | geographic | 3 | 10 | 1.3% | 60.0% | -1.8% |
| DYNAMIC | 5 | inverse_vol | geographic | 4 | 10 | 2.2% | 70.0% | -2.7% |
| DYNAMIC | 5 | inverse_vol | geographic | 5 | 10 | 1233.8% | 70.0% | 1227.9% |
| DYNAMIC | 5 | inverse_vol | geographic | 6 | 10 | 5.6% | 60.0% | -1.7% |
| DYNAMIC | 5 | inverse_vol | geographic | 7 | 10 | 5.4% | 70.0% | -1.7% |
| DYNAMIC | 5 | inverse_vol | geographic | 8 | 10 | 1.8% | 60.0% | -5.7% |
| DYNAMIC | 5 | inverse_vol | geographic | 9 | 10 | 5.5% | 50.0% | -4.2% |
| DYNAMIC | 5 | inverse_vol | geographic | 10 | 10 | 8.3% | 60.0% | -3.9% |
| DYNAMIC | 5 | inverse_vol | geographic | 11 | 10 | 9.1% | 60.0% | -4.4% |
| DYNAMIC | 5 | inverse_vol | geographic | 12 | 10 | 7.2% | 50.0% | -7.5% |
| DYNAMIC | 5 | inverse_vol | geographic | 13 | 10 | 6.0% | 40.0% | -9.6% |
| DYNAMIC | 5 | inverse_vol | geographic | 14 | 10 | 6.5% | 50.0% | -9.3% |
| DYNAMIC | 5 | inverse_vol | geographic | 15 | 10 | 1338.4% | 50.0% | 1322.7% |
| DYNAMIC | 5 | inverse_vol | geographic | 16 | 10 | 1325.7% | 50.0% | 1307.8% |
| DYNAMIC | 5 | inverse_vol | geographic | 17 | 10 | 1395.2% | 50.0% | 1374.8% |
| DYNAMIC | 5 | inverse_vol | geographic | 18 | 10 | 7.0% | 60.0% | -15.4% |
| DYNAMIC | 5 | inverse_vol | geographic | 19 | 10 | 4.5% | 60.0% | -17.1% |
| DYNAMIC | 5 | inverse_vol | geographic | 20 | 10 | 6.4% | 50.0% | -15.1% |
| DYNAMIC | 5 | inverse_vol | geographic | 21 | 10 | 11.9% | 50.0% | -12.8% |
| DYNAMIC | 5 | inverse_vol | geographic | 22 | 10 | 12.8% | 60.0% | -13.4% |
| DYNAMIC | 5 | inverse_vol | geographic | 23 | 10 | 13.5% | 60.0% | -16.0% |
| DYNAMIC | 5 | inverse_vol | geographic | 24 | 10 | 19.3% | 70.0% | -12.3% |
| DYNAMIC | 5 | inverse_vol | geographic | 25 | 10 | 22.1% | 70.0% | -12.5% |
| DYNAMIC | 5 | inverse_vol | geographic | 26 | 10 | 18.5% | 70.0% | -14.7% |
| DYNAMIC | 5 | inverse_vol | geographic | 27 | 10 | 23.5% | 80.0% | -12.2% |
| DYNAMIC | 5 | inverse_vol | geographic | 28 | 10 | 23.5% | 70.0% | -11.4% |
| DYNAMIC | 5 | inverse_vol | geographic | 29 | 10 | 21.6% | 60.0% | -15.1% |
| DYNAMIC | 5 | inverse_vol | geographic | 30 | 10 | 24.4% | 60.0% | -13.5% |
| DYNAMIC | 5 | inverse_vol | geographic | 31 | 10 | 28.3% | 60.0% | -9.7% |
| DYNAMIC | 5 | inverse_vol | geographic | 32 | 10 | 30.1% | 80.0% | -10.8% |
| DYNAMIC | 5 | inverse_vol | geographic | 33 | 10 | 30.7% | 80.0% | -7.0% |
| DYNAMIC | 5 | inverse_vol | geographic | 34 | 10 | 33.1% | 70.0% | -5.1% |
| DYNAMIC | 5 | inverse_vol | geographic | 35 | 10 | 29.5% | 70.0% | -7.6% |
| DYNAMIC | 5 | inverse_vol | geographic | 36 | 10 | 26.0% | 70.0% | -11.4% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 1 | 140 | 1.3% | 48.6% | 0.5% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 2 | 139 | 37.3% | 47.5% | 35.6% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 3 | 138 | 1908.9% | 50.0% | 1906.1% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 4 | 137 | 870.0% | 45.3% | 866.8% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 5 | 136 | 1134.3% | 45.6% | 1130.1% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 6 | 135 | 446.5% | 45.2% | 441.3% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 7 | 134 | 547.5% | 49.3% | 541.4% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 8 | 133 | 1019.5% | 45.9% | 1012.0% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 9 | 132 | 787.7% | 53.0% | 779.5% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 10 | 131 | 810.6% | 48.1% | 801.5% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 11 | 130 | 884.6% | 50.8% | 874.4% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 12 | 129 | 644.3% | 49.6% | 633.3% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 13 | 128 | 611.4% | 51.6% | 599.3% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 14 | 127 | 2226.6% | 48.0% | 2213.2% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 15 | 126 | 1736.4% | 47.6% | 1721.5% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 16 | 125 | 1509.4% | 47.2% | 1493.1% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 17 | 124 | 1877.5% | 46.0% | 1860.2% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 18 | 123 | 1902.6% | 44.7% | 1884.1% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 19 | 122 | 2094.2% | 44.3% | 2073.9% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 20 | 121 | 4638.3% | 49.6% | 4616.5% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 21 | 120 | 5515.2% | 50.0% | 5492.2% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 22 | 119 | 5621.3% | 50.4% | 5597.2% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 23 | 118 | 4048.0% | 50.8% | 4023.2% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 24 | 117 | 3936.4% | 50.4% | 3910.3% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 25 | 116 | 1292.1% | 54.3% | 1265.0% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 26 | 115 | 1234.3% | 52.2% | 1206.1% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 27 | 114 | 3579.2% | 53.5% | 3550.1% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 28 | 113 | 2654.5% | 52.2% | 2624.7% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 29 | 112 | 1173.4% | 52.7% | 1142.8% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 30 | 111 | 893.1% | 53.2% | 861.4% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 31 | 110 | 829.7% | 48.2% | 797.0% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 32 | 109 | 1122.9% | 47.7% | 1088.9% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 33 | 108 | 707.7% | 50.0% | 672.3% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 34 | 107 | 683.8% | 47.7% | 647.2% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 35 | 106 | 756.3% | 50.0% | 718.8% |
| DYNAMIC | 5 | inverse_vol | leveraged_short | 36 | 105 | 968.1% | 53.3% | 929.8% |
| DYNAMIC | 5 | inverse_vol | mixed | 1 | 42 | 131.9% | 50.0% | 129.9% |
| DYNAMIC | 5 | inverse_vol | mixed | 2 | 42 | 0.3% | 50.0% | -3.2% |
| DYNAMIC | 5 | inverse_vol | mixed | 3 | 42 | 0.6% | 45.2% | -3.7% |
| DYNAMIC | 5 | inverse_vol | mixed | 4 | 42 | 2.8% | 52.4% | -3.5% |
| DYNAMIC | 5 | inverse_vol | mixed | 5 | 42 | 2.3% | 50.0% | -5.0% |
| DYNAMIC | 5 | inverse_vol | mixed | 6 | 42 | 2.2% | 47.6% | -6.1% |
| DYNAMIC | 5 | inverse_vol | mixed | 7 | 42 | 3.0% | 47.6% | -7.1% |
| DYNAMIC | 5 | inverse_vol | mixed | 8 | 42 | 4.2% | 40.5% | -5.8% |
| DYNAMIC | 5 | inverse_vol | mixed | 9 | 42 | 4.9% | 54.8% | -5.9% |
| DYNAMIC | 5 | inverse_vol | mixed | 10 | 42 | 138.9% | 52.4% | 127.0% |
| DYNAMIC | 5 | inverse_vol | mixed | 11 | 42 | 6.0% | 52.4% | -6.5% |
| DYNAMIC | 5 | inverse_vol | mixed | 12 | 42 | 159.3% | 52.4% | 145.2% |
| DYNAMIC | 5 | inverse_vol | mixed | 13 | 42 | 153.2% | 52.4% | 138.4% |
| DYNAMIC | 5 | inverse_vol | mixed | 14 | 42 | 5.9% | 47.6% | -10.1% |
| DYNAMIC | 5 | inverse_vol | mixed | 15 | 42 | 4.3% | 45.2% | -11.1% |
| DYNAMIC | 5 | inverse_vol | mixed | 16 | 42 | 2.8% | 35.7% | -13.3% |
| DYNAMIC | 5 | inverse_vol | mixed | 17 | 42 | 1.5% | 40.5% | -15.9% |
| DYNAMIC | 5 | inverse_vol | mixed | 18 | 42 | 1.7% | 35.7% | -15.8% |
| DYNAMIC | 5 | inverse_vol | mixed | 19 | 42 | 1.1% | 31.0% | -17.3% |
| DYNAMIC | 5 | inverse_vol | mixed | 20 | 42 | 3.1% | 35.7% | -14.9% |
| DYNAMIC | 5 | inverse_vol | mixed | 21 | 42 | 20.3% | 35.7% | 2.2% |
| DYNAMIC | 5 | inverse_vol | mixed | 22 | 42 | 19.8% | 33.3% | 1.0% |
| DYNAMIC | 5 | inverse_vol | mixed | 23 | 42 | 20.1% | 35.7% | 0.1% |
| DYNAMIC | 5 | inverse_vol | mixed | 24 | 42 | 20.5% | 35.7% | 0.8% |
| DYNAMIC | 5 | inverse_vol | mixed | 25 | 42 | 18.0% | 35.7% | -3.0% |
| DYNAMIC | 5 | inverse_vol | mixed | 26 | 42 | 21.6% | 35.7% | -0.8% |
| DYNAMIC | 5 | inverse_vol | mixed | 27 | 42 | 42.1% | 40.5% | 18.7% |
| DYNAMIC | 5 | inverse_vol | mixed | 28 | 42 | 189.6% | 42.9% | 164.6% |
| DYNAMIC | 5 | inverse_vol | mixed | 29 | 42 | 39.7% | 42.9% | 13.8% |
| DYNAMIC | 5 | inverse_vol | mixed | 30 | 42 | 38.8% | 42.9% | 12.9% |
| DYNAMIC | 5 | inverse_vol | mixed | 31 | 42 | 39.7% | 40.5% | 12.2% |
| DYNAMIC | 5 | inverse_vol | mixed | 32 | 42 | 194.6% | 47.6% | 166.8% |
| DYNAMIC | 5 | inverse_vol | mixed | 33 | 42 | 33.5% | 45.2% | 4.4% |
| DYNAMIC | 5 | inverse_vol | mixed | 34 | 42 | 29.9% | 47.6% | 0.1% |
| DYNAMIC | 5 | inverse_vol | mixed | 35 | 42 | 30.2% | 47.6% | -1.1% |
| DYNAMIC | 5 | inverse_vol | mixed | 36 | 42 | 29.1% | 50.0% | -3.2% |
| DYNAMIC | 5 | inverse_vol | thematic | 1 | 3 | 1.5% | 33.3% | -1.8% |
| DYNAMIC | 5 | inverse_vol | thematic | 2 | 3 | 3.9% | 66.7% | -1.7% |
| DYNAMIC | 5 | inverse_vol | thematic | 3 | 3 | 0.4% | 33.3% | -8.0% |
| DYNAMIC | 5 | inverse_vol | thematic | 4 | 3 | -1.1% | 66.7% | -11.5% |
| DYNAMIC | 5 | inverse_vol | thematic | 5 | 3 | 2.3% | 100.0% | -10.5% |
| DYNAMIC | 5 | inverse_vol | thematic | 6 | 3 | 1.5% | 33.3% | -12.9% |
| DYNAMIC | 5 | inverse_vol | thematic | 7 | 3 | 3.6% | 100.0% | -10.6% |
| DYNAMIC | 5 | inverse_vol | thematic | 8 | 3 | 6.5% | 66.7% | -8.4% |
| DYNAMIC | 5 | inverse_vol | thematic | 9 | 3 | 10.4% | 100.0% | -6.5% |
| DYNAMIC | 5 | inverse_vol | thematic | 10 | 3 | 7.8% | 100.0% | -7.9% |
| DYNAMIC | 5 | inverse_vol | thematic | 11 | 3 | 2.5% | 66.7% | -15.0% |
| DYNAMIC | 5 | inverse_vol | thematic | 12 | 3 | -1.6% | 33.3% | -15.2% |
| DYNAMIC | 5 | inverse_vol | thematic | 13 | 3 | -2.6% | 33.3% | -17.3% |
| DYNAMIC | 5 | inverse_vol | thematic | 14 | 3 | -10.2% | 0.0% | -20.8% |
| DYNAMIC | 5 | inverse_vol | thematic | 15 | 3 | -16.4% | 0.0% | -22.9% |
| DYNAMIC | 5 | inverse_vol | thematic | 16 | 3 | -20.8% | 0.0% | -25.4% |
| DYNAMIC | 5 | inverse_vol | thematic | 17 | 3 | -21.6% | 0.0% | -22.5% |
| DYNAMIC | 5 | inverse_vol | thematic | 18 | 3 | -20.3% | 0.0% | -22.1% |
| DYNAMIC | 5 | inverse_vol | thematic | 19 | 3 | -24.3% | 0.0% | -18.7% |
| DYNAMIC | 5 | inverse_vol | thematic | 20 | 3 | -25.5% | 0.0% | -21.1% |
| DYNAMIC | 5 | inverse_vol | thematic | 21 | 3 | -26.7% | 0.0% | -25.1% |
| DYNAMIC | 5 | inverse_vol | thematic | 22 | 3 | -30.0% | 0.0% | -26.4% |
| DYNAMIC | 5 | inverse_vol | thematic | 23 | 3 | -30.0% | 0.0% | -29.1% |
| DYNAMIC | 5 | inverse_vol | thematic | 24 | 3 | -28.9% | 0.0% | -32.0% |
| DYNAMIC | 5 | inverse_vol | thematic | 25 | 3 | -30.4% | 0.0% | -31.9% |
| DYNAMIC | 5 | inverse_vol | thematic | 26 | 3 | -30.3% | 0.0% | -36.0% |
| DYNAMIC | 5 | inverse_vol | thematic | 27 | 3 | -30.0% | 0.0% | -34.6% |
| DYNAMIC | 5 | inverse_vol | thematic | 28 | 3 | -26.7% | 0.0% | -34.1% |
| DYNAMIC | 5 | inverse_vol | thematic | 29 | 3 | -25.9% | 0.0% | -37.1% |
| DYNAMIC | 5 | inverse_vol | thematic | 30 | 3 | -25.3% | 0.0% | -36.4% |
| DYNAMIC | 5 | inverse_vol | thematic | 31 | 3 | -28.7% | 0.0% | -39.3% |
| DYNAMIC | 5 | inverse_vol | thematic | 32 | 3 | -30.8% | 0.0% | -40.3% |
| DYNAMIC | 5 | inverse_vol | thematic | 33 | 3 | -31.5% | 0.0% | -41.9% |
| DYNAMIC | 5 | inverse_vol | thematic | 34 | 3 | -27.5% | 0.0% | -41.1% |
| DYNAMIC | 5 | inverse_vol | thematic | 35 | 3 | -27.1% | 0.0% | -41.7% |
| DYNAMIC | 5 | inverse_vol | thematic | 36 | 3 | -24.4% | 0.0% | -44.1% |
| DYNAMIC | 10 | equal | geographic | 1 | 1 | -12.0% | 0.0% | -6.7% |
| DYNAMIC | 10 | equal | geographic | 2 | 1 | -9.5% | 0.0% | -3.0% |
| DYNAMIC | 10 | equal | geographic | 3 | 1 | 0.9% | 100.0% | 0.5% |
| DYNAMIC | 10 | equal | geographic | 4 | 1 | 7.8% | 100.0% | 6.1% |
| DYNAMIC | 10 | equal | geographic | 5 | 1 | 6.8% | 100.0% | 4.7% |
| DYNAMIC | 10 | equal | geographic | 6 | 1 | 17.2% | 100.0% | 15.1% |
| DYNAMIC | 10 | equal | geographic | 7 | 1 | 19.8% | 100.0% | 13.9% |
| DYNAMIC | 10 | equal | geographic | 8 | 1 | 22.8% | 100.0% | 16.6% |
| DYNAMIC | 10 | equal | geographic | 9 | 1 | 27.6% | 100.0% | 20.4% |
| DYNAMIC | 10 | equal | geographic | 10 | 1 | 36.2% | 100.0% | 31.0% |
| DYNAMIC | 10 | equal | geographic | 11 | 1 | 29.9% | 100.0% | 23.6% |
| DYNAMIC | 10 | equal | geographic | 12 | 1 | 33.1% | 100.0% | 24.7% |
| DYNAMIC | 10 | equal | geographic | 13 | 1 | 39.0% | 100.0% | 27.5% |
| DYNAMIC | 10 | equal | geographic | 14 | 1 | 44.8% | 100.0% | 30.5% |
| DYNAMIC | 10 | equal | geographic | 15 | 1 | 39.5% | 100.0% | 23.6% |
| DYNAMIC | 10 | equal | geographic | 16 | 1 | 38.2% | 100.0% | 20.4% |
| DYNAMIC | 10 | equal | geographic | 17 | 1 | 32.5% | 100.0% | 12.1% |
| DYNAMIC | 10 | equal | geographic | 18 | 1 | 27.5% | 100.0% | 6.1% |
| DYNAMIC | 10 | equal | geographic | 19 | 1 | 30.1% | 100.0% | 5.4% |
| DYNAMIC | 10 | equal | geographic | 20 | 1 | 35.4% | 100.0% | 10.3% |
| DYNAMIC | 10 | equal | geographic | 21 | 1 | 37.4% | 100.0% | 9.9% |
| DYNAMIC | 10 | equal | geographic | 22 | 1 | 39.9% | 100.0% | 9.6% |
| DYNAMIC | 10 | equal | geographic | 23 | 1 | 34.3% | 100.0% | 1.4% |
| DYNAMIC | 10 | equal | geographic | 24 | 1 | 43.7% | 100.0% | 9.0% |
| DYNAMIC | 10 | equal | geographic | 25 | 1 | 48.7% | 100.0% | 6.3% |
| DYNAMIC | 10 | equal | geographic | 26 | 1 | 44.7% | 100.0% | 8.6% |
| DYNAMIC | 10 | equal | geographic | 27 | 1 | 38.1% | 100.0% | 4.1% |
| DYNAMIC | 10 | equal | geographic | 28 | 1 | 45.3% | 100.0% | 10.7% |
| DYNAMIC | 10 | equal | geographic | 29 | 1 | 39.9% | 100.0% | 4.7% |
| DYNAMIC | 10 | equal | geographic | 30 | 1 | 33.1% | 100.0% | -1.4% |
| DYNAMIC | 10 | equal | geographic | 31 | 1 | 37.6% | 100.0% | -0.9% |
| DYNAMIC | 10 | equal | geographic | 32 | 1 | 29.1% | 100.0% | -10.4% |
| DYNAMIC | 10 | equal | geographic | 33 | 1 | 33.9% | 100.0% | -6.4% |
| DYNAMIC | 10 | equal | geographic | 34 | 1 | 37.6% | 100.0% | 7.7% |
| DYNAMIC | 10 | equal | geographic | 35 | 1 | 33.4% | 100.0% | 1.4% |
| DYNAMIC | 10 | equal | geographic | 36 | 1 | 24.4% | 100.0% | 1.9% |
| DYNAMIC | 10 | equal | leveraged_short | 1 | 137 | 38.1% | 45.3% | 37.0% |
| DYNAMIC | 10 | equal | leveraged_short | 2 | 136 | 111.3% | 50.0% | 109.4% |
| DYNAMIC | 10 | equal | leveraged_short | 3 | 135 | 1224.9% | 45.2% | 1221.9% |
| DYNAMIC | 10 | equal | leveraged_short | 4 | 134 | 585.1% | 47.0% | 581.1% |
| DYNAMIC | 10 | equal | leveraged_short | 5 | 133 | 735.3% | 48.9% | 730.5% |
| DYNAMIC | 10 | equal | leveraged_short | 6 | 132 | 316.3% | 50.0% | 310.4% |
| DYNAMIC | 10 | equal | leveraged_short | 7 | 131 | 382.8% | 55.0% | 375.9% |
| DYNAMIC | 10 | equal | leveraged_short | 8 | 130 | 478.1% | 55.4% | 470.2% |
| DYNAMIC | 10 | equal | leveraged_short | 9 | 129 | 415.3% | 55.8% | 406.5% |
| DYNAMIC | 10 | equal | leveraged_short | 10 | 128 | 416.4% | 59.4% | 406.6% |
| DYNAMIC | 10 | equal | leveraged_short | 11 | 127 | 417.4% | 57.5% | 406.6% |
| DYNAMIC | 10 | equal | leveraged_short | 12 | 126 | 359.1% | 57.9% | 347.1% |
| DYNAMIC | 10 | equal | leveraged_short | 13 | 125 | 334.8% | 58.4% | 322.0% |
| DYNAMIC | 10 | equal | leveraged_short | 14 | 124 | 1315.5% | 54.8% | 1301.7% |
| DYNAMIC | 10 | equal | leveraged_short | 15 | 123 | 1045.6% | 54.5% | 1030.3% |
| DYNAMIC | 10 | equal | leveraged_short | 16 | 122 | 890.0% | 54.9% | 873.5% |
| DYNAMIC | 10 | equal | leveraged_short | 17 | 121 | 1103.4% | 57.0% | 1085.5% |
| DYNAMIC | 10 | equal | leveraged_short | 18 | 120 | 1202.4% | 55.8% | 1183.2% |
| DYNAMIC | 10 | equal | leveraged_short | 19 | 119 | 1283.0% | 53.8% | 1262.2% |
| DYNAMIC | 10 | equal | leveraged_short | 20 | 118 | 2844.8% | 56.8% | 2822.7% |
| DYNAMIC | 10 | equal | leveraged_short | 21 | 117 | 3448.6% | 59.8% | 3425.5% |
| DYNAMIC | 10 | equal | leveraged_short | 22 | 116 | 3501.6% | 60.3% | 3477.5% |
| DYNAMIC | 10 | equal | leveraged_short | 23 | 115 | 2544.7% | 58.3% | 2519.7% |
| DYNAMIC | 10 | equal | leveraged_short | 24 | 114 | 2461.1% | 59.6% | 2434.9% |
| DYNAMIC | 10 | equal | leveraged_short | 25 | 113 | 851.7% | 59.3% | 824.7% |
| DYNAMIC | 10 | equal | leveraged_short | 26 | 112 | 775.1% | 61.6% | 747.4% |
| DYNAMIC | 10 | equal | leveraged_short | 27 | 111 | 2199.9% | 62.2% | 2171.4% |
| DYNAMIC | 10 | equal | leveraged_short | 28 | 110 | 1681.1% | 62.7% | 1651.9% |
| DYNAMIC | 10 | equal | leveraged_short | 29 | 109 | 745.8% | 60.6% | 715.7% |
| DYNAMIC | 10 | equal | leveraged_short | 30 | 108 | 475.6% | 63.9% | 444.0% |
| DYNAMIC | 10 | equal | leveraged_short | 31 | 107 | 469.8% | 59.8% | 437.1% |
| DYNAMIC | 10 | equal | leveraged_short | 32 | 106 | 643.5% | 60.4% | 609.6% |
| DYNAMIC | 10 | equal | leveraged_short | 33 | 105 | 371.3% | 60.0% | 335.8% |
| DYNAMIC | 10 | equal | leveraged_short | 34 | 104 | 342.4% | 60.6% | 305.9% |
| DYNAMIC | 10 | equal | leveraged_short | 35 | 103 | 357.1% | 66.0% | 319.6% |
| DYNAMIC | 10 | equal | leveraged_short | 36 | 102 | 435.7% | 67.6% | 397.0% |
| DYNAMIC | 10 | equal | mixed | 1 | 74 | 43.3% | 48.6% | 42.2% |
| DYNAMIC | 10 | equal | mixed | 2 | 74 | 74.4% | 62.2% | 71.6% |
| DYNAMIC | 10 | equal | mixed | 3 | 74 | 79.6% | 59.5% | 76.2% |
| DYNAMIC | 10 | equal | mixed | 4 | 74 | 77.9% | 59.5% | 73.5% |
| DYNAMIC | 10 | equal | mixed | 5 | 74 | 59.3% | 56.8% | 53.5% |
| DYNAMIC | 10 | equal | mixed | 6 | 74 | 79.0% | 56.8% | 72.4% |
| DYNAMIC | 10 | equal | mixed | 7 | 74 | 24.5% | 59.5% | 17.1% |
| DYNAMIC | 10 | equal | mixed | 8 | 74 | 59.2% | 59.5% | 50.7% |
| DYNAMIC | 10 | equal | mixed | 9 | 74 | 44.7% | 62.2% | 35.3% |
| DYNAMIC | 10 | equal | mixed | 10 | 74 | 45.7% | 56.8% | 35.4% |
| DYNAMIC | 10 | equal | mixed | 11 | 74 | 34.3% | 55.4% | 23.1% |
| DYNAMIC | 10 | equal | mixed | 12 | 74 | 11.3% | 51.4% | -0.6% |
| DYNAMIC | 10 | equal | mixed | 13 | 74 | 9.4% | 51.4% | -3.8% |
| DYNAMIC | 10 | equal | mixed | 14 | 74 | 23.7% | 51.4% | 9.9% |
| DYNAMIC | 10 | equal | mixed | 15 | 74 | 59.0% | 51.4% | 44.9% |
| DYNAMIC | 10 | equal | mixed | 16 | 74 | 71.7% | 50.0% | 56.9% |
| DYNAMIC | 10 | equal | mixed | 17 | 74 | 95.4% | 51.4% | 80.0% |
| DYNAMIC | 10 | equal | mixed | 18 | 74 | 77.8% | 48.6% | 62.1% |
| DYNAMIC | 10 | equal | mixed | 19 | 74 | 31.1% | 41.9% | 15.0% |
| DYNAMIC | 10 | equal | mixed | 20 | 74 | 33.4% | 44.6% | 16.9% |
| DYNAMIC | 10 | equal | mixed | 21 | 74 | 59.6% | 41.9% | 42.2% |
| DYNAMIC | 10 | equal | mixed | 22 | 74 | 79.9% | 43.2% | 61.8% |
| DYNAMIC | 10 | equal | mixed | 23 | 74 | 65.5% | 48.6% | 46.4% |
| DYNAMIC | 10 | equal | mixed | 24 | 74 | 24.7% | 48.6% | 5.1% |
| DYNAMIC | 10 | equal | mixed | 25 | 74 | 23.1% | 43.2% | 2.5% |
| DYNAMIC | 10 | equal | mixed | 26 | 74 | 33.3% | 43.2% | 11.5% |
| DYNAMIC | 10 | equal | mixed | 27 | 74 | 32.3% | 47.3% | 9.6% |
| DYNAMIC | 10 | equal | mixed | 28 | 74 | 32.4% | 45.9% | 8.2% |
| DYNAMIC | 10 | equal | mixed | 29 | 74 | 76.6% | 44.6% | 51.8% |
| DYNAMIC | 10 | equal | mixed | 30 | 74 | 32.3% | 41.9% | 7.4% |
| DYNAMIC | 10 | equal | mixed | 31 | 74 | 31.0% | 43.2% | 5.1% |
| DYNAMIC | 10 | equal | mixed | 32 | 74 | 29.3% | 44.6% | 2.3% |
| DYNAMIC | 10 | equal | mixed | 33 | 74 | 53.1% | 50.0% | 25.8% |
| DYNAMIC | 10 | equal | mixed | 34 | 74 | 30.2% | 45.9% | 1.8% |
| DYNAMIC | 10 | equal | mixed | 35 | 74 | 31.8% | 48.6% | 2.4% |
| DYNAMIC | 10 | equal | mixed | 36 | 74 | 29.6% | 47.3% | -0.8% |
| DYNAMIC | 10 | equal | thematic | 1 | 1 | -0.0% | 0.0% | -2.3% |
| DYNAMIC | 10 | equal | thematic | 2 | 1 | -2.1% | 0.0% | -7.3% |
| DYNAMIC | 10 | equal | thematic | 3 | 1 | -1.3% | 0.0% | -11.0% |
| DYNAMIC | 10 | equal | thematic | 4 | 1 | -6.5% | 0.0% | -17.8% |
| DYNAMIC | 10 | equal | thematic | 5 | 1 | 1.8% | 100.0% | -10.9% |
| DYNAMIC | 10 | equal | thematic | 6 | 1 | 0.4% | 100.0% | -13.4% |
| DYNAMIC | 10 | equal | thematic | 7 | 1 | 4.9% | 100.0% | -11.3% |
| DYNAMIC | 10 | equal | thematic | 8 | 1 | 0.5% | 100.0% | -10.7% |
| DYNAMIC | 10 | equal | thematic | 9 | 1 | 9.2% | 100.0% | -8.0% |
| DYNAMIC | 10 | equal | thematic | 10 | 1 | 10.9% | 100.0% | -3.6% |
| DYNAMIC | 10 | equal | thematic | 11 | 1 | 7.7% | 100.0% | -11.4% |
| DYNAMIC | 10 | equal | thematic | 12 | 1 | -6.9% | 0.0% | -20.5% |
| DYNAMIC | 10 | equal | thematic | 13 | 1 | -9.3% | 0.0% | -19.4% |
| DYNAMIC | 10 | equal | thematic | 14 | 1 | -6.8% | 0.0% | -19.1% |
| DYNAMIC | 10 | equal | thematic | 15 | 1 | -15.8% | 0.0% | -19.0% |
| DYNAMIC | 10 | equal | thematic | 16 | 1 | -21.2% | 0.0% | -24.9% |
| DYNAMIC | 10 | equal | thematic | 17 | 1 | -28.0% | 0.0% | -23.2% |
| DYNAMIC | 10 | equal | thematic | 18 | 1 | -20.2% | 0.0% | -22.2% |
| DYNAMIC | 10 | equal | thematic | 19 | 1 | -20.9% | 0.0% | -18.4% |
| DYNAMIC | 10 | equal | thematic | 20 | 1 | -27.7% | 0.0% | -16.1% |
| DYNAMIC | 10 | equal | thematic | 21 | 1 | -29.0% | 0.0% | -23.0% |
| DYNAMIC | 10 | equal | thematic | 22 | 1 | -29.2% | 0.0% | -31.1% |
| DYNAMIC | 10 | equal | thematic | 23 | 1 | -35.0% | 0.0% | -32.2% |
| DYNAMIC | 10 | equal | thematic | 24 | 1 | -27.8% | 0.0% | -32.3% |
| DYNAMIC | 10 | equal | thematic | 25 | 1 | -27.5% | 0.0% | -28.5% |
| DYNAMIC | 10 | equal | thematic | 26 | 1 | -25.3% | 0.0% | -29.7% |
| DYNAMIC | 10 | equal | thematic | 27 | 1 | -29.6% | 0.0% | -35.6% |
| DYNAMIC | 10 | equal | thematic | 28 | 1 | -23.3% | 0.0% | -28.1% |
| DYNAMIC | 10 | equal | thematic | 29 | 1 | -20.1% | 0.0% | -31.0% |
| DYNAMIC | 10 | equal | thematic | 30 | 1 | -16.3% | 0.0% | -31.2% |
| DYNAMIC | 10 | equal | thematic | 31 | 1 | -21.2% | 0.0% | -32.8% |
| DYNAMIC | 10 | equal | thematic | 32 | 1 | -24.8% | 0.0% | -31.6% |
| DYNAMIC | 10 | equal | thematic | 33 | 1 | -29.7% | 0.0% | -33.8% |
| DYNAMIC | 10 | equal | thematic | 34 | 1 | -22.5% | 0.0% | -35.8% |
| DYNAMIC | 10 | equal | thematic | 35 | 1 | -16.1% | 0.0% | -34.9% |
| DYNAMIC | 10 | equal | thematic | 36 | 1 | -16.3% | 0.0% | -35.4% |
| DYNAMIC | 10 | inverse_vol | bond | 1 | 1 | -0.1% | 0.0% | 2.6% |
| DYNAMIC | 10 | inverse_vol | bond | 2 | 1 | 1.8% | 100.0% | -0.7% |
| DYNAMIC | 10 | inverse_vol | bond | 3 | 1 | 0.7% | 100.0% | -3.8% |
| DYNAMIC | 10 | inverse_vol | bond | 4 | 1 | 2.3% | 100.0% | 3.4% |
| DYNAMIC | 10 | inverse_vol | bond | 5 | 1 | 3.5% | 100.0% | 2.4% |
| DYNAMIC | 10 | inverse_vol | bond | 6 | 1 | 4.7% | 100.0% | -2.8% |
| DYNAMIC | 10 | inverse_vol | bond | 7 | 1 | 4.9% | 100.0% | -2.3% |
| DYNAMIC | 10 | inverse_vol | bond | 8 | 1 | 9.7% | 100.0% | 12.5% |
| DYNAMIC | 10 | inverse_vol | bond | 9 | 1 | 9.5% | 100.0% | 15.7% |
| DYNAMIC | 10 | inverse_vol | bond | 10 | 1 | 7.4% | 100.0% | 4.9% |
| DYNAMIC | 10 | inverse_vol | bond | 11 | 1 | 11.8% | 100.0% | 13.7% |
| DYNAMIC | 10 | inverse_vol | bond | 12 | 1 | 9.9% | 100.0% | 2.2% |
| DYNAMIC | 10 | inverse_vol | bond | 13 | 1 | 9.6% | 100.0% | -2.2% |
| DYNAMIC | 10 | inverse_vol | bond | 14 | 1 | 9.8% | 100.0% | 0.5% |
| DYNAMIC | 10 | inverse_vol | bond | 15 | 1 | 9.1% | 100.0% | -8.8% |
| DYNAMIC | 10 | inverse_vol | bond | 16 | 1 | 6.6% | 100.0% | -12.5% |
| DYNAMIC | 10 | inverse_vol | bond | 17 | 1 | 7.9% | 100.0% | -14.9% |
| DYNAMIC | 10 | inverse_vol | bond | 18 | 1 | 6.3% | 100.0% | -15.5% |
| DYNAMIC | 10 | inverse_vol | bond | 19 | 1 | 6.3% | 100.0% | -21.3% |
| DYNAMIC | 10 | inverse_vol | bond | 20 | 1 | 8.2% | 100.0% | -16.9% |
| DYNAMIC | 10 | inverse_vol | bond | 21 | 1 | 7.5% | 100.0% | -15.4% |
| DYNAMIC | 10 | inverse_vol | bond | 22 | 1 | 9.8% | 100.0% | -10.3% |
| DYNAMIC | 10 | inverse_vol | bond | 23 | 1 | 15.9% | 100.0% | 4.6% |
| DYNAMIC | 10 | inverse_vol | bond | 24 | 1 | 15.8% | 100.0% | 16.2% |
| DYNAMIC | 10 | inverse_vol | bond | 25 | 1 | 14.5% | 100.0% | 3.6% |
| DYNAMIC | 10 | inverse_vol | bond | 26 | 1 | 13.5% | 100.0% | 3.8% |
| DYNAMIC | 10 | inverse_vol | bond | 27 | 1 | 16.9% | 100.0% | 8.3% |
| DYNAMIC | 10 | inverse_vol | bond | 28 | 1 | 21.9% | 100.0% | 7.3% |
| DYNAMIC | 10 | inverse_vol | bond | 29 | 1 | 22.3% | 100.0% | 2.1% |
| DYNAMIC | 10 | inverse_vol | bond | 30 | 1 | 23.0% | 100.0% | 1.4% |
| DYNAMIC | 10 | inverse_vol | bond | 31 | 1 | 23.1% | 100.0% | 2.9% |
| DYNAMIC | 10 | inverse_vol | bond | 32 | 1 | 25.1% | 100.0% | 16.1% |
| DYNAMIC | 10 | inverse_vol | bond | 33 | 1 | 23.3% | 100.0% | 8.8% |
| DYNAMIC | 10 | inverse_vol | bond | 34 | 1 | 25.5% | 100.0% | 10.0% |
| DYNAMIC | 10 | inverse_vol | bond | 35 | 1 | 26.6% | 100.0% | 7.9% |
| DYNAMIC | 10 | inverse_vol | bond | 36 | 1 | 27.7% | 100.0% | 5.7% |
| DYNAMIC | 10 | inverse_vol | commodity | 1 | 5 | -0.2% | 40.0% | 0.9% |
| DYNAMIC | 10 | inverse_vol | commodity | 2 | 5 | 1.8% | 60.0% | -1.2% |
| DYNAMIC | 10 | inverse_vol | commodity | 3 | 5 | -0.1% | 40.0% | -3.2% |
| DYNAMIC | 10 | inverse_vol | commodity | 4 | 5 | 4.0% | 40.0% | -1.3% |
| DYNAMIC | 10 | inverse_vol | commodity | 5 | 5 | 3.9% | 40.0% | -1.9% |
| DYNAMIC | 10 | inverse_vol | commodity | 6 | 5 | 6.7% | 40.0% | 1.7% |
| DYNAMIC | 10 | inverse_vol | commodity | 7 | 5 | 3.2% | 60.0% | -1.2% |
| DYNAMIC | 10 | inverse_vol | commodity | 8 | 5 | 0.7% | 60.0% | -6.2% |
| DYNAMIC | 10 | inverse_vol | commodity | 9 | 5 | 3.0% | 60.0% | -3.3% |
| DYNAMIC | 10 | inverse_vol | commodity | 10 | 5 | 2.3% | 60.0% | -3.9% |
| DYNAMIC | 10 | inverse_vol | commodity | 11 | 5 | -2.3% | 40.0% | -7.1% |
| DYNAMIC | 10 | inverse_vol | commodity | 12 | 5 | -2.3% | 40.0% | -10.5% |
| DYNAMIC | 10 | inverse_vol | commodity | 13 | 5 | -2.5% | 40.0% | -12.1% |
| DYNAMIC | 10 | inverse_vol | commodity | 14 | 5 | -2.8% | 60.0% | -11.2% |
| DYNAMIC | 10 | inverse_vol | commodity | 15 | 5 | -4.9% | 60.0% | -12.9% |
| DYNAMIC | 10 | inverse_vol | commodity | 16 | 5 | -6.2% | 60.0% | -19.0% |
| DYNAMIC | 10 | inverse_vol | commodity | 17 | 5 | -7.9% | 40.0% | -19.0% |
| DYNAMIC | 10 | inverse_vol | commodity | 18 | 5 | -7.3% | 60.0% | -18.7% |
| DYNAMIC | 10 | inverse_vol | commodity | 19 | 5 | -11.6% | 40.0% | -22.8% |
| DYNAMIC | 10 | inverse_vol | commodity | 20 | 5 | -11.2% | 40.0% | -22.5% |
| DYNAMIC | 10 | inverse_vol | commodity | 21 | 5 | -11.7% | 40.0% | -24.1% |
| DYNAMIC | 10 | inverse_vol | commodity | 22 | 5 | -15.3% | 60.0% | -28.2% |
| DYNAMIC | 10 | inverse_vol | commodity | 23 | 5 | 18.8% | 40.0% | 5.7% |
| DYNAMIC | 10 | inverse_vol | commodity | 24 | 5 | 16.4% | 40.0% | 1.6% |
| DYNAMIC | 10 | inverse_vol | commodity | 25 | 5 | 16.2% | 20.0% | 4.3% |
| DYNAMIC | 10 | inverse_vol | commodity | 26 | 5 | 11.0% | 20.0% | -1.3% |
| DYNAMIC | 10 | inverse_vol | commodity | 27 | 5 | 47.9% | 40.0% | 36.0% |
| DYNAMIC | 10 | inverse_vol | commodity | 28 | 5 | 43.6% | 40.0% | 30.9% |
| DYNAMIC | 10 | inverse_vol | commodity | 29 | 5 | 43.0% | 40.0% | 27.3% |
| DYNAMIC | 10 | inverse_vol | commodity | 30 | 5 | 36.8% | 40.0% | 21.5% |
| DYNAMIC | 10 | inverse_vol | commodity | 31 | 5 | 34.0% | 40.0% | 16.9% |
| DYNAMIC | 10 | inverse_vol | commodity | 32 | 5 | 28.9% | 40.0% | 11.6% |
| DYNAMIC | 10 | inverse_vol | commodity | 33 | 5 | 28.9% | 40.0% | 7.4% |
| DYNAMIC | 10 | inverse_vol | commodity | 34 | 5 | 30.5% | 40.0% | 8.8% |
| DYNAMIC | 10 | inverse_vol | commodity | 35 | 5 | 33.9% | 40.0% | 12.4% |
| DYNAMIC | 10 | inverse_vol | commodity | 36 | 5 | 44.2% | 40.0% | 19.5% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 1 | 4 | 0.3% | 50.0% | 6.5% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 2 | 4 | 0.7% | 50.0% | 4.6% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 3 | 4 | 3.2% | 50.0% | 5.6% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 4 | 4 | 5.9% | 50.0% | 10.3% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 5 | 4 | 47.6% | 75.0% | 48.5% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 6 | 4 | -2.5% | 50.0% | -1.9% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 7 | 4 | -3.1% | 50.0% | -5.1% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 8 | 4 | -7.6% | 25.0% | -9.6% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 9 | 4 | -16.0% | 0.0% | -13.3% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 10 | 4 | -15.9% | 25.0% | -17.0% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 11 | 4 | -11.1% | 25.0% | -14.7% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 12 | 4 | -16.5% | 25.0% | -21.0% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 13 | 4 | -14.8% | 25.0% | -22.0% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 14 | 4 | -19.1% | 0.0% | -25.2% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 15 | 4 | 23.9% | 25.0% | 15.8% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 16 | 4 | 23.9% | 25.0% | 14.5% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 17 | 4 | 24.5% | 25.0% | 13.7% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 18 | 4 | -17.6% | 0.0% | -31.1% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 19 | 4 | -14.9% | 0.0% | -30.7% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 20 | 4 | -17.2% | 0.0% | -33.2% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 21 | 4 | -13.8% | 25.0% | -26.7% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 22 | 4 | -14.0% | 50.0% | -28.7% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 23 | 4 | -16.7% | 50.0% | -34.5% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 24 | 4 | -17.1% | 25.0% | -36.5% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 25 | 4 | -14.6% | 50.0% | -36.5% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 26 | 4 | -15.2% | 50.0% | -39.3% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 27 | 4 | -14.1% | 50.0% | -39.3% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 28 | 4 | -13.3% | 25.0% | -37.0% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 29 | 4 | -12.9% | 25.0% | -34.2% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 30 | 4 | -8.3% | 25.0% | -34.3% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 31 | 4 | -8.3% | 50.0% | -35.2% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 32 | 4 | -7.4% | 25.0% | -34.1% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 33 | 4 | -7.0% | 25.0% | -33.1% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 34 | 4 | -6.0% | 25.0% | -33.6% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 35 | 4 | -4.4% | 50.0% | -34.1% |
| DYNAMIC | 10 | inverse_vol | equity_global_sector | 36 | 4 | -4.5% | 50.0% | -35.7% |
| DYNAMIC | 10 | inverse_vol | geographic | 1 | 8 | -2.9% | 37.5% | -2.9% |
| DYNAMIC | 10 | inverse_vol | geographic | 2 | 8 | -1.0% | 37.5% | -2.5% |
| DYNAMIC | 10 | inverse_vol | geographic | 3 | 8 | 1.0% | 62.5% | -2.8% |
| DYNAMIC | 10 | inverse_vol | geographic | 4 | 8 | 4.3% | 62.5% | -2.4% |
| DYNAMIC | 10 | inverse_vol | geographic | 5 | 8 | 2.5% | 62.5% | -2.9% |
| DYNAMIC | 10 | inverse_vol | geographic | 6 | 8 | 3.1% | 62.5% | -1.9% |
| DYNAMIC | 10 | inverse_vol | geographic | 7 | 8 | -0.0% | 62.5% | -4.3% |
| DYNAMIC | 10 | inverse_vol | geographic | 8 | 8 | -3.1% | 37.5% | -5.4% |
| DYNAMIC | 10 | inverse_vol | geographic | 9 | 8 | 0.0% | 50.0% | -4.6% |
| DYNAMIC | 10 | inverse_vol | geographic | 10 | 8 | 0.7% | 50.0% | -7.1% |
| DYNAMIC | 10 | inverse_vol | geographic | 11 | 8 | 1.8% | 50.0% | -8.0% |
| DYNAMIC | 10 | inverse_vol | geographic | 12 | 8 | 2.3% | 50.0% | -10.5% |
| DYNAMIC | 10 | inverse_vol | geographic | 13 | 8 | -1.4% | 37.5% | -14.1% |
| DYNAMIC | 10 | inverse_vol | geographic | 14 | 8 | -0.5% | 37.5% | -14.2% |
| DYNAMIC | 10 | inverse_vol | geographic | 15 | 8 | -2.7% | 25.0% | -17.0% |
| DYNAMIC | 10 | inverse_vol | geographic | 16 | 8 | -1.4% | 37.5% | -19.5% |
| DYNAMIC | 10 | inverse_vol | geographic | 17 | 8 | -2.0% | 37.5% | -23.6% |
| DYNAMIC | 10 | inverse_vol | geographic | 18 | 8 | -2.3% | 37.5% | -26.0% |
| DYNAMIC | 10 | inverse_vol | geographic | 19 | 8 | -1.5% | 37.5% | -26.5% |
| DYNAMIC | 10 | inverse_vol | geographic | 20 | 8 | -1.5% | 25.0% | -27.7% |
| DYNAMIC | 10 | inverse_vol | geographic | 21 | 8 | -0.1% | 25.0% | -28.3% |
| DYNAMIC | 10 | inverse_vol | geographic | 22 | 8 | 2.4% | 50.0% | -29.1% |
| DYNAMIC | 10 | inverse_vol | geographic | 23 | 8 | 3.7% | 62.5% | -30.5% |
| DYNAMIC | 10 | inverse_vol | geographic | 24 | 8 | 7.0% | 50.0% | -28.1% |
| DYNAMIC | 10 | inverse_vol | geographic | 25 | 8 | 9.4% | 50.0% | -27.7% |
| DYNAMIC | 10 | inverse_vol | geographic | 26 | 8 | 10.3% | 62.5% | -27.4% |
| DYNAMIC | 10 | inverse_vol | geographic | 27 | 8 | 9.2% | 50.0% | -30.1% |
| DYNAMIC | 10 | inverse_vol | geographic | 28 | 8 | 12.3% | 50.0% | -29.6% |
| DYNAMIC | 10 | inverse_vol | geographic | 29 | 8 | 12.8% | 50.0% | -27.9% |
| DYNAMIC | 10 | inverse_vol | geographic | 30 | 8 | 13.4% | 50.0% | -28.5% |
| DYNAMIC | 10 | inverse_vol | geographic | 31 | 8 | 15.6% | 62.5% | -24.1% |
| DYNAMIC | 10 | inverse_vol | geographic | 32 | 8 | 16.1% | 62.5% | -24.9% |
| DYNAMIC | 10 | inverse_vol | geographic | 33 | 8 | 17.0% | 62.5% | -22.2% |
| DYNAMIC | 10 | inverse_vol | geographic | 34 | 8 | 15.6% | 50.0% | -21.0% |
| DYNAMIC | 10 | inverse_vol | geographic | 35 | 8 | 14.1% | 50.0% | -21.8% |
| DYNAMIC | 10 | inverse_vol | geographic | 36 | 8 | 13.4% | 62.5% | -21.4% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 1 | 109 | -0.9% | 41.3% | -1.5% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 2 | 108 | 96.0% | 48.1% | 94.4% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 3 | 107 | 703.7% | 47.7% | 700.8% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 4 | 106 | 372.7% | 49.1% | 368.9% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 5 | 105 | 436.5% | 55.2% | 431.9% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 6 | 104 | 211.4% | 58.7% | 205.6% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 7 | 103 | 302.0% | 64.1% | 294.9% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 8 | 102 | 545.1% | 57.8% | 537.1% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 9 | 101 | 436.0% | 59.4% | 427.1% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 10 | 100 | 460.4% | 60.0% | 450.6% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 11 | 99 | 499.1% | 58.6% | 488.1% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 12 | 98 | 380.1% | 55.1% | 368.0% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 13 | 97 | 371.2% | 59.8% | 358.1% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 14 | 96 | 892.1% | 56.2% | 877.8% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 15 | 95 | 756.8% | 61.1% | 740.9% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 16 | 94 | 692.7% | 58.5% | 675.8% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 17 | 93 | 817.8% | 61.3% | 799.7% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 18 | 92 | 835.6% | 59.8% | 816.3% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 19 | 91 | 875.7% | 60.4% | 854.8% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 20 | 90 | 1715.2% | 62.2% | 1692.9% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 21 | 89 | 2047.4% | 62.9% | 2023.8% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 22 | 88 | 2112.1% | 64.8% | 2087.9% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 23 | 87 | 1587.9% | 65.5% | 1563.0% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 24 | 86 | 1536.2% | 72.1% | 1510.3% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 25 | 85 | 626.0% | 70.6% | 599.4% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 26 | 84 | 587.6% | 67.9% | 560.4% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 27 | 83 | 1393.6% | 66.3% | 1365.6% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 28 | 82 | 1113.6% | 67.1% | 1085.2% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 29 | 81 | 605.5% | 67.9% | 576.3% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 30 | 80 | 479.5% | 68.8% | 449.1% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 31 | 79 | 420.6% | 67.1% | 388.6% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 32 | 78 | 535.5% | 62.8% | 502.6% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 33 | 77 | 382.0% | 59.7% | 347.7% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 34 | 76 | 371.1% | 61.8% | 335.6% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 35 | 75 | 434.3% | 62.7% | 397.9% |
| DYNAMIC | 10 | inverse_vol | leveraged_short | 36 | 74 | 519.8% | 67.6% | 482.0% |
| DYNAMIC | 10 | inverse_vol | mixed | 1 | 84 | 37.2% | 54.8% | 35.0% |
| DYNAMIC | 10 | inverse_vol | mixed | 2 | 84 | 9.6% | 54.8% | 6.6% |
| DYNAMIC | 10 | inverse_vol | mixed | 3 | 84 | 9.5% | 53.6% | 5.9% |
| DYNAMIC | 10 | inverse_vol | mixed | 4 | 84 | 8.4% | 52.4% | 3.7% |
| DYNAMIC | 10 | inverse_vol | mixed | 5 | 84 | 8.6% | 50.0% | 2.5% |
| DYNAMIC | 10 | inverse_vol | mixed | 6 | 84 | 7.9% | 48.8% | 0.9% |
| DYNAMIC | 10 | inverse_vol | mixed | 7 | 84 | 8.8% | 47.6% | 0.9% |
| DYNAMIC | 10 | inverse_vol | mixed | 8 | 84 | 10.7% | 54.8% | 1.5% |
| DYNAMIC | 10 | inverse_vol | mixed | 9 | 84 | 11.8% | 58.3% | 1.2% |
| DYNAMIC | 10 | inverse_vol | mixed | 10 | 84 | 39.8% | 60.7% | 28.8% |
| DYNAMIC | 10 | inverse_vol | mixed | 11 | 84 | 13.5% | 59.5% | 1.6% |
| DYNAMIC | 10 | inverse_vol | mixed | 12 | 84 | 43.6% | 59.5% | 31.2% |
| DYNAMIC | 10 | inverse_vol | mixed | 13 | 84 | 41.6% | 60.7% | 28.2% |
| DYNAMIC | 10 | inverse_vol | mixed | 14 | 84 | 11.7% | 54.8% | -2.7% |
| DYNAMIC | 10 | inverse_vol | mixed | 15 | 84 | 18.6% | 50.0% | 3.8% |
| DYNAMIC | 10 | inverse_vol | mixed | 16 | 84 | 19.2% | 48.8% | 3.9% |
| DYNAMIC | 10 | inverse_vol | mixed | 17 | 84 | 16.9% | 46.4% | 0.8% |
| DYNAMIC | 10 | inverse_vol | mixed | 18 | 84 | 21.3% | 48.8% | 4.5% |
| DYNAMIC | 10 | inverse_vol | mixed | 19 | 84 | 19.5% | 45.2% | 2.1% |
| DYNAMIC | 10 | inverse_vol | mixed | 20 | 84 | 21.0% | 41.7% | 3.1% |
| DYNAMIC | 10 | inverse_vol | mixed | 21 | 84 | 21.0% | 45.2% | 2.5% |
| DYNAMIC | 10 | inverse_vol | mixed | 22 | 84 | 23.8% | 50.0% | 4.3% |
| DYNAMIC | 10 | inverse_vol | mixed | 23 | 84 | 25.9% | 52.4% | 5.3% |
| DYNAMIC | 10 | inverse_vol | mixed | 24 | 84 | 28.7% | 52.4% | 7.2% |
| DYNAMIC | 10 | inverse_vol | mixed | 25 | 84 | 27.1% | 51.2% | 4.5% |
| DYNAMIC | 10 | inverse_vol | mixed | 26 | 84 | 34.1% | 56.0% | 10.3% |
| DYNAMIC | 10 | inverse_vol | mixed | 27 | 84 | 34.4% | 56.0% | 9.7% |
| DYNAMIC | 10 | inverse_vol | mixed | 28 | 84 | 64.3% | 54.8% | 38.3% |
| DYNAMIC | 10 | inverse_vol | mixed | 29 | 84 | 34.3% | 53.6% | 7.1% |
| DYNAMIC | 10 | inverse_vol | mixed | 30 | 84 | 35.1% | 48.8% | 7.3% |
| DYNAMIC | 10 | inverse_vol | mixed | 31 | 84 | 67.9% | 53.6% | 39.4% |
| DYNAMIC | 10 | inverse_vol | mixed | 32 | 84 | 111.2% | 52.4% | 81.1% |
| DYNAMIC | 10 | inverse_vol | mixed | 33 | 84 | 73.9% | 52.4% | 43.1% |
| DYNAMIC | 10 | inverse_vol | mixed | 34 | 84 | 76.6% | 56.0% | 44.6% |
| DYNAMIC | 10 | inverse_vol | mixed | 35 | 84 | 73.6% | 57.1% | 40.3% |
| DYNAMIC | 10 | inverse_vol | mixed | 36 | 84 | 66.0% | 58.3% | 32.1% |
| DYNAMIC | 10 | inverse_vol | thematic | 1 | 2 | 0.1% | 50.0% | -3.5% |
| DYNAMIC | 10 | inverse_vol | thematic | 2 | 2 | -0.7% | 0.0% | -7.2% |
| DYNAMIC | 10 | inverse_vol | thematic | 3 | 2 | 1.6% | 50.0% | -6.3% |
| DYNAMIC | 10 | inverse_vol | thematic | 4 | 2 | 3.3% | 100.0% | -5.8% |
| DYNAMIC | 10 | inverse_vol | thematic | 5 | 2 | 1.6% | 50.0% | -9.2% |
| DYNAMIC | 10 | inverse_vol | thematic | 6 | 2 | 0.4% | 50.0% | -9.3% |
| DYNAMIC | 10 | inverse_vol | thematic | 7 | 2 | 2.7% | 50.0% | -7.4% |
| DYNAMIC | 10 | inverse_vol | thematic | 8 | 2 | 5.7% | 100.0% | -6.1% |
| DYNAMIC | 10 | inverse_vol | thematic | 9 | 2 | 8.4% | 100.0% | -4.2% |
| DYNAMIC | 10 | inverse_vol | thematic | 10 | 2 | -0.2% | 50.0% | -12.4% |
| DYNAMIC | 10 | inverse_vol | thematic | 11 | 2 | -5.3% | 0.0% | -13.2% |
| DYNAMIC | 10 | inverse_vol | thematic | 12 | 2 | -4.8% | 0.0% | -12.0% |
| DYNAMIC | 10 | inverse_vol | thematic | 13 | 2 | -9.7% | 0.0% | -13.7% |
| DYNAMIC | 10 | inverse_vol | thematic | 14 | 2 | -15.6% | 0.0% | -15.4% |
| DYNAMIC | 10 | inverse_vol | thematic | 15 | 2 | -19.9% | 0.0% | -15.8% |
| DYNAMIC | 10 | inverse_vol | thematic | 16 | 2 | -19.3% | 0.0% | -14.4% |
| DYNAMIC | 10 | inverse_vol | thematic | 17 | 2 | -16.5% | 0.0% | -12.7% |
| DYNAMIC | 10 | inverse_vol | thematic | 18 | 2 | -21.3% | 0.0% | -11.0% |
| DYNAMIC | 10 | inverse_vol | thematic | 19 | 2 | -25.7% | 0.0% | -13.5% |
| DYNAMIC | 10 | inverse_vol | thematic | 20 | 2 | -25.8% | 0.0% | -20.1% |
| DYNAMIC | 10 | inverse_vol | thematic | 21 | 2 | -26.9% | 0.0% | -22.9% |
| DYNAMIC | 10 | inverse_vol | thematic | 22 | 2 | -24.2% | 0.0% | -21.3% |
| DYNAMIC | 10 | inverse_vol | thematic | 23 | 2 | -20.3% | 0.0% | -19.3% |
| DYNAMIC | 10 | inverse_vol | thematic | 24 | 2 | -20.0% | 0.0% | -18.9% |
| DYNAMIC | 10 | inverse_vol | thematic | 25 | 2 | -19.1% | 0.0% | -20.5% |
| DYNAMIC | 10 | inverse_vol | thematic | 26 | 2 | -16.9% | 0.0% | -18.5% |
| DYNAMIC | 10 | inverse_vol | thematic | 27 | 2 | -13.3% | 0.0% | -17.2% |
| DYNAMIC | 10 | inverse_vol | thematic | 28 | 2 | -9.9% | 0.0% | -18.7% |
| DYNAMIC | 10 | inverse_vol | thematic | 29 | 2 | -10.8% | 0.0% | -20.0% |
| DYNAMIC | 10 | inverse_vol | thematic | 30 | 2 | -15.6% | 0.0% | -20.9% |
| DYNAMIC | 10 | inverse_vol | thematic | 31 | 2 | -20.4% | 0.0% | -22.0% |
| DYNAMIC | 10 | inverse_vol | thematic | 32 | 2 | -18.5% | 0.0% | -23.3% |
| DYNAMIC | 10 | inverse_vol | thematic | 33 | 2 | -13.0% | 0.0% | -24.8% |
| DYNAMIC | 10 | inverse_vol | thematic | 34 | 2 | -12.3% | 0.0% | -26.9% |
| DYNAMIC | 10 | inverse_vol | thematic | 35 | 2 | -8.0% | 0.0% | -25.3% |
| DYNAMIC | 10 | inverse_vol | thematic | 36 | 2 | -3.0% | 0.0% | -24.9% |
| DYNAMIC | 15 | equal | commodity | 1 | 1 | 2.9% | 100.0% | -6.9% |
| DYNAMIC | 15 | equal | commodity | 2 | 1 | 9.1% | 100.0% | -4.9% |
| DYNAMIC | 15 | equal | commodity | 3 | 1 | 23.2% | 100.0% | 11.7% |
| DYNAMIC | 15 | equal | commodity | 4 | 1 | 31.3% | 100.0% | 11.1% |
| DYNAMIC | 15 | equal | commodity | 5 | 1 | 22.8% | 100.0% | 1.4% |
| DYNAMIC | 15 | equal | commodity | 6 | 1 | 37.1% | 100.0% | 11.9% |
| DYNAMIC | 15 | equal | commodity | 7 | 1 | 39.9% | 100.0% | 15.8% |
| DYNAMIC | 15 | equal | commodity | 8 | 1 | 56.2% | 100.0% | 26.1% |
| DYNAMIC | 15 | equal | commodity | 9 | 1 | 40.3% | 100.0% | 12.8% |
| DYNAMIC | 15 | equal | commodity | 10 | 1 | 27.3% | 100.0% | 2.0% |
| DYNAMIC | 15 | equal | commodity | 11 | 1 | 41.5% | 100.0% | 19.0% |
| DYNAMIC | 15 | equal | commodity | 12 | 1 | 50.7% | 100.0% | 37.3% |
| DYNAMIC | 15 | equal | commodity | 13 | 1 | 23.9% | 100.0% | 22.3% |
| DYNAMIC | 15 | equal | commodity | 14 | 1 | 31.8% | 100.0% | 18.8% |
| DYNAMIC | 15 | equal | commodity | 15 | 1 | 31.2% | 100.0% | 19.5% |
| DYNAMIC | 15 | equal | commodity | 16 | 1 | 21.3% | 100.0% | 10.6% |
| DYNAMIC | 15 | equal | commodity | 17 | 1 | 37.7% | 100.0% | 21.0% |
| DYNAMIC | 15 | equal | commodity | 18 | 1 | 38.6% | 100.0% | 16.0% |
| DYNAMIC | 15 | equal | commodity | 19 | 1 | 29.4% | 100.0% | 5.4% |
| DYNAMIC | 15 | equal | commodity | 20 | 1 | 26.8% | 100.0% | 4.3% |
| DYNAMIC | 15 | equal | commodity | 21 | 1 | 21.6% | 100.0% | 10.5% |
| DYNAMIC | 15 | equal | commodity | 22 | 1 | 18.7% | 100.0% | 1.9% |
| DYNAMIC | 15 | equal | commodity | 23 | 1 | 25.0% | 100.0% | 7.3% |
| DYNAMIC | 15 | equal | commodity | 24 | 1 | 29.9% | 100.0% | 8.9% |
| DYNAMIC | 15 | equal | commodity | 25 | 1 | 38.3% | 100.0% | 14.0% |
| DYNAMIC | 15 | equal | commodity | 26 | 1 | 30.1% | 100.0% | 6.5% |
| DYNAMIC | 15 | equal | commodity | 27 | 1 | 33.8% | 100.0% | 8.2% |
| DYNAMIC | 15 | equal | commodity | 28 | 1 | 22.9% | 100.0% | -6.4% |
| DYNAMIC | 15 | equal | commodity | 29 | 1 | 24.3% | 100.0% | -9.8% |
| DYNAMIC | 15 | equal | commodity | 30 | 1 | 20.3% | 100.0% | -13.7% |
| DYNAMIC | 15 | equal | commodity | 31 | 1 | 24.3% | 100.0% | -12.2% |
| DYNAMIC | 15 | equal | commodity | 32 | 1 | 8.1% | 100.0% | -32.2% |
| DYNAMIC | 15 | equal | commodity | 33 | 1 | 3.2% | 100.0% | -36.6% |
| DYNAMIC | 15 | equal | commodity | 34 | 1 | -10.0% | 0.0% | -46.1% |
| DYNAMIC | 15 | equal | commodity | 35 | 1 | -6.1% | 0.0% | -48.5% |
| DYNAMIC | 15 | equal | commodity | 36 | 1 | 2.6% | 100.0% | -36.5% |
| DYNAMIC | 15 | equal | equity_global_sector | 1 | 1 | -1.9% | 0.0% | 4.2% |
| DYNAMIC | 15 | equal | equity_global_sector | 2 | 1 | 1.8% | 100.0% | 1.7% |
| DYNAMIC | 15 | equal | equity_global_sector | 3 | 1 | 6.4% | 100.0% | 6.3% |
| DYNAMIC | 15 | equal | equity_global_sector | 4 | 1 | 7.8% | 100.0% | 9.9% |
| DYNAMIC | 15 | equal | equity_global_sector | 5 | 1 | 12.8% | 100.0% | 12.7% |
| DYNAMIC | 15 | equal | equity_global_sector | 6 | 1 | 12.9% | 100.0% | 10.0% |
| DYNAMIC | 15 | equal | equity_global_sector | 7 | 1 | 17.6% | 100.0% | 12.3% |
| DYNAMIC | 15 | equal | equity_global_sector | 8 | 1 | 17.8% | 100.0% | 8.9% |
| DYNAMIC | 15 | equal | equity_global_sector | 9 | 1 | 28.1% | 100.0% | 20.8% |
| DYNAMIC | 15 | equal | equity_global_sector | 10 | 1 | 26.0% | 100.0% | 26.8% |
| DYNAMIC | 15 | equal | equity_global_sector | 11 | 1 | 12.2% | 100.0% | 26.2% |
| DYNAMIC | 15 | equal | equity_global_sector | 12 | 1 | 11.8% | 100.0% | 17.4% |
| DYNAMIC | 15 | equal | equity_global_sector | 13 | 1 | 10.7% | 100.0% | 11.5% |
| DYNAMIC | 15 | equal | equity_global_sector | 14 | 1 | 8.4% | 100.0% | 6.3% |
| DYNAMIC | 15 | equal | equity_global_sector | 15 | 1 | 9.0% | 100.0% | 1.4% |
| DYNAMIC | 15 | equal | equity_global_sector | 16 | 1 | 11.3% | 100.0% | -2.8% |
| DYNAMIC | 15 | equal | equity_global_sector | 17 | 1 | 13.1% | 100.0% | 2.4% |
| DYNAMIC | 15 | equal | equity_global_sector | 18 | 1 | 11.0% | 100.0% | 2.7% |
| DYNAMIC | 15 | equal | equity_global_sector | 19 | 1 | 15.4% | 100.0% | -5.6% |
| DYNAMIC | 15 | equal | equity_global_sector | 20 | 1 | 13.7% | 100.0% | -12.9% |
| DYNAMIC | 15 | equal | equity_global_sector | 21 | 1 | 14.7% | 100.0% | -11.5% |
| DYNAMIC | 15 | equal | equity_global_sector | 22 | 1 | 15.4% | 100.0% | -13.7% |
| DYNAMIC | 15 | equal | equity_global_sector | 23 | 1 | 28.9% | 100.0% | -3.9% |
| DYNAMIC | 15 | equal | equity_global_sector | 24 | 1 | 34.8% | 100.0% | -3.7% |
| DYNAMIC | 15 | equal | equity_global_sector | 25 | 1 | 30.2% | 100.0% | -10.3% |
| DYNAMIC | 15 | equal | equity_global_sector | 26 | 1 | 35.1% | 100.0% | -7.1% |
| DYNAMIC | 15 | equal | equity_global_sector | 27 | 1 | 37.5% | 100.0% | -6.1% |
| DYNAMIC | 15 | equal | equity_global_sector | 28 | 1 | 38.3% | 100.0% | -8.4% |
| DYNAMIC | 15 | equal | equity_global_sector | 29 | 1 | 28.2% | 100.0% | -12.3% |
| DYNAMIC | 15 | equal | equity_global_sector | 30 | 1 | 34.2% | 100.0% | -13.9% |
| DYNAMIC | 15 | equal | equity_global_sector | 31 | 1 | 34.3% | 100.0% | -10.3% |
| DYNAMIC | 15 | equal | equity_global_sector | 32 | 1 | 44.1% | 100.0% | -6.1% |
| DYNAMIC | 15 | equal | equity_global_sector | 33 | 1 | 41.6% | 100.0% | -1.8% |
| DYNAMIC | 15 | equal | equity_global_sector | 34 | 1 | 41.0% | 100.0% | 2.0% |
| DYNAMIC | 15 | equal | equity_global_sector | 35 | 1 | 48.4% | 100.0% | 6.7% |
| DYNAMIC | 15 | equal | equity_global_sector | 36 | 1 | 51.2% | 100.0% | 20.9% |
| DYNAMIC | 15 | equal | geographic | 1 | 1 | -11.0% | 0.0% | -5.7% |
| DYNAMIC | 15 | equal | geographic | 2 | 1 | -10.1% | 0.0% | -3.6% |
| DYNAMIC | 15 | equal | geographic | 3 | 1 | -0.4% | 0.0% | -0.8% |
| DYNAMIC | 15 | equal | geographic | 4 | 1 | 6.7% | 100.0% | 4.9% |
| DYNAMIC | 15 | equal | geographic | 5 | 1 | 6.0% | 100.0% | 3.9% |
| DYNAMIC | 15 | equal | geographic | 6 | 1 | 13.6% | 100.0% | 11.5% |
| DYNAMIC | 15 | equal | geographic | 7 | 1 | 15.1% | 100.0% | 9.2% |
| DYNAMIC | 15 | equal | geographic | 8 | 1 | 18.9% | 100.0% | 12.6% |
| DYNAMIC | 15 | equal | geographic | 9 | 1 | 22.3% | 100.0% | 15.0% |
| DYNAMIC | 15 | equal | geographic | 10 | 1 | 29.5% | 100.0% | 24.3% |
| DYNAMIC | 15 | equal | geographic | 11 | 1 | 25.7% | 100.0% | 19.3% |
| DYNAMIC | 15 | equal | geographic | 12 | 1 | 28.8% | 100.0% | 20.4% |
| DYNAMIC | 15 | equal | geographic | 13 | 1 | 32.1% | 100.0% | 20.6% |
| DYNAMIC | 15 | equal | geographic | 14 | 1 | 37.1% | 100.0% | 22.7% |
| DYNAMIC | 15 | equal | geographic | 15 | 1 | 33.7% | 100.0% | 17.8% |
| DYNAMIC | 15 | equal | geographic | 16 | 1 | 31.8% | 100.0% | 14.0% |
| DYNAMIC | 15 | equal | geographic | 17 | 1 | 27.0% | 100.0% | 6.6% |
| DYNAMIC | 15 | equal | geographic | 18 | 1 | 22.9% | 100.0% | 1.6% |
| DYNAMIC | 15 | equal | geographic | 19 | 1 | 26.4% | 100.0% | 1.8% |
| DYNAMIC | 15 | equal | geographic | 20 | 1 | 28.7% | 100.0% | 3.6% |
| DYNAMIC | 15 | equal | geographic | 21 | 1 | 31.4% | 100.0% | 4.0% |
| DYNAMIC | 15 | equal | geographic | 22 | 1 | 34.3% | 100.0% | 4.1% |
| DYNAMIC | 15 | equal | geographic | 23 | 1 | 29.8% | 100.0% | -3.0% |
| DYNAMIC | 15 | equal | geographic | 24 | 1 | 37.3% | 100.0% | 2.6% |
| DYNAMIC | 15 | equal | geographic | 25 | 1 | 42.7% | 100.0% | 0.2% |
| DYNAMIC | 15 | equal | geographic | 26 | 1 | 38.3% | 100.0% | 2.2% |
| DYNAMIC | 15 | equal | geographic | 27 | 1 | 33.5% | 100.0% | -0.6% |
| DYNAMIC | 15 | equal | geographic | 28 | 1 | 39.8% | 100.0% | 5.2% |
| DYNAMIC | 15 | equal | geographic | 29 | 1 | 36.4% | 100.0% | 1.2% |
| DYNAMIC | 15 | equal | geographic | 30 | 1 | 30.8% | 100.0% | -3.6% |
| DYNAMIC | 15 | equal | geographic | 31 | 1 | 34.8% | 100.0% | -3.7% |
| DYNAMIC | 15 | equal | geographic | 32 | 1 | 27.5% | 100.0% | -12.0% |
| DYNAMIC | 15 | equal | geographic | 33 | 1 | 32.1% | 100.0% | -8.2% |
| DYNAMIC | 15 | equal | geographic | 34 | 1 | 31.8% | 100.0% | 1.9% |
| DYNAMIC | 15 | equal | geographic | 35 | 1 | 27.5% | 100.0% | -4.5% |
| DYNAMIC | 15 | equal | geographic | 36 | 1 | 18.6% | 100.0% | -3.9% |
| DYNAMIC | 15 | equal | leveraged_short | 1 | 111 | 8.0% | 49.5% | 7.1% |
| DYNAMIC | 15 | equal | leveraged_short | 2 | 110 | 447.0% | 54.5% | 445.2% |
| DYNAMIC | 15 | equal | leveraged_short | 3 | 109 | 1121.0% | 53.2% | 1118.0% |
| DYNAMIC | 15 | equal | leveraged_short | 4 | 108 | 659.4% | 58.3% | 655.6% |
| DYNAMIC | 15 | equal | leveraged_short | 5 | 107 | 645.0% | 61.7% | 640.3% |
| DYNAMIC | 15 | equal | leveraged_short | 6 | 106 | 270.0% | 54.7% | 264.3% |
| DYNAMIC | 15 | equal | leveraged_short | 7 | 105 | 226.1% | 57.1% | 219.5% |
| DYNAMIC | 15 | equal | leveraged_short | 8 | 104 | 304.7% | 56.7% | 297.2% |
| DYNAMIC | 15 | equal | leveraged_short | 9 | 103 | 221.3% | 58.3% | 212.9% |
| DYNAMIC | 15 | equal | leveraged_short | 10 | 102 | 207.2% | 57.8% | 197.6% |
| DYNAMIC | 15 | equal | leveraged_short | 11 | 101 | 246.9% | 58.4% | 235.9% |
| DYNAMIC | 15 | equal | leveraged_short | 12 | 100 | 191.9% | 59.0% | 179.7% |
| DYNAMIC | 15 | equal | leveraged_short | 13 | 99 | 503.3% | 58.6% | 490.0% |
| DYNAMIC | 15 | equal | leveraged_short | 14 | 98 | 1208.0% | 58.2% | 1193.5% |
| DYNAMIC | 15 | equal | leveraged_short | 15 | 97 | 944.2% | 56.7% | 928.5% |
| DYNAMIC | 15 | equal | leveraged_short | 16 | 96 | 889.8% | 58.3% | 872.7% |
| DYNAMIC | 15 | equal | leveraged_short | 17 | 95 | 1060.7% | 55.8% | 1042.1% |
| DYNAMIC | 15 | equal | leveraged_short | 18 | 94 | 1192.5% | 59.6% | 1172.4% |
| DYNAMIC | 15 | equal | leveraged_short | 19 | 93 | 1777.4% | 62.4% | 1755.7% |
| DYNAMIC | 15 | equal | leveraged_short | 20 | 92 | 3251.5% | 62.0% | 3228.3% |
| DYNAMIC | 15 | equal | leveraged_short | 21 | 91 | 3788.0% | 63.7% | 3763.9% |
| DYNAMIC | 15 | equal | leveraged_short | 22 | 90 | 3524.9% | 63.3% | 3499.9% |
| DYNAMIC | 15 | equal | leveraged_short | 23 | 89 | 2728.3% | 61.8% | 2702.4% |
| DYNAMIC | 15 | equal | leveraged_short | 24 | 88 | 2127.6% | 64.8% | 2100.4% |
| DYNAMIC | 15 | equal | leveraged_short | 25 | 87 | 783.6% | 67.8% | 755.4% |
| DYNAMIC | 15 | equal | leveraged_short | 26 | 86 | 1186.5% | 66.3% | 1157.5% |
| DYNAMIC | 15 | equal | leveraged_short | 27 | 85 | 2131.2% | 67.1% | 2101.2% |
| DYNAMIC | 15 | equal | leveraged_short | 28 | 84 | 1391.2% | 69.0% | 1360.4% |
| DYNAMIC | 15 | equal | leveraged_short | 29 | 83 | 546.5% | 66.3% | 514.8% |
| DYNAMIC | 15 | equal | leveraged_short | 30 | 82 | 355.8% | 69.5% | 322.7% |
| DYNAMIC | 15 | equal | leveraged_short | 31 | 81 | 376.0% | 63.0% | 341.8% |
| DYNAMIC | 15 | equal | leveraged_short | 32 | 80 | 416.3% | 63.7% | 381.2% |
| DYNAMIC | 15 | equal | leveraged_short | 33 | 79 | 194.5% | 65.8% | 158.2% |
| DYNAMIC | 15 | equal | leveraged_short | 34 | 78 | 170.2% | 66.7% | 132.8% |
| DYNAMIC | 15 | equal | leveraged_short | 35 | 77 | 182.4% | 66.2% | 143.5% |
| DYNAMIC | 15 | equal | leveraged_short | 36 | 76 | 256.9% | 73.7% | 216.7% |
| DYNAMIC | 15 | equal | mixed | 1 | 99 | 48.0% | 52.5% | 46.7% |
| DYNAMIC | 15 | equal | mixed | 2 | 99 | 46.8% | 56.6% | 44.3% |
| DYNAMIC | 15 | equal | mixed | 3 | 99 | 32.5% | 53.5% | 29.2% |
| DYNAMIC | 15 | equal | mixed | 4 | 99 | 31.7% | 49.5% | 27.2% |
| DYNAMIC | 15 | equal | mixed | 5 | 99 | 39.3% | 51.5% | 33.6% |
| DYNAMIC | 15 | equal | mixed | 6 | 99 | 49.7% | 51.5% | 43.1% |
| DYNAMIC | 15 | equal | mixed | 7 | 99 | 125.9% | 52.5% | 118.4% |
| DYNAMIC | 15 | equal | mixed | 8 | 99 | 151.7% | 58.6% | 143.1% |
| DYNAMIC | 15 | equal | mixed | 9 | 99 | 175.0% | 56.6% | 165.5% |
| DYNAMIC | 15 | equal | mixed | 10 | 99 | 190.1% | 57.6% | 179.6% |
| DYNAMIC | 15 | equal | mixed | 11 | 99 | 143.4% | 60.6% | 132.3% |
| DYNAMIC | 15 | equal | mixed | 12 | 99 | 137.2% | 57.6% | 125.4% |
| DYNAMIC | 15 | equal | mixed | 13 | 99 | 130.5% | 53.5% | 117.7% |
| DYNAMIC | 15 | equal | mixed | 14 | 99 | 131.0% | 52.5% | 117.6% |
| DYNAMIC | 15 | equal | mixed | 15 | 99 | 140.1% | 55.6% | 126.2% |
| DYNAMIC | 15 | equal | mixed | 16 | 99 | 152.4% | 49.5% | 137.8% |
| DYNAMIC | 15 | equal | mixed | 17 | 99 | 170.4% | 48.5% | 155.1% |
| DYNAMIC | 15 | equal | mixed | 18 | 99 | 163.5% | 43.4% | 147.7% |
| DYNAMIC | 15 | equal | mixed | 19 | 99 | 155.8% | 42.4% | 139.7% |
| DYNAMIC | 15 | equal | mixed | 20 | 99 | 161.1% | 43.4% | 144.5% |
| DYNAMIC | 15 | equal | mixed | 21 | 99 | 168.8% | 45.5% | 151.1% |
| DYNAMIC | 15 | equal | mixed | 22 | 99 | 179.2% | 51.5% | 160.6% |
| DYNAMIC | 15 | equal | mixed | 23 | 99 | 165.0% | 51.5% | 145.6% |
| DYNAMIC | 15 | equal | mixed | 24 | 99 | 153.2% | 55.6% | 133.2% |
| DYNAMIC | 15 | equal | mixed | 25 | 99 | 140.4% | 56.6% | 119.8% |
| DYNAMIC | 15 | equal | mixed | 26 | 99 | 152.2% | 57.6% | 130.4% |
| DYNAMIC | 15 | equal | mixed | 27 | 99 | 159.3% | 56.6% | 136.7% |
| DYNAMIC | 15 | equal | mixed | 28 | 99 | 162.1% | 55.6% | 138.6% |
| DYNAMIC | 15 | equal | mixed | 29 | 99 | 179.8% | 55.6% | 155.2% |
| DYNAMIC | 15 | equal | mixed | 30 | 99 | 127.3% | 55.6% | 102.2% |
| DYNAMIC | 15 | equal | mixed | 31 | 99 | 154.3% | 55.6% | 128.4% |
| DYNAMIC | 15 | equal | mixed | 32 | 99 | 171.9% | 56.6% | 144.7% |
| DYNAMIC | 15 | equal | mixed | 33 | 99 | 176.2% | 57.6% | 148.0% |
| DYNAMIC | 15 | equal | mixed | 34 | 99 | 162.3% | 60.6% | 132.7% |
| DYNAMIC | 15 | equal | mixed | 35 | 99 | 158.0% | 63.6% | 127.8% |
| DYNAMIC | 15 | equal | mixed | 36 | 99 | 153.3% | 61.6% | 122.1% |
| DYNAMIC | 15 | inverse_vol | bond | 1 | 1 | -0.3% | 0.0% | 2.4% |
| DYNAMIC | 15 | inverse_vol | bond | 2 | 1 | 1.0% | 100.0% | -1.6% |
| DYNAMIC | 15 | inverse_vol | bond | 3 | 1 | -0.0% | 0.0% | -4.5% |
| DYNAMIC | 15 | inverse_vol | bond | 4 | 1 | 1.2% | 100.0% | 2.3% |
| DYNAMIC | 15 | inverse_vol | bond | 5 | 1 | 2.2% | 100.0% | 1.2% |
| DYNAMIC | 15 | inverse_vol | bond | 6 | 1 | 3.0% | 100.0% | -4.5% |
| DYNAMIC | 15 | inverse_vol | bond | 7 | 1 | 2.8% | 100.0% | -4.5% |
| DYNAMIC | 15 | inverse_vol | bond | 8 | 1 | 6.6% | 100.0% | 9.4% |
| DYNAMIC | 15 | inverse_vol | bond | 9 | 1 | 6.3% | 100.0% | 12.6% |
| DYNAMIC | 15 | inverse_vol | bond | 10 | 1 | 5.1% | 100.0% | 2.6% |
| DYNAMIC | 15 | inverse_vol | bond | 11 | 1 | 8.6% | 100.0% | 10.5% |
| DYNAMIC | 15 | inverse_vol | bond | 12 | 1 | 6.7% | 100.0% | -1.0% |
| DYNAMIC | 15 | inverse_vol | bond | 13 | 1 | 6.2% | 100.0% | -5.5% |
| DYNAMIC | 15 | inverse_vol | bond | 14 | 1 | 5.5% | 100.0% | -3.8% |
| DYNAMIC | 15 | inverse_vol | bond | 15 | 1 | 4.7% | 100.0% | -13.1% |
| DYNAMIC | 15 | inverse_vol | bond | 16 | 1 | 2.9% | 100.0% | -16.2% |
| DYNAMIC | 15 | inverse_vol | bond | 17 | 1 | 3.6% | 100.0% | -19.2% |
| DYNAMIC | 15 | inverse_vol | bond | 18 | 1 | 2.4% | 100.0% | -19.3% |
| DYNAMIC | 15 | inverse_vol | bond | 19 | 1 | 2.4% | 100.0% | -25.2% |
| DYNAMIC | 15 | inverse_vol | bond | 20 | 1 | 4.0% | 100.0% | -21.1% |
| DYNAMIC | 15 | inverse_vol | bond | 21 | 1 | 3.5% | 100.0% | -19.4% |
| DYNAMIC | 15 | inverse_vol | bond | 22 | 1 | 4.8% | 100.0% | -15.3% |
| DYNAMIC | 15 | inverse_vol | bond | 23 | 1 | 9.6% | 100.0% | -1.6% |
| DYNAMIC | 15 | inverse_vol | bond | 24 | 1 | 10.1% | 100.0% | 10.4% |
| DYNAMIC | 15 | inverse_vol | bond | 25 | 1 | 8.4% | 100.0% | -2.5% |
| DYNAMIC | 15 | inverse_vol | bond | 26 | 1 | 6.9% | 100.0% | -2.8% |
| DYNAMIC | 15 | inverse_vol | bond | 27 | 1 | 10.5% | 100.0% | 1.9% |
| DYNAMIC | 15 | inverse_vol | bond | 28 | 1 | 13.7% | 100.0% | -0.9% |
| DYNAMIC | 15 | inverse_vol | bond | 29 | 1 | 14.5% | 100.0% | -5.7% |
| DYNAMIC | 15 | inverse_vol | bond | 30 | 1 | 14.9% | 100.0% | -6.6% |
| DYNAMIC | 15 | inverse_vol | bond | 31 | 1 | 14.9% | 100.0% | -5.3% |
| DYNAMIC | 15 | inverse_vol | bond | 32 | 1 | 16.7% | 100.0% | 7.7% |
| DYNAMIC | 15 | inverse_vol | bond | 33 | 1 | 15.3% | 100.0% | 0.8% |
| DYNAMIC | 15 | inverse_vol | bond | 34 | 1 | 17.2% | 100.0% | 1.7% |
| DYNAMIC | 15 | inverse_vol | bond | 35 | 1 | 18.2% | 100.0% | -0.5% |
| DYNAMIC | 15 | inverse_vol | bond | 36 | 1 | 19.1% | 100.0% | -2.8% |
| DYNAMIC | 15 | inverse_vol | commodity | 1 | 2 | 6.3% | 100.0% | 2.5% |
| DYNAMIC | 15 | inverse_vol | commodity | 2 | 2 | 15.9% | 100.0% | 6.3% |
| DYNAMIC | 15 | inverse_vol | commodity | 3 | 2 | 20.4% | 100.0% | 11.4% |
| DYNAMIC | 15 | inverse_vol | commodity | 4 | 2 | 26.2% | 100.0% | 11.2% |
| DYNAMIC | 15 | inverse_vol | commodity | 5 | 2 | 20.8% | 100.0% | 5.6% |
| DYNAMIC | 15 | inverse_vol | commodity | 6 | 2 | 26.8% | 100.0% | 7.2% |
| DYNAMIC | 15 | inverse_vol | commodity | 7 | 2 | 24.6% | 100.0% | 6.6% |
| DYNAMIC | 15 | inverse_vol | commodity | 8 | 2 | 24.8% | 100.0% | 4.7% |
| DYNAMIC | 15 | inverse_vol | commodity | 9 | 2 | 24.2% | 100.0% | 6.7% |
| DYNAMIC | 15 | inverse_vol | commodity | 10 | 2 | 20.9% | 100.0% | 8.5% |
| DYNAMIC | 15 | inverse_vol | commodity | 11 | 2 | 13.0% | 50.0% | 7.3% |
| DYNAMIC | 15 | inverse_vol | commodity | 12 | 2 | 17.2% | 100.0% | 10.9% |
| DYNAMIC | 15 | inverse_vol | commodity | 13 | 2 | 7.1% | 100.0% | 7.3% |
| DYNAMIC | 15 | inverse_vol | commodity | 14 | 2 | 10.9% | 100.0% | 5.8% |
| DYNAMIC | 15 | inverse_vol | commodity | 15 | 2 | 13.1% | 100.0% | 5.9% |
| DYNAMIC | 15 | inverse_vol | commodity | 16 | 2 | 10.3% | 100.0% | 1.1% |
| DYNAMIC | 15 | inverse_vol | commodity | 17 | 2 | 13.4% | 100.0% | 0.6% |
| DYNAMIC | 15 | inverse_vol | commodity | 18 | 2 | 16.4% | 100.0% | 1.3% |
| DYNAMIC | 15 | inverse_vol | commodity | 19 | 2 | 9.3% | 50.0% | -1.4% |
| DYNAMIC | 15 | inverse_vol | commodity | 20 | 2 | 7.3% | 50.0% | -5.3% |
| DYNAMIC | 15 | inverse_vol | commodity | 21 | 2 | 7.8% | 100.0% | 0.5% |
| DYNAMIC | 15 | inverse_vol | commodity | 22 | 2 | 7.9% | 100.0% | -3.6% |
| DYNAMIC | 15 | inverse_vol | commodity | 23 | 2 | 11.1% | 100.0% | -2.3% |
| DYNAMIC | 15 | inverse_vol | commodity | 24 | 2 | 9.8% | 50.0% | -5.0% |
| DYNAMIC | 15 | inverse_vol | commodity | 25 | 2 | 14.9% | 100.0% | -2.4% |
| DYNAMIC | 15 | inverse_vol | commodity | 26 | 2 | 9.8% | 50.0% | -8.7% |
| DYNAMIC | 15 | inverse_vol | commodity | 27 | 2 | 86.2% | 100.0% | 64.5% |
| DYNAMIC | 15 | inverse_vol | commodity | 28 | 2 | 80.4% | 100.0% | 57.0% |
| DYNAMIC | 15 | inverse_vol | commodity | 29 | 2 | 84.1% | 100.0% | 57.2% |
| DYNAMIC | 15 | inverse_vol | commodity | 30 | 2 | 72.2% | 100.0% | 43.6% |
| DYNAMIC | 15 | inverse_vol | commodity | 31 | 2 | 73.3% | 100.0% | 43.7% |
| DYNAMIC | 15 | inverse_vol | commodity | 32 | 2 | 58.7% | 100.0% | 28.8% |
| DYNAMIC | 15 | inverse_vol | commodity | 33 | 2 | 57.2% | 100.0% | 24.8% |
| DYNAMIC | 15 | inverse_vol | commodity | 34 | 2 | 52.3% | 50.0% | 23.1% |
| DYNAMIC | 15 | inverse_vol | commodity | 35 | 2 | 51.2% | 50.0% | 15.5% |
| DYNAMIC | 15 | inverse_vol | commodity | 36 | 2 | 51.4% | 100.0% | 14.8% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 1 | 6 | -1.6% | 50.0% | 1.6% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 2 | 6 | -2.7% | 33.3% | -3.3% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 3 | 6 | -1.3% | 50.0% | -2.7% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 4 | 6 | -1.2% | 50.0% | -2.6% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 5 | 6 | 11.2% | 66.7% | 6.3% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 6 | 6 | -0.9% | 50.0% | -7.6% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 7 | 6 | 1.7% | 66.7% | -7.1% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 8 | 6 | 1.8% | 66.7% | -8.1% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 9 | 6 | 0.3% | 50.0% | -8.8% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 10 | 6 | -0.7% | 66.7% | -9.3% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 11 | 6 | -0.4% | 66.7% | -6.3% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 12 | 6 | -0.2% | 66.7% | -9.9% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 13 | 6 | -0.9% | 66.7% | -10.3% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 14 | 6 | -3.7% | 50.0% | -14.5% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 15 | 6 | 8.2% | 66.7% | -3.9% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 16 | 6 | 9.8% | 66.7% | -5.3% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 17 | 6 | 10.6% | 66.7% | -4.9% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 18 | 6 | -1.8% | 66.7% | -15.4% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 19 | 6 | 0.3% | 66.7% | -18.3% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 20 | 6 | -1.2% | 66.7% | -22.6% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 21 | 6 | 1.3% | 66.7% | -18.3% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 22 | 6 | 4.4% | 66.7% | -18.8% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 23 | 6 | 6.5% | 66.7% | -18.0% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 24 | 6 | 7.6% | 66.7% | -18.4% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 25 | 6 | 9.9% | 66.7% | -18.9% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 26 | 6 | 12.0% | 66.7% | -16.8% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 27 | 6 | 14.7% | 66.7% | -15.8% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 28 | 6 | 17.2% | 66.7% | -14.4% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 29 | 6 | 16.5% | 66.7% | -10.6% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 30 | 6 | 21.3% | 66.7% | -8.7% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 31 | 6 | 24.8% | 66.7% | -5.8% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 32 | 6 | 29.0% | 66.7% | -3.1% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 33 | 6 | 27.5% | 66.7% | -4.1% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 34 | 6 | 29.5% | 66.7% | -2.8% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 35 | 6 | 31.1% | 66.7% | -2.5% |
| DYNAMIC | 15 | inverse_vol | equity_global_sector | 36 | 6 | 33.2% | 66.7% | -0.9% |
| DYNAMIC | 15 | inverse_vol | geographic | 1 | 3 | -0.8% | 33.3% | -2.2% |
| DYNAMIC | 15 | inverse_vol | geographic | 2 | 3 | 1.5% | 66.7% | 0.8% |
| DYNAMIC | 15 | inverse_vol | geographic | 3 | 3 | -2.2% | 33.3% | -1.9% |
| DYNAMIC | 15 | inverse_vol | geographic | 4 | 3 | 0.1% | 33.3% | -3.1% |
| DYNAMIC | 15 | inverse_vol | geographic | 5 | 3 | 0.0% | 33.3% | -3.2% |
| DYNAMIC | 15 | inverse_vol | geographic | 6 | 3 | 3.0% | 100.0% | -0.2% |
| DYNAMIC | 15 | inverse_vol | geographic | 7 | 3 | 7.6% | 66.7% | 2.4% |
| DYNAMIC | 15 | inverse_vol | geographic | 8 | 3 | 8.7% | 66.7% | 5.7% |
| DYNAMIC | 15 | inverse_vol | geographic | 9 | 3 | 7.8% | 66.7% | 7.4% |
| DYNAMIC | 15 | inverse_vol | geographic | 10 | 3 | 8.0% | 66.7% | 3.5% |
| DYNAMIC | 15 | inverse_vol | geographic | 11 | 3 | 4.2% | 66.7% | -0.4% |
| DYNAMIC | 15 | inverse_vol | geographic | 12 | 3 | 2.0% | 66.7% | -1.1% |
| DYNAMIC | 15 | inverse_vol | geographic | 13 | 3 | -8.7% | 33.3% | -6.7% |
| DYNAMIC | 15 | inverse_vol | geographic | 14 | 3 | -7.3% | 33.3% | -9.2% |
| DYNAMIC | 15 | inverse_vol | geographic | 15 | 3 | -4.9% | 33.3% | -9.7% |
| DYNAMIC | 15 | inverse_vol | geographic | 16 | 3 | -2.7% | 33.3% | -7.6% |
| DYNAMIC | 15 | inverse_vol | geographic | 17 | 3 | -1.3% | 33.3% | -11.7% |
| DYNAMIC | 15 | inverse_vol | geographic | 18 | 3 | -5.4% | 33.3% | -18.2% |
| DYNAMIC | 15 | inverse_vol | geographic | 19 | 3 | -7.0% | 33.3% | -18.2% |
| DYNAMIC | 15 | inverse_vol | geographic | 20 | 3 | -6.8% | 0.0% | -20.3% |
| DYNAMIC | 15 | inverse_vol | geographic | 21 | 3 | -0.1% | 33.3% | -19.7% |
| DYNAMIC | 15 | inverse_vol | geographic | 22 | 3 | 2.8% | 66.7% | -20.8% |
| DYNAMIC | 15 | inverse_vol | geographic | 23 | 3 | 0.2% | 66.7% | -23.9% |
| DYNAMIC | 15 | inverse_vol | geographic | 24 | 3 | 4.0% | 66.7% | -22.9% |
| DYNAMIC | 15 | inverse_vol | geographic | 25 | 3 | 7.8% | 66.7% | -21.0% |
| DYNAMIC | 15 | inverse_vol | geographic | 26 | 3 | 9.2% | 66.7% | -22.9% |
| DYNAMIC | 15 | inverse_vol | geographic | 27 | 3 | 10.8% | 66.7% | -19.3% |
| DYNAMIC | 15 | inverse_vol | geographic | 28 | 3 | 13.7% | 66.7% | -19.9% |
| DYNAMIC | 15 | inverse_vol | geographic | 29 | 3 | 19.2% | 66.7% | -14.4% |
| DYNAMIC | 15 | inverse_vol | geographic | 30 | 3 | 20.6% | 66.7% | -17.0% |
| DYNAMIC | 15 | inverse_vol | geographic | 31 | 3 | 18.8% | 66.7% | -15.2% |
| DYNAMIC | 15 | inverse_vol | geographic | 32 | 3 | 24.2% | 100.0% | -11.5% |
| DYNAMIC | 15 | inverse_vol | geographic | 33 | 3 | 25.4% | 100.0% | -10.6% |
| DYNAMIC | 15 | inverse_vol | geographic | 34 | 3 | 28.6% | 100.0% | -6.5% |
| DYNAMIC | 15 | inverse_vol | geographic | 35 | 3 | 24.8% | 100.0% | -8.3% |
| DYNAMIC | 15 | inverse_vol | geographic | 36 | 3 | 21.7% | 100.0% | -7.5% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 1 | 84 | -0.3% | 45.2% | -1.0% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 2 | 83 | 250.9% | 55.4% | 248.9% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 3 | 82 | 739.3% | 57.3% | 736.0% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 4 | 81 | 431.0% | 56.8% | 426.8% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 5 | 81 | 438.0% | 65.4% | 433.3% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 6 | 80 | 213.2% | 62.5% | 207.1% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 7 | 79 | 145.0% | 64.6% | 137.4% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 8 | 78 | 245.0% | 59.0% | 236.6% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 9 | 77 | 191.2% | 57.1% | 182.2% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 10 | 76 | 200.4% | 61.8% | 190.4% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 11 | 75 | 222.9% | 61.3% | 211.4% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 12 | 74 | 195.2% | 62.2% | 182.6% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 13 | 73 | 312.2% | 57.5% | 298.1% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 14 | 72 | 763.2% | 55.6% | 747.6% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 15 | 71 | 601.9% | 60.6% | 585.3% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 16 | 70 | 570.7% | 60.0% | 552.7% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 17 | 69 | 673.9% | 60.9% | 654.8% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 18 | 68 | 686.7% | 67.6% | 666.1% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 19 | 67 | 959.5% | 55.2% | 937.3% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 20 | 66 | 1873.7% | 60.6% | 1850.2% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 21 | 65 | 2219.2% | 58.5% | 2194.5% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 22 | 64 | 2153.9% | 64.1% | 2128.4% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 23 | 63 | 1653.6% | 65.1% | 1627.5% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 24 | 62 | 1400.8% | 66.1% | 1373.3% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 25 | 61 | 519.5% | 70.5% | 491.4% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 26 | 60 | 667.1% | 68.3% | 638.3% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 27 | 59 | 1359.6% | 71.2% | 1330.1% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 28 | 58 | 933.5% | 65.5% | 904.0% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 29 | 57 | 387.7% | 61.4% | 357.0% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 30 | 56 | 257.0% | 66.1% | 225.4% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 31 | 55 | 237.7% | 61.8% | 204.6% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 32 | 54 | 307.6% | 63.0% | 274.1% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 33 | 53 | 152.3% | 62.3% | 117.0% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 34 | 52 | 157.9% | 65.4% | 121.5% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 35 | 51 | 226.9% | 66.7% | 189.4% |
| DYNAMIC | 15 | inverse_vol | leveraged_short | 36 | 50 | 294.4% | 70.0% | 255.4% |
| DYNAMIC | 15 | inverse_vol | mixed | 1 | 116 | 14.8% | 50.9% | 13.2% |
| DYNAMIC | 15 | inverse_vol | mixed | 2 | 116 | 12.3% | 51.7% | 10.1% |
| DYNAMIC | 15 | inverse_vol | mixed | 3 | 116 | 8.4% | 45.7% | 5.3% |
| DYNAMIC | 15 | inverse_vol | mixed | 4 | 116 | 7.7% | 50.9% | 3.6% |
| DYNAMIC | 15 | inverse_vol | mixed | 5 | 115 | 8.6% | 48.7% | 3.2% |
| DYNAMIC | 15 | inverse_vol | mixed | 6 | 115 | 9.6% | 53.9% | 3.6% |
| DYNAMIC | 15 | inverse_vol | mixed | 7 | 115 | 69.6% | 49.6% | 63.0% |
| DYNAMIC | 15 | inverse_vol | mixed | 8 | 115 | 74.3% | 48.7% | 66.6% |
| DYNAMIC | 15 | inverse_vol | mixed | 9 | 115 | 86.1% | 54.8% | 76.8% |
| DYNAMIC | 15 | inverse_vol | mixed | 10 | 115 | 99.1% | 56.5% | 88.9% |
| DYNAMIC | 15 | inverse_vol | mixed | 11 | 115 | 83.8% | 60.9% | 72.6% |
| DYNAMIC | 15 | inverse_vol | mixed | 12 | 115 | 86.9% | 59.1% | 74.9% |
| DYNAMIC | 15 | inverse_vol | mixed | 13 | 115 | 83.9% | 59.1% | 70.9% |
| DYNAMIC | 15 | inverse_vol | mixed | 14 | 115 | 73.7% | 60.0% | 60.1% |
| DYNAMIC | 15 | inverse_vol | mixed | 15 | 115 | 73.0% | 60.9% | 58.7% |
| DYNAMIC | 15 | inverse_vol | mixed | 16 | 115 | 71.1% | 57.4% | 56.0% |
| DYNAMIC | 15 | inverse_vol | mixed | 17 | 115 | 75.1% | 52.2% | 59.2% |
| DYNAMIC | 15 | inverse_vol | mixed | 18 | 115 | 80.9% | 54.8% | 64.1% |
| DYNAMIC | 15 | inverse_vol | mixed | 19 | 115 | 91.1% | 57.4% | 73.7% |
| DYNAMIC | 15 | inverse_vol | mixed | 20 | 115 | 95.5% | 54.8% | 77.3% |
| DYNAMIC | 15 | inverse_vol | mixed | 21 | 115 | 96.4% | 54.8% | 77.5% |
| DYNAMIC | 15 | inverse_vol | mixed | 22 | 115 | 102.6% | 60.0% | 82.7% |
| DYNAMIC | 15 | inverse_vol | mixed | 23 | 115 | 101.8% | 60.9% | 80.8% |
| DYNAMIC | 15 | inverse_vol | mixed | 24 | 115 | 100.5% | 64.3% | 78.8% |
| DYNAMIC | 15 | inverse_vol | mixed | 25 | 115 | 94.2% | 63.5% | 71.7% |
| DYNAMIC | 15 | inverse_vol | mixed | 26 | 115 | 102.2% | 59.1% | 78.6% |
| DYNAMIC | 15 | inverse_vol | mixed | 27 | 115 | 104.4% | 63.5% | 79.8% |
| DYNAMIC | 15 | inverse_vol | mixed | 28 | 115 | 110.9% | 67.8% | 85.1% |
| DYNAMIC | 15 | inverse_vol | mixed | 29 | 115 | 102.1% | 63.5% | 75.3% |
| DYNAMIC | 15 | inverse_vol | mixed | 30 | 115 | 107.8% | 64.3% | 80.4% |
| DYNAMIC | 15 | inverse_vol | mixed | 31 | 115 | 125.7% | 68.7% | 97.2% |
| DYNAMIC | 15 | inverse_vol | mixed | 32 | 115 | 144.1% | 67.0% | 114.0% |
| DYNAMIC | 15 | inverse_vol | mixed | 33 | 115 | 132.1% | 71.3% | 101.4% |
| DYNAMIC | 15 | inverse_vol | mixed | 34 | 115 | 130.1% | 72.2% | 98.2% |
| DYNAMIC | 15 | inverse_vol | mixed | 35 | 115 | 125.8% | 71.3% | 92.9% |
| DYNAMIC | 15 | inverse_vol | mixed | 36 | 115 | 122.8% | 69.6% | 89.1% |
| DYNAMIC | 15 | inverse_vol | thematic | 1 | 1 | -1.8% | 0.0% | -4.7% |
| DYNAMIC | 15 | inverse_vol | thematic | 2 | 1 | -0.1% | 0.0% | -7.3% |
| DYNAMIC | 15 | inverse_vol | thematic | 3 | 1 | -2.6% | 0.0% | -11.4% |
| DYNAMIC | 15 | inverse_vol | thematic | 4 | 1 | 3.9% | 100.0% | -6.3% |
| DYNAMIC | 15 | inverse_vol | thematic | 5 | 1 | -1.3% | 0.0% | -12.5% |
| DYNAMIC | 15 | inverse_vol | thematic | 6 | 1 | 0.9% | 100.0% | -12.7% |
| DYNAMIC | 15 | inverse_vol | thematic | 7 | 1 | -2.3% | 0.0% | -11.1% |
| DYNAMIC | 15 | inverse_vol | thematic | 8 | 1 | 2.8% | 100.0% | -11.8% |
| DYNAMIC | 15 | inverse_vol | thematic | 9 | 1 | 6.5% | 100.0% | -5.5% |
| DYNAMIC | 15 | inverse_vol | thematic | 10 | 1 | 3.0% | 100.0% | -13.4% |
| DYNAMIC | 15 | inverse_vol | thematic | 11 | 1 | -6.9% | 0.0% | -18.0% |
| DYNAMIC | 15 | inverse_vol | thematic | 12 | 1 | -7.5% | 0.0% | -15.1% |
| DYNAMIC | 15 | inverse_vol | thematic | 13 | 1 | -8.5% | 0.0% | -18.3% |
| DYNAMIC | 15 | inverse_vol | thematic | 14 | 1 | -16.3% | 0.0% | -17.2% |
| DYNAMIC | 15 | inverse_vol | thematic | 15 | 1 | -17.4% | 0.0% | -18.8% |
| DYNAMIC | 15 | inverse_vol | thematic | 16 | 1 | -22.3% | 0.0% | -15.4% |
| DYNAMIC | 15 | inverse_vol | thematic | 17 | 1 | -15.8% | 0.0% | -15.5% |
| DYNAMIC | 15 | inverse_vol | thematic | 18 | 1 | -18.5% | 0.0% | -13.9% |
| DYNAMIC | 15 | inverse_vol | thematic | 19 | 1 | -25.5% | 0.0% | -11.9% |
| DYNAMIC | 15 | inverse_vol | thematic | 20 | 1 | -27.6% | 0.0% | -19.5% |
| DYNAMIC | 15 | inverse_vol | thematic | 21 | 1 | -25.2% | 0.0% | -24.8% |
| DYNAMIC | 15 | inverse_vol | thematic | 22 | 1 | -29.2% | 0.0% | -24.1% |
| DYNAMIC | 15 | inverse_vol | thematic | 23 | 1 | -21.3% | 0.0% | -23.4% |
| DYNAMIC | 15 | inverse_vol | thematic | 24 | 1 | -22.8% | 0.0% | -21.5% |
| DYNAMIC | 15 | inverse_vol | thematic | 25 | 1 | -19.0% | 0.0% | -21.0% |
| DYNAMIC | 15 | inverse_vol | thematic | 26 | 1 | -19.8% | 0.0% | -23.4% |
| DYNAMIC | 15 | inverse_vol | thematic | 27 | 1 | -18.3% | 0.0% | -20.8% |
| DYNAMIC | 15 | inverse_vol | thematic | 28 | 1 | -15.6% | 0.0% | -24.0% |
| DYNAMIC | 15 | inverse_vol | thematic | 29 | 1 | -12.4% | 0.0% | -24.8% |
| DYNAMIC | 15 | inverse_vol | thematic | 30 | 1 | -17.6% | 0.0% | -26.7% |
| DYNAMIC | 15 | inverse_vol | thematic | 31 | 1 | -21.2% | 0.0% | -25.6% |
| DYNAMIC | 15 | inverse_vol | thematic | 32 | 1 | -25.6% | 0.0% | -27.3% |
| DYNAMIC | 15 | inverse_vol | thematic | 33 | 1 | -20.0% | 0.0% | -30.7% |
| DYNAMIC | 15 | inverse_vol | thematic | 34 | 1 | -16.4% | 0.0% | -32.5% |
| DYNAMIC | 15 | inverse_vol | thematic | 35 | 1 | -14.6% | 0.0% | -31.1% |
| DYNAMIC | 15 | inverse_vol | thematic | 36 | 1 | -9.4% | 0.0% | -31.1% |
| DYNAMIC PLUS | 5 | equal | commodity | 1 | 14 | 0.4% | 35.7% | -0.8% |
| DYNAMIC PLUS | 5 | equal | commodity | 2 | 14 | 0.5% | 42.9% | -2.6% |
| DYNAMIC PLUS | 5 | equal | commodity | 3 | 14 | 0.6% | 42.9% | -3.1% |
| DYNAMIC PLUS | 5 | equal | commodity | 4 | 14 | 0.7% | 42.9% | -4.6% |
| DYNAMIC PLUS | 5 | equal | commodity | 5 | 14 | 0.5% | 50.0% | -5.0% |
| DYNAMIC PLUS | 5 | equal | commodity | 6 | 14 | 96.0% | 57.1% | 90.1% |
| DYNAMIC PLUS | 5 | equal | commodity | 7 | 14 | 1.8% | 57.1% | -5.6% |
| DYNAMIC PLUS | 5 | equal | commodity | 8 | 14 | -1.9% | 42.9% | -8.0% |
| DYNAMIC PLUS | 5 | equal | commodity | 9 | 14 | -0.2% | 57.1% | -7.6% |
| DYNAMIC PLUS | 5 | equal | commodity | 10 | 14 | -1.1% | 57.1% | -8.7% |
| DYNAMIC PLUS | 5 | equal | commodity | 11 | 14 | -1.3% | 57.1% | -9.2% |
| DYNAMIC PLUS | 5 | equal | commodity | 12 | 14 | 0.1% | 57.1% | -8.7% |
| DYNAMIC PLUS | 5 | equal | commodity | 13 | 14 | -0.5% | 57.1% | -9.9% |
| DYNAMIC PLUS | 5 | equal | commodity | 14 | 14 | -2.2% | 50.0% | -11.0% |
| DYNAMIC PLUS | 5 | equal | commodity | 15 | 14 | -2.3% | 57.1% | -13.2% |
| DYNAMIC PLUS | 5 | equal | commodity | 16 | 14 | 97.5% | 57.1% | 86.8% |
| DYNAMIC PLUS | 5 | equal | commodity | 17 | 14 | 93.2% | 57.1% | 80.9% |
| DYNAMIC PLUS | 5 | equal | commodity | 18 | 14 | 98.2% | 57.1% | 86.1% |
| DYNAMIC PLUS | 5 | equal | commodity | 19 | 14 | -10.1% | 35.7% | -21.5% |
| DYNAMIC PLUS | 5 | equal | commodity | 20 | 14 | -11.2% | 28.6% | -22.6% |
| DYNAMIC PLUS | 5 | equal | commodity | 21 | 14 | -12.1% | 28.6% | -23.9% |
| DYNAMIC PLUS | 5 | equal | commodity | 22 | 14 | -11.8% | 14.3% | -23.4% |
| DYNAMIC PLUS | 5 | equal | commodity | 23 | 14 | -14.6% | 14.3% | -27.0% |
| DYNAMIC PLUS | 5 | equal | commodity | 24 | 14 | -16.1% | 7.1% | -28.1% |
| DYNAMIC PLUS | 5 | equal | commodity | 25 | 14 | -17.3% | 14.3% | -29.0% |
| DYNAMIC PLUS | 5 | equal | commodity | 26 | 14 | -17.8% | 14.3% | -29.5% |
| DYNAMIC PLUS | 5 | equal | commodity | 27 | 14 | -19.3% | 7.1% | -31.3% |
| DYNAMIC PLUS | 5 | equal | commodity | 28 | 14 | -20.3% | 7.1% | -31.8% |
| DYNAMIC PLUS | 5 | equal | commodity | 29 | 14 | -20.8% | 7.1% | -32.9% |
| DYNAMIC PLUS | 5 | equal | commodity | 30 | 14 | -23.0% | 7.1% | -36.4% |
| DYNAMIC PLUS | 5 | equal | commodity | 31 | 14 | -23.0% | 14.3% | -38.3% |
| DYNAMIC PLUS | 5 | equal | commodity | 32 | 14 | -25.4% | 0.0% | -42.0% |
| DYNAMIC PLUS | 5 | equal | commodity | 33 | 14 | -24.9% | 7.1% | -42.1% |
| DYNAMIC PLUS | 5 | equal | commodity | 34 | 14 | -24.4% | 7.1% | -42.4% |
| DYNAMIC PLUS | 5 | equal | commodity | 35 | 14 | -24.5% | 7.1% | -44.3% |
| DYNAMIC PLUS | 5 | equal | commodity | 36 | 14 | -24.0% | 14.3% | -45.1% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 1 | 4 | -4.2% | 25.0% | -2.2% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 2 | 4 | -7.0% | 25.0% | -4.0% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 3 | 4 | -4.8% | 25.0% | -4.9% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 4 | 4 | -9.9% | 25.0% | -13.6% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 5 | 4 | -8.0% | 25.0% | -16.4% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 6 | 4 | -6.2% | 50.0% | -15.9% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 7 | 4 | -6.7% | 50.0% | -15.5% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 8 | 4 | -3.5% | 75.0% | -17.3% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 9 | 4 | -1.5% | 50.0% | -18.1% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 10 | 4 | -0.5% | 50.0% | -18.8% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 11 | 4 | -5.3% | 50.0% | -24.8% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 12 | 4 | -6.5% | 50.0% | -29.0% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 13 | 4 | -10.8% | 50.0% | -32.9% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 14 | 4 | -11.9% | 50.0% | -32.1% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 15 | 4 | -9.6% | 50.0% | -31.2% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 16 | 4 | -13.5% | 25.0% | -31.9% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 17 | 4 | -17.1% | 25.0% | -36.1% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 18 | 4 | -17.7% | 25.0% | -38.2% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 19 | 4 | -20.5% | 0.0% | -39.8% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 20 | 4 | -22.4% | 0.0% | -44.3% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 21 | 4 | -19.7% | 0.0% | -38.4% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 22 | 4 | -18.7% | 0.0% | -41.4% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 23 | 4 | -19.5% | 0.0% | -40.2% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 24 | 4 | -23.1% | 0.0% | -45.0% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 25 | 4 | -23.1% | 0.0% | -42.0% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 26 | 4 | -21.6% | 0.0% | -37.6% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 27 | 4 | -19.6% | 0.0% | -35.9% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 28 | 4 | -21.4% | 0.0% | -43.9% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 29 | 4 | -22.3% | 0.0% | -42.8% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 30 | 4 | -23.8% | 0.0% | -46.0% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 31 | 4 | -21.8% | 0.0% | -42.4% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 32 | 4 | -20.4% | 0.0% | -41.7% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 33 | 4 | -17.2% | 25.0% | -41.7% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 34 | 4 | -17.8% | 50.0% | -44.1% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 35 | 4 | -17.6% | 50.0% | -45.8% |
| DYNAMIC PLUS | 5 | equal | equity_global_sector | 36 | 4 | -18.2% | 50.0% | -49.5% |
| DYNAMIC PLUS | 5 | equal | geographic | 1 | 10 | -1.4% | 40.0% | -2.7% |
| DYNAMIC PLUS | 5 | equal | geographic | 2 | 10 | 1.2% | 40.0% | -1.0% |
| DYNAMIC PLUS | 5 | equal | geographic | 3 | 10 | 1.3% | 60.0% | -1.8% |
| DYNAMIC PLUS | 5 | equal | geographic | 4 | 10 | 2.2% | 70.0% | -2.7% |
| DYNAMIC PLUS | 5 | equal | geographic | 5 | 10 | 1233.8% | 70.0% | 1227.9% |
| DYNAMIC PLUS | 5 | equal | geographic | 6 | 10 | 5.6% | 60.0% | -1.7% |
| DYNAMIC PLUS | 5 | equal | geographic | 7 | 10 | 5.4% | 70.0% | -1.7% |
| DYNAMIC PLUS | 5 | equal | geographic | 8 | 10 | 1.8% | 60.0% | -5.7% |
| DYNAMIC PLUS | 5 | equal | geographic | 9 | 10 | 5.5% | 50.0% | -4.2% |
| DYNAMIC PLUS | 5 | equal | geographic | 10 | 10 | 8.3% | 60.0% | -3.9% |
| DYNAMIC PLUS | 5 | equal | geographic | 11 | 10 | 9.1% | 60.0% | -4.4% |
| DYNAMIC PLUS | 5 | equal | geographic | 12 | 10 | 7.2% | 50.0% | -7.5% |
| DYNAMIC PLUS | 5 | equal | geographic | 13 | 10 | 6.0% | 40.0% | -9.6% |
| DYNAMIC PLUS | 5 | equal | geographic | 14 | 10 | 6.5% | 50.0% | -9.3% |
| DYNAMIC PLUS | 5 | equal | geographic | 15 | 10 | 1338.4% | 50.0% | 1322.7% |
| DYNAMIC PLUS | 5 | equal | geographic | 16 | 10 | 1325.7% | 50.0% | 1307.8% |
| DYNAMIC PLUS | 5 | equal | geographic | 17 | 10 | 1395.2% | 50.0% | 1374.8% |
| DYNAMIC PLUS | 5 | equal | geographic | 18 | 10 | 7.0% | 60.0% | -15.4% |
| DYNAMIC PLUS | 5 | equal | geographic | 19 | 10 | 4.5% | 60.0% | -17.1% |
| DYNAMIC PLUS | 5 | equal | geographic | 20 | 10 | 6.4% | 50.0% | -15.1% |
| DYNAMIC PLUS | 5 | equal | geographic | 21 | 10 | 11.9% | 50.0% | -12.8% |
| DYNAMIC PLUS | 5 | equal | geographic | 22 | 10 | 12.8% | 60.0% | -13.4% |
| DYNAMIC PLUS | 5 | equal | geographic | 23 | 10 | 13.5% | 60.0% | -16.0% |
| DYNAMIC PLUS | 5 | equal | geographic | 24 | 10 | 19.3% | 70.0% | -12.3% |
| DYNAMIC PLUS | 5 | equal | geographic | 25 | 10 | 22.1% | 70.0% | -12.5% |
| DYNAMIC PLUS | 5 | equal | geographic | 26 | 10 | 18.5% | 70.0% | -14.7% |
| DYNAMIC PLUS | 5 | equal | geographic | 27 | 10 | 23.5% | 80.0% | -12.2% |
| DYNAMIC PLUS | 5 | equal | geographic | 28 | 10 | 23.5% | 70.0% | -11.4% |
| DYNAMIC PLUS | 5 | equal | geographic | 29 | 10 | 21.6% | 60.0% | -15.1% |
| DYNAMIC PLUS | 5 | equal | geographic | 30 | 10 | 24.4% | 60.0% | -13.5% |
| DYNAMIC PLUS | 5 | equal | geographic | 31 | 10 | 28.3% | 60.0% | -9.7% |
| DYNAMIC PLUS | 5 | equal | geographic | 32 | 10 | 30.1% | 80.0% | -10.8% |
| DYNAMIC PLUS | 5 | equal | geographic | 33 | 10 | 30.7% | 80.0% | -7.0% |
| DYNAMIC PLUS | 5 | equal | geographic | 34 | 10 | 33.1% | 70.0% | -5.1% |
| DYNAMIC PLUS | 5 | equal | geographic | 35 | 10 | 29.5% | 70.0% | -7.6% |
| DYNAMIC PLUS | 5 | equal | geographic | 36 | 10 | 26.0% | 70.0% | -11.4% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 1 | 140 | 1.3% | 48.6% | 0.5% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 2 | 139 | 37.3% | 47.5% | 35.6% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 3 | 138 | 1908.9% | 50.0% | 1906.1% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 4 | 137 | 870.0% | 45.3% | 866.8% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 5 | 136 | 1134.3% | 45.6% | 1130.1% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 6 | 135 | 446.5% | 45.2% | 441.3% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 7 | 134 | 547.5% | 49.3% | 541.4% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 8 | 133 | 1019.5% | 45.9% | 1012.0% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 9 | 132 | 787.7% | 53.0% | 779.5% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 10 | 131 | 810.6% | 48.1% | 801.5% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 11 | 130 | 884.6% | 50.8% | 874.4% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 12 | 129 | 644.3% | 49.6% | 633.3% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 13 | 128 | 611.4% | 51.6% | 599.3% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 14 | 127 | 2226.6% | 48.0% | 2213.2% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 15 | 126 | 1736.4% | 47.6% | 1721.5% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 16 | 125 | 1509.4% | 47.2% | 1493.1% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 17 | 124 | 1877.5% | 46.0% | 1860.2% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 18 | 123 | 1902.6% | 44.7% | 1884.1% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 19 | 122 | 2094.2% | 44.3% | 2073.9% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 20 | 121 | 4638.3% | 49.6% | 4616.5% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 21 | 120 | 5515.2% | 50.0% | 5492.2% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 22 | 119 | 5621.3% | 50.4% | 5597.2% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 23 | 118 | 4048.0% | 50.8% | 4023.2% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 24 | 117 | 3936.4% | 50.4% | 3910.3% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 25 | 116 | 1292.1% | 54.3% | 1265.0% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 26 | 115 | 1234.3% | 52.2% | 1206.1% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 27 | 114 | 3579.2% | 53.5% | 3550.1% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 28 | 113 | 2654.5% | 52.2% | 2624.7% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 29 | 112 | 1173.4% | 52.7% | 1142.8% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 30 | 111 | 893.1% | 53.2% | 861.4% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 31 | 110 | 829.7% | 48.2% | 797.0% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 32 | 109 | 1122.9% | 47.7% | 1088.9% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 33 | 108 | 707.7% | 50.0% | 672.3% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 34 | 107 | 683.8% | 47.7% | 647.2% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 35 | 106 | 756.3% | 50.0% | 718.8% |
| DYNAMIC PLUS | 5 | equal | leveraged_short | 36 | 105 | 968.1% | 53.3% | 929.8% |
| DYNAMIC PLUS | 5 | equal | mixed | 1 | 42 | 131.9% | 50.0% | 129.9% |
| DYNAMIC PLUS | 5 | equal | mixed | 2 | 42 | 0.3% | 50.0% | -3.2% |
| DYNAMIC PLUS | 5 | equal | mixed | 3 | 42 | 0.6% | 45.2% | -3.7% |
| DYNAMIC PLUS | 5 | equal | mixed | 4 | 42 | 2.8% | 52.4% | -3.5% |
| DYNAMIC PLUS | 5 | equal | mixed | 5 | 42 | 2.3% | 50.0% | -5.0% |
| DYNAMIC PLUS | 5 | equal | mixed | 6 | 42 | 2.2% | 47.6% | -6.1% |
| DYNAMIC PLUS | 5 | equal | mixed | 7 | 42 | 3.0% | 47.6% | -7.1% |
| DYNAMIC PLUS | 5 | equal | mixed | 8 | 42 | 4.2% | 40.5% | -5.8% |
| DYNAMIC PLUS | 5 | equal | mixed | 9 | 42 | 4.9% | 54.8% | -5.9% |
| DYNAMIC PLUS | 5 | equal | mixed | 10 | 42 | 138.9% | 52.4% | 127.0% |
| DYNAMIC PLUS | 5 | equal | mixed | 11 | 42 | 6.0% | 52.4% | -6.5% |
| DYNAMIC PLUS | 5 | equal | mixed | 12 | 42 | 159.3% | 52.4% | 145.2% |
| DYNAMIC PLUS | 5 | equal | mixed | 13 | 42 | 153.2% | 52.4% | 138.4% |
| DYNAMIC PLUS | 5 | equal | mixed | 14 | 42 | 5.9% | 47.6% | -10.1% |
| DYNAMIC PLUS | 5 | equal | mixed | 15 | 42 | 4.3% | 45.2% | -11.1% |
| DYNAMIC PLUS | 5 | equal | mixed | 16 | 42 | 2.8% | 35.7% | -13.3% |
| DYNAMIC PLUS | 5 | equal | mixed | 17 | 42 | 1.5% | 40.5% | -15.9% |
| DYNAMIC PLUS | 5 | equal | mixed | 18 | 42 | 1.7% | 35.7% | -15.8% |
| DYNAMIC PLUS | 5 | equal | mixed | 19 | 42 | 1.1% | 31.0% | -17.3% |
| DYNAMIC PLUS | 5 | equal | mixed | 20 | 42 | 3.1% | 35.7% | -14.9% |
| DYNAMIC PLUS | 5 | equal | mixed | 21 | 42 | 20.3% | 35.7% | 2.2% |
| DYNAMIC PLUS | 5 | equal | mixed | 22 | 42 | 19.8% | 33.3% | 1.0% |
| DYNAMIC PLUS | 5 | equal | mixed | 23 | 42 | 20.1% | 35.7% | 0.1% |
| DYNAMIC PLUS | 5 | equal | mixed | 24 | 42 | 20.5% | 35.7% | 0.8% |
| DYNAMIC PLUS | 5 | equal | mixed | 25 | 42 | 18.0% | 35.7% | -3.0% |
| DYNAMIC PLUS | 5 | equal | mixed | 26 | 42 | 21.6% | 35.7% | -0.8% |
| DYNAMIC PLUS | 5 | equal | mixed | 27 | 42 | 42.1% | 40.5% | 18.7% |
| DYNAMIC PLUS | 5 | equal | mixed | 28 | 42 | 189.6% | 42.9% | 164.6% |
| DYNAMIC PLUS | 5 | equal | mixed | 29 | 42 | 39.7% | 42.9% | 13.8% |
| DYNAMIC PLUS | 5 | equal | mixed | 30 | 42 | 38.8% | 42.9% | 12.9% |
| DYNAMIC PLUS | 5 | equal | mixed | 31 | 42 | 39.7% | 40.5% | 12.2% |
| DYNAMIC PLUS | 5 | equal | mixed | 32 | 42 | 194.6% | 47.6% | 166.8% |
| DYNAMIC PLUS | 5 | equal | mixed | 33 | 42 | 33.5% | 45.2% | 4.4% |
| DYNAMIC PLUS | 5 | equal | mixed | 34 | 42 | 29.9% | 47.6% | 0.1% |
| DYNAMIC PLUS | 5 | equal | mixed | 35 | 42 | 30.2% | 47.6% | -1.1% |
| DYNAMIC PLUS | 5 | equal | mixed | 36 | 42 | 29.1% | 50.0% | -3.2% |
| DYNAMIC PLUS | 5 | equal | thematic | 1 | 3 | 1.5% | 33.3% | -1.8% |
| DYNAMIC PLUS | 5 | equal | thematic | 2 | 3 | 3.9% | 66.7% | -1.7% |
| DYNAMIC PLUS | 5 | equal | thematic | 3 | 3 | 0.4% | 33.3% | -8.0% |
| DYNAMIC PLUS | 5 | equal | thematic | 4 | 3 | -1.1% | 66.7% | -11.5% |
| DYNAMIC PLUS | 5 | equal | thematic | 5 | 3 | 2.3% | 100.0% | -10.5% |
| DYNAMIC PLUS | 5 | equal | thematic | 6 | 3 | 1.5% | 33.3% | -12.9% |
| DYNAMIC PLUS | 5 | equal | thematic | 7 | 3 | 3.6% | 100.0% | -10.6% |
| DYNAMIC PLUS | 5 | equal | thematic | 8 | 3 | 6.5% | 66.7% | -8.4% |
| DYNAMIC PLUS | 5 | equal | thematic | 9 | 3 | 10.4% | 100.0% | -6.5% |
| DYNAMIC PLUS | 5 | equal | thematic | 10 | 3 | 7.8% | 100.0% | -7.9% |
| DYNAMIC PLUS | 5 | equal | thematic | 11 | 3 | 2.5% | 66.7% | -15.0% |
| DYNAMIC PLUS | 5 | equal | thematic | 12 | 3 | -1.6% | 33.3% | -15.2% |
| DYNAMIC PLUS | 5 | equal | thematic | 13 | 3 | -2.6% | 33.3% | -17.3% |
| DYNAMIC PLUS | 5 | equal | thematic | 14 | 3 | -10.2% | 0.0% | -20.8% |
| DYNAMIC PLUS | 5 | equal | thematic | 15 | 3 | -16.4% | 0.0% | -22.9% |
| DYNAMIC PLUS | 5 | equal | thematic | 16 | 3 | -20.8% | 0.0% | -25.4% |
| DYNAMIC PLUS | 5 | equal | thematic | 17 | 3 | -21.6% | 0.0% | -22.5% |
| DYNAMIC PLUS | 5 | equal | thematic | 18 | 3 | -20.3% | 0.0% | -22.1% |
| DYNAMIC PLUS | 5 | equal | thematic | 19 | 3 | -24.3% | 0.0% | -18.7% |
| DYNAMIC PLUS | 5 | equal | thematic | 20 | 3 | -25.5% | 0.0% | -21.1% |
| DYNAMIC PLUS | 5 | equal | thematic | 21 | 3 | -26.7% | 0.0% | -25.1% |
| DYNAMIC PLUS | 5 | equal | thematic | 22 | 3 | -30.0% | 0.0% | -26.4% |
| DYNAMIC PLUS | 5 | equal | thematic | 23 | 3 | -30.0% | 0.0% | -29.1% |
| DYNAMIC PLUS | 5 | equal | thematic | 24 | 3 | -28.9% | 0.0% | -32.0% |
| DYNAMIC PLUS | 5 | equal | thematic | 25 | 3 | -30.4% | 0.0% | -31.9% |
| DYNAMIC PLUS | 5 | equal | thematic | 26 | 3 | -30.3% | 0.0% | -36.0% |
| DYNAMIC PLUS | 5 | equal | thematic | 27 | 3 | -30.0% | 0.0% | -34.6% |
| DYNAMIC PLUS | 5 | equal | thematic | 28 | 3 | -26.7% | 0.0% | -34.1% |
| DYNAMIC PLUS | 5 | equal | thematic | 29 | 3 | -25.9% | 0.0% | -37.1% |
| DYNAMIC PLUS | 5 | equal | thematic | 30 | 3 | -25.3% | 0.0% | -36.4% |
| DYNAMIC PLUS | 5 | equal | thematic | 31 | 3 | -28.7% | 0.0% | -39.3% |
| DYNAMIC PLUS | 5 | equal | thematic | 32 | 3 | -30.8% | 0.0% | -40.3% |
| DYNAMIC PLUS | 5 | equal | thematic | 33 | 3 | -31.5% | 0.0% | -41.9% |
| DYNAMIC PLUS | 5 | equal | thematic | 34 | 3 | -27.5% | 0.0% | -41.1% |
| DYNAMIC PLUS | 5 | equal | thematic | 35 | 3 | -27.1% | 0.0% | -41.7% |
| DYNAMIC PLUS | 5 | equal | thematic | 36 | 3 | -24.4% | 0.0% | -44.1% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 1 | 14 | 0.4% | 35.7% | -0.8% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 2 | 14 | 0.5% | 42.9% | -2.6% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 3 | 14 | 0.6% | 42.9% | -3.1% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 4 | 14 | 0.7% | 42.9% | -4.6% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 5 | 14 | 0.5% | 50.0% | -5.0% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 6 | 14 | 96.0% | 57.1% | 90.1% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 7 | 14 | 1.8% | 57.1% | -5.6% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 8 | 14 | -1.9% | 42.9% | -8.0% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 9 | 14 | -0.2% | 57.1% | -7.6% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 10 | 14 | -1.1% | 57.1% | -8.7% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 11 | 14 | -1.3% | 57.1% | -9.2% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 12 | 14 | 0.1% | 57.1% | -8.7% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 13 | 14 | -0.5% | 57.1% | -9.9% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 14 | 14 | -2.2% | 50.0% | -11.0% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 15 | 14 | -2.3% | 57.1% | -13.2% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 16 | 14 | 97.5% | 57.1% | 86.8% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 17 | 14 | 93.2% | 57.1% | 80.9% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 18 | 14 | 98.2% | 57.1% | 86.1% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 19 | 14 | -10.1% | 35.7% | -21.5% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 20 | 14 | -11.2% | 28.6% | -22.6% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 21 | 14 | -12.1% | 28.6% | -23.9% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 22 | 14 | -11.8% | 14.3% | -23.4% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 23 | 14 | -14.6% | 14.3% | -27.0% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 24 | 14 | -16.1% | 7.1% | -28.1% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 25 | 14 | -17.3% | 14.3% | -29.0% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 26 | 14 | -17.8% | 14.3% | -29.5% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 27 | 14 | -19.3% | 7.1% | -31.3% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 28 | 14 | -20.3% | 7.1% | -31.8% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 29 | 14 | -20.8% | 7.1% | -32.9% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 30 | 14 | -23.0% | 7.1% | -36.4% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 31 | 14 | -23.0% | 14.3% | -38.3% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 32 | 14 | -25.4% | 0.0% | -42.0% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 33 | 14 | -24.9% | 7.1% | -42.1% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 34 | 14 | -24.4% | 7.1% | -42.4% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 35 | 14 | -24.5% | 7.1% | -44.3% |
| DYNAMIC PLUS | 5 | inverse_vol | commodity | 36 | 14 | -24.0% | 14.3% | -45.1% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 1 | 4 | -4.2% | 25.0% | -2.2% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 2 | 4 | -7.0% | 25.0% | -4.0% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 3 | 4 | -4.8% | 25.0% | -4.9% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 4 | 4 | -9.9% | 25.0% | -13.6% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 5 | 4 | -8.0% | 25.0% | -16.4% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 6 | 4 | -6.2% | 50.0% | -15.9% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 7 | 4 | -6.7% | 50.0% | -15.5% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 8 | 4 | -3.5% | 75.0% | -17.3% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 9 | 4 | -1.5% | 50.0% | -18.1% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 10 | 4 | -0.5% | 50.0% | -18.8% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 11 | 4 | -5.3% | 50.0% | -24.8% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 12 | 4 | -6.5% | 50.0% | -29.0% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 13 | 4 | -10.8% | 50.0% | -32.9% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 14 | 4 | -11.9% | 50.0% | -32.1% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 15 | 4 | -9.6% | 50.0% | -31.2% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 16 | 4 | -13.5% | 25.0% | -31.9% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 17 | 4 | -17.1% | 25.0% | -36.1% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 18 | 4 | -17.7% | 25.0% | -38.2% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 19 | 4 | -20.5% | 0.0% | -39.8% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 20 | 4 | -22.4% | 0.0% | -44.3% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 21 | 4 | -19.7% | 0.0% | -38.4% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 22 | 4 | -18.7% | 0.0% | -41.4% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 23 | 4 | -19.5% | 0.0% | -40.2% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 24 | 4 | -23.1% | 0.0% | -45.0% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 25 | 4 | -23.1% | 0.0% | -42.0% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 26 | 4 | -21.6% | 0.0% | -37.6% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 27 | 4 | -19.6% | 0.0% | -35.9% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 28 | 4 | -21.4% | 0.0% | -43.9% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 29 | 4 | -22.3% | 0.0% | -42.8% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 30 | 4 | -23.8% | 0.0% | -46.0% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 31 | 4 | -21.8% | 0.0% | -42.4% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 32 | 4 | -20.4% | 0.0% | -41.7% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 33 | 4 | -17.2% | 25.0% | -41.7% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 34 | 4 | -17.8% | 50.0% | -44.1% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 35 | 4 | -17.6% | 50.0% | -45.8% |
| DYNAMIC PLUS | 5 | inverse_vol | equity_global_sector | 36 | 4 | -18.2% | 50.0% | -49.5% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 1 | 10 | -1.4% | 40.0% | -2.7% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 2 | 10 | 1.2% | 40.0% | -1.0% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 3 | 10 | 1.3% | 60.0% | -1.8% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 4 | 10 | 2.2% | 70.0% | -2.7% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 5 | 10 | 1233.8% | 70.0% | 1227.9% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 6 | 10 | 5.6% | 60.0% | -1.7% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 7 | 10 | 5.4% | 70.0% | -1.7% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 8 | 10 | 1.8% | 60.0% | -5.7% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 9 | 10 | 5.5% | 50.0% | -4.2% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 10 | 10 | 8.3% | 60.0% | -3.9% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 11 | 10 | 9.1% | 60.0% | -4.4% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 12 | 10 | 7.2% | 50.0% | -7.5% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 13 | 10 | 6.0% | 40.0% | -9.6% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 14 | 10 | 6.5% | 50.0% | -9.3% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 15 | 10 | 1338.4% | 50.0% | 1322.7% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 16 | 10 | 1325.7% | 50.0% | 1307.8% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 17 | 10 | 1395.2% | 50.0% | 1374.8% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 18 | 10 | 7.0% | 60.0% | -15.4% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 19 | 10 | 4.5% | 60.0% | -17.1% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 20 | 10 | 6.4% | 50.0% | -15.1% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 21 | 10 | 11.9% | 50.0% | -12.8% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 22 | 10 | 12.8% | 60.0% | -13.4% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 23 | 10 | 13.5% | 60.0% | -16.0% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 24 | 10 | 19.3% | 70.0% | -12.3% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 25 | 10 | 22.1% | 70.0% | -12.5% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 26 | 10 | 18.5% | 70.0% | -14.7% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 27 | 10 | 23.5% | 80.0% | -12.2% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 28 | 10 | 23.5% | 70.0% | -11.4% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 29 | 10 | 21.6% | 60.0% | -15.1% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 30 | 10 | 24.4% | 60.0% | -13.5% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 31 | 10 | 28.3% | 60.0% | -9.7% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 32 | 10 | 30.1% | 80.0% | -10.8% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 33 | 10 | 30.7% | 80.0% | -7.0% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 34 | 10 | 33.1% | 70.0% | -5.1% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 35 | 10 | 29.5% | 70.0% | -7.6% |
| DYNAMIC PLUS | 5 | inverse_vol | geographic | 36 | 10 | 26.0% | 70.0% | -11.4% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 1 | 140 | 1.3% | 48.6% | 0.5% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 2 | 139 | 37.3% | 47.5% | 35.6% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 3 | 138 | 1908.9% | 50.0% | 1906.1% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 4 | 137 | 870.0% | 45.3% | 866.8% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 5 | 136 | 1134.3% | 45.6% | 1130.1% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 6 | 135 | 446.5% | 45.2% | 441.3% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 7 | 134 | 547.5% | 49.3% | 541.4% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 8 | 133 | 1019.5% | 45.9% | 1012.0% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 9 | 132 | 787.7% | 53.0% | 779.5% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 10 | 131 | 810.6% | 48.1% | 801.5% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 11 | 130 | 884.6% | 50.8% | 874.4% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 12 | 129 | 644.3% | 49.6% | 633.3% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 13 | 128 | 611.4% | 51.6% | 599.3% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 14 | 127 | 2226.6% | 48.0% | 2213.2% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 15 | 126 | 1736.4% | 47.6% | 1721.5% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 16 | 125 | 1509.4% | 47.2% | 1493.1% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 17 | 124 | 1877.5% | 46.0% | 1860.2% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 18 | 123 | 1902.6% | 44.7% | 1884.1% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 19 | 122 | 2094.2% | 44.3% | 2073.9% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 20 | 121 | 4638.3% | 49.6% | 4616.5% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 21 | 120 | 5515.2% | 50.0% | 5492.2% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 22 | 119 | 5621.3% | 50.4% | 5597.2% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 23 | 118 | 4048.0% | 50.8% | 4023.2% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 24 | 117 | 3936.4% | 50.4% | 3910.3% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 25 | 116 | 1292.1% | 54.3% | 1265.0% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 26 | 115 | 1234.3% | 52.2% | 1206.1% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 27 | 114 | 3579.2% | 53.5% | 3550.1% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 28 | 113 | 2654.5% | 52.2% | 2624.7% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 29 | 112 | 1173.4% | 52.7% | 1142.8% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 30 | 111 | 893.1% | 53.2% | 861.4% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 31 | 110 | 829.7% | 48.2% | 797.0% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 32 | 109 | 1122.9% | 47.7% | 1088.9% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 33 | 108 | 707.7% | 50.0% | 672.3% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 34 | 107 | 683.8% | 47.7% | 647.2% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 35 | 106 | 756.3% | 50.0% | 718.8% |
| DYNAMIC PLUS | 5 | inverse_vol | leveraged_short | 36 | 105 | 968.1% | 53.3% | 929.8% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 1 | 42 | 131.9% | 50.0% | 129.9% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 2 | 42 | 0.3% | 50.0% | -3.2% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 3 | 42 | 0.6% | 45.2% | -3.7% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 4 | 42 | 2.8% | 52.4% | -3.5% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 5 | 42 | 2.3% | 50.0% | -5.0% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 6 | 42 | 2.2% | 47.6% | -6.1% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 7 | 42 | 3.0% | 47.6% | -7.1% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 8 | 42 | 4.2% | 40.5% | -5.8% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 9 | 42 | 4.9% | 54.8% | -5.9% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 10 | 42 | 138.9% | 52.4% | 127.0% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 11 | 42 | 6.0% | 52.4% | -6.5% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 12 | 42 | 159.3% | 52.4% | 145.2% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 13 | 42 | 153.2% | 52.4% | 138.4% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 14 | 42 | 5.9% | 47.6% | -10.1% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 15 | 42 | 4.3% | 45.2% | -11.1% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 16 | 42 | 2.8% | 35.7% | -13.3% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 17 | 42 | 1.5% | 40.5% | -15.9% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 18 | 42 | 1.7% | 35.7% | -15.8% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 19 | 42 | 1.1% | 31.0% | -17.3% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 20 | 42 | 3.1% | 35.7% | -14.9% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 21 | 42 | 20.3% | 35.7% | 2.2% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 22 | 42 | 19.8% | 33.3% | 1.0% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 23 | 42 | 20.1% | 35.7% | 0.1% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 24 | 42 | 20.5% | 35.7% | 0.8% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 25 | 42 | 18.0% | 35.7% | -3.0% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 26 | 42 | 21.6% | 35.7% | -0.8% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 27 | 42 | 42.1% | 40.5% | 18.7% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 28 | 42 | 189.6% | 42.9% | 164.6% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 29 | 42 | 39.7% | 42.9% | 13.8% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 30 | 42 | 38.8% | 42.9% | 12.9% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 31 | 42 | 39.7% | 40.5% | 12.2% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 32 | 42 | 194.6% | 47.6% | 166.8% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 33 | 42 | 33.5% | 45.2% | 4.4% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 34 | 42 | 29.9% | 47.6% | 0.1% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 35 | 42 | 30.2% | 47.6% | -1.1% |
| DYNAMIC PLUS | 5 | inverse_vol | mixed | 36 | 42 | 29.1% | 50.0% | -3.2% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 1 | 3 | 1.5% | 33.3% | -1.8% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 2 | 3 | 3.9% | 66.7% | -1.7% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 3 | 3 | 0.4% | 33.3% | -8.0% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 4 | 3 | -1.1% | 66.7% | -11.5% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 5 | 3 | 2.3% | 100.0% | -10.5% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 6 | 3 | 1.5% | 33.3% | -12.9% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 7 | 3 | 3.6% | 100.0% | -10.6% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 8 | 3 | 6.5% | 66.7% | -8.4% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 9 | 3 | 10.4% | 100.0% | -6.5% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 10 | 3 | 7.8% | 100.0% | -7.9% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 11 | 3 | 2.5% | 66.7% | -15.0% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 12 | 3 | -1.6% | 33.3% | -15.2% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 13 | 3 | -2.6% | 33.3% | -17.3% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 14 | 3 | -10.2% | 0.0% | -20.8% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 15 | 3 | -16.4% | 0.0% | -22.9% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 16 | 3 | -20.8% | 0.0% | -25.4% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 17 | 3 | -21.6% | 0.0% | -22.5% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 18 | 3 | -20.3% | 0.0% | -22.1% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 19 | 3 | -24.3% | 0.0% | -18.7% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 20 | 3 | -25.5% | 0.0% | -21.1% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 21 | 3 | -26.7% | 0.0% | -25.1% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 22 | 3 | -30.0% | 0.0% | -26.4% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 23 | 3 | -30.0% | 0.0% | -29.1% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 24 | 3 | -28.9% | 0.0% | -32.0% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 25 | 3 | -30.4% | 0.0% | -31.9% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 26 | 3 | -30.3% | 0.0% | -36.0% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 27 | 3 | -30.0% | 0.0% | -34.6% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 28 | 3 | -26.7% | 0.0% | -34.1% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 29 | 3 | -25.9% | 0.0% | -37.1% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 30 | 3 | -25.3% | 0.0% | -36.4% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 31 | 3 | -28.7% | 0.0% | -39.3% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 32 | 3 | -30.8% | 0.0% | -40.3% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 33 | 3 | -31.5% | 0.0% | -41.9% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 34 | 3 | -27.5% | 0.0% | -41.1% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 35 | 3 | -27.1% | 0.0% | -41.7% |
| DYNAMIC PLUS | 5 | inverse_vol | thematic | 36 | 3 | -24.4% | 0.0% | -44.1% |
| DYNAMIC PLUS | 10 | equal | bond | 1 | 1 | -0.1% | 0.0% | 2.6% |
| DYNAMIC PLUS | 10 | equal | bond | 2 | 1 | 1.8% | 100.0% | -0.7% |
| DYNAMIC PLUS | 10 | equal | bond | 3 | 1 | 0.7% | 100.0% | -3.8% |
| DYNAMIC PLUS | 10 | equal | bond | 4 | 1 | 2.3% | 100.0% | 3.4% |
| DYNAMIC PLUS | 10 | equal | bond | 5 | 1 | 3.5% | 100.0% | 2.4% |
| DYNAMIC PLUS | 10 | equal | bond | 6 | 1 | 4.7% | 100.0% | -2.8% |
| DYNAMIC PLUS | 10 | equal | bond | 7 | 1 | 4.9% | 100.0% | -2.3% |
| DYNAMIC PLUS | 10 | equal | bond | 8 | 1 | 9.7% | 100.0% | 12.5% |
| DYNAMIC PLUS | 10 | equal | bond | 9 | 1 | 9.5% | 100.0% | 15.7% |
| DYNAMIC PLUS | 10 | equal | bond | 10 | 1 | 7.4% | 100.0% | 4.9% |
| DYNAMIC PLUS | 10 | equal | bond | 11 | 1 | 11.8% | 100.0% | 13.7% |
| DYNAMIC PLUS | 10 | equal | bond | 12 | 1 | 9.9% | 100.0% | 2.2% |
| DYNAMIC PLUS | 10 | equal | bond | 13 | 1 | 9.6% | 100.0% | -2.2% |
| DYNAMIC PLUS | 10 | equal | bond | 14 | 1 | 9.8% | 100.0% | 0.5% |
| DYNAMIC PLUS | 10 | equal | bond | 15 | 1 | 9.1% | 100.0% | -8.8% |
| DYNAMIC PLUS | 10 | equal | bond | 16 | 1 | 6.6% | 100.0% | -12.5% |
| DYNAMIC PLUS | 10 | equal | bond | 17 | 1 | 7.9% | 100.0% | -14.9% |
| DYNAMIC PLUS | 10 | equal | bond | 18 | 1 | 6.3% | 100.0% | -15.5% |
| DYNAMIC PLUS | 10 | equal | bond | 19 | 1 | 6.3% | 100.0% | -21.3% |
| DYNAMIC PLUS | 10 | equal | bond | 20 | 1 | 8.2% | 100.0% | -16.9% |
| DYNAMIC PLUS | 10 | equal | bond | 21 | 1 | 7.5% | 100.0% | -15.4% |
| DYNAMIC PLUS | 10 | equal | bond | 22 | 1 | 9.8% | 100.0% | -10.3% |
| DYNAMIC PLUS | 10 | equal | bond | 23 | 1 | 15.9% | 100.0% | 4.6% |
| DYNAMIC PLUS | 10 | equal | bond | 24 | 1 | 15.8% | 100.0% | 16.2% |
| DYNAMIC PLUS | 10 | equal | bond | 25 | 1 | 14.5% | 100.0% | 3.6% |
| DYNAMIC PLUS | 10 | equal | bond | 26 | 1 | 13.5% | 100.0% | 3.8% |
| DYNAMIC PLUS | 10 | equal | bond | 27 | 1 | 16.9% | 100.0% | 8.3% |
| DYNAMIC PLUS | 10 | equal | bond | 28 | 1 | 21.9% | 100.0% | 7.3% |
| DYNAMIC PLUS | 10 | equal | bond | 29 | 1 | 22.3% | 100.0% | 2.1% |
| DYNAMIC PLUS | 10 | equal | bond | 30 | 1 | 23.0% | 100.0% | 1.4% |
| DYNAMIC PLUS | 10 | equal | bond | 31 | 1 | 23.1% | 100.0% | 2.9% |
| DYNAMIC PLUS | 10 | equal | bond | 32 | 1 | 25.1% | 100.0% | 16.1% |
| DYNAMIC PLUS | 10 | equal | bond | 33 | 1 | 23.3% | 100.0% | 8.8% |
| DYNAMIC PLUS | 10 | equal | bond | 34 | 1 | 25.5% | 100.0% | 10.0% |
| DYNAMIC PLUS | 10 | equal | bond | 35 | 1 | 26.6% | 100.0% | 7.9% |
| DYNAMIC PLUS | 10 | equal | bond | 36 | 1 | 27.7% | 100.0% | 5.7% |
| DYNAMIC PLUS | 10 | equal | commodity | 1 | 5 | -0.2% | 40.0% | 0.9% |
| DYNAMIC PLUS | 10 | equal | commodity | 2 | 5 | 1.8% | 60.0% | -1.2% |
| DYNAMIC PLUS | 10 | equal | commodity | 3 | 5 | -0.1% | 40.0% | -3.2% |
| DYNAMIC PLUS | 10 | equal | commodity | 4 | 5 | 4.0% | 40.0% | -1.3% |
| DYNAMIC PLUS | 10 | equal | commodity | 5 | 5 | 3.9% | 40.0% | -1.9% |
| DYNAMIC PLUS | 10 | equal | commodity | 6 | 5 | 6.7% | 40.0% | 1.7% |
| DYNAMIC PLUS | 10 | equal | commodity | 7 | 5 | 3.2% | 60.0% | -1.2% |
| DYNAMIC PLUS | 10 | equal | commodity | 8 | 5 | 0.7% | 60.0% | -6.2% |
| DYNAMIC PLUS | 10 | equal | commodity | 9 | 5 | 3.0% | 60.0% | -3.3% |
| DYNAMIC PLUS | 10 | equal | commodity | 10 | 5 | 2.3% | 60.0% | -3.9% |
| DYNAMIC PLUS | 10 | equal | commodity | 11 | 5 | -2.3% | 40.0% | -7.1% |
| DYNAMIC PLUS | 10 | equal | commodity | 12 | 5 | -2.3% | 40.0% | -10.5% |
| DYNAMIC PLUS | 10 | equal | commodity | 13 | 5 | -2.5% | 40.0% | -12.1% |
| DYNAMIC PLUS | 10 | equal | commodity | 14 | 5 | -2.8% | 60.0% | -11.2% |
| DYNAMIC PLUS | 10 | equal | commodity | 15 | 5 | -4.9% | 60.0% | -12.9% |
| DYNAMIC PLUS | 10 | equal | commodity | 16 | 5 | -6.2% | 60.0% | -19.0% |
| DYNAMIC PLUS | 10 | equal | commodity | 17 | 5 | -7.9% | 40.0% | -19.0% |
| DYNAMIC PLUS | 10 | equal | commodity | 18 | 5 | -7.3% | 60.0% | -18.7% |
| DYNAMIC PLUS | 10 | equal | commodity | 19 | 5 | -11.6% | 40.0% | -22.8% |
| DYNAMIC PLUS | 10 | equal | commodity | 20 | 5 | -11.2% | 40.0% | -22.5% |
| DYNAMIC PLUS | 10 | equal | commodity | 21 | 5 | -11.7% | 40.0% | -24.1% |
| DYNAMIC PLUS | 10 | equal | commodity | 22 | 5 | -15.3% | 60.0% | -28.2% |
| DYNAMIC PLUS | 10 | equal | commodity | 23 | 5 | 18.8% | 40.0% | 5.7% |
| DYNAMIC PLUS | 10 | equal | commodity | 24 | 5 | 16.4% | 40.0% | 1.6% |
| DYNAMIC PLUS | 10 | equal | commodity | 25 | 5 | 16.2% | 20.0% | 4.3% |
| DYNAMIC PLUS | 10 | equal | commodity | 26 | 5 | 11.0% | 20.0% | -1.3% |
| DYNAMIC PLUS | 10 | equal | commodity | 27 | 5 | 47.9% | 40.0% | 36.0% |
| DYNAMIC PLUS | 10 | equal | commodity | 28 | 5 | 43.6% | 40.0% | 30.9% |
| DYNAMIC PLUS | 10 | equal | commodity | 29 | 5 | 43.0% | 40.0% | 27.3% |
| DYNAMIC PLUS | 10 | equal | commodity | 30 | 5 | 36.8% | 40.0% | 21.5% |
| DYNAMIC PLUS | 10 | equal | commodity | 31 | 5 | 34.0% | 40.0% | 16.9% |
| DYNAMIC PLUS | 10 | equal | commodity | 32 | 5 | 28.9% | 40.0% | 11.6% |
| DYNAMIC PLUS | 10 | equal | commodity | 33 | 5 | 28.9% | 40.0% | 7.4% |
| DYNAMIC PLUS | 10 | equal | commodity | 34 | 5 | 30.5% | 40.0% | 8.8% |
| DYNAMIC PLUS | 10 | equal | commodity | 35 | 5 | 33.9% | 40.0% | 12.4% |
| DYNAMIC PLUS | 10 | equal | commodity | 36 | 5 | 44.2% | 40.0% | 19.5% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 1 | 4 | 0.3% | 50.0% | 6.5% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 2 | 4 | 0.7% | 50.0% | 4.6% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 3 | 4 | 3.2% | 50.0% | 5.6% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 4 | 4 | 5.9% | 50.0% | 10.3% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 5 | 4 | 47.6% | 75.0% | 48.5% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 6 | 4 | -2.5% | 50.0% | -1.9% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 7 | 4 | -3.1% | 50.0% | -5.1% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 8 | 4 | -7.6% | 25.0% | -9.6% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 9 | 4 | -16.0% | 0.0% | -13.3% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 10 | 4 | -15.9% | 25.0% | -17.0% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 11 | 4 | -11.1% | 25.0% | -14.7% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 12 | 4 | -16.5% | 25.0% | -21.0% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 13 | 4 | -14.8% | 25.0% | -22.0% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 14 | 4 | -19.1% | 0.0% | -25.2% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 15 | 4 | 23.9% | 25.0% | 15.8% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 16 | 4 | 23.9% | 25.0% | 14.5% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 17 | 4 | 24.5% | 25.0% | 13.7% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 18 | 4 | -17.6% | 0.0% | -31.1% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 19 | 4 | -14.9% | 0.0% | -30.7% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 20 | 4 | -17.2% | 0.0% | -33.2% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 21 | 4 | -13.8% | 25.0% | -26.7% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 22 | 4 | -14.0% | 50.0% | -28.7% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 23 | 4 | -16.7% | 50.0% | -34.5% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 24 | 4 | -17.1% | 25.0% | -36.5% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 25 | 4 | -14.6% | 50.0% | -36.5% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 26 | 4 | -15.2% | 50.0% | -39.3% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 27 | 4 | -14.1% | 50.0% | -39.3% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 28 | 4 | -13.3% | 25.0% | -37.0% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 29 | 4 | -12.9% | 25.0% | -34.2% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 30 | 4 | -8.3% | 25.0% | -34.3% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 31 | 4 | -8.3% | 50.0% | -35.2% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 32 | 4 | -7.4% | 25.0% | -34.1% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 33 | 4 | -7.0% | 25.0% | -33.1% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 34 | 4 | -6.0% | 25.0% | -33.6% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 35 | 4 | -4.4% | 50.0% | -34.1% |
| DYNAMIC PLUS | 10 | equal | equity_global_sector | 36 | 4 | -4.5% | 50.0% | -35.7% |
| DYNAMIC PLUS | 10 | equal | geographic | 1 | 8 | -2.9% | 37.5% | -2.9% |
| DYNAMIC PLUS | 10 | equal | geographic | 2 | 8 | -1.0% | 37.5% | -2.5% |
| DYNAMIC PLUS | 10 | equal | geographic | 3 | 8 | 1.0% | 62.5% | -2.8% |
| DYNAMIC PLUS | 10 | equal | geographic | 4 | 8 | 4.3% | 62.5% | -2.4% |
| DYNAMIC PLUS | 10 | equal | geographic | 5 | 8 | 2.5% | 62.5% | -2.9% |
| DYNAMIC PLUS | 10 | equal | geographic | 6 | 8 | 3.1% | 62.5% | -1.9% |
| DYNAMIC PLUS | 10 | equal | geographic | 7 | 8 | -0.0% | 62.5% | -4.3% |
| DYNAMIC PLUS | 10 | equal | geographic | 8 | 8 | -3.1% | 37.5% | -5.4% |
| DYNAMIC PLUS | 10 | equal | geographic | 9 | 8 | 0.0% | 50.0% | -4.6% |
| DYNAMIC PLUS | 10 | equal | geographic | 10 | 8 | 0.7% | 50.0% | -7.1% |
| DYNAMIC PLUS | 10 | equal | geographic | 11 | 8 | 1.8% | 50.0% | -8.0% |
| DYNAMIC PLUS | 10 | equal | geographic | 12 | 8 | 2.3% | 50.0% | -10.5% |
| DYNAMIC PLUS | 10 | equal | geographic | 13 | 8 | -1.4% | 37.5% | -14.1% |
| DYNAMIC PLUS | 10 | equal | geographic | 14 | 8 | -0.5% | 37.5% | -14.2% |
| DYNAMIC PLUS | 10 | equal | geographic | 15 | 8 | -2.7% | 25.0% | -17.0% |
| DYNAMIC PLUS | 10 | equal | geographic | 16 | 8 | -1.4% | 37.5% | -19.5% |
| DYNAMIC PLUS | 10 | equal | geographic | 17 | 8 | -2.0% | 37.5% | -23.6% |
| DYNAMIC PLUS | 10 | equal | geographic | 18 | 8 | -2.3% | 37.5% | -26.0% |
| DYNAMIC PLUS | 10 | equal | geographic | 19 | 8 | -1.5% | 37.5% | -26.5% |
| DYNAMIC PLUS | 10 | equal | geographic | 20 | 8 | -1.5% | 25.0% | -27.7% |
| DYNAMIC PLUS | 10 | equal | geographic | 21 | 8 | -0.1% | 25.0% | -28.3% |
| DYNAMIC PLUS | 10 | equal | geographic | 22 | 8 | 2.4% | 50.0% | -29.1% |
| DYNAMIC PLUS | 10 | equal | geographic | 23 | 8 | 3.7% | 62.5% | -30.5% |
| DYNAMIC PLUS | 10 | equal | geographic | 24 | 8 | 7.0% | 50.0% | -28.1% |
| DYNAMIC PLUS | 10 | equal | geographic | 25 | 8 | 9.4% | 50.0% | -27.7% |
| DYNAMIC PLUS | 10 | equal | geographic | 26 | 8 | 10.3% | 62.5% | -27.4% |
| DYNAMIC PLUS | 10 | equal | geographic | 27 | 8 | 9.2% | 50.0% | -30.1% |
| DYNAMIC PLUS | 10 | equal | geographic | 28 | 8 | 12.3% | 50.0% | -29.6% |
| DYNAMIC PLUS | 10 | equal | geographic | 29 | 8 | 12.8% | 50.0% | -27.9% |
| DYNAMIC PLUS | 10 | equal | geographic | 30 | 8 | 13.4% | 50.0% | -28.5% |
| DYNAMIC PLUS | 10 | equal | geographic | 31 | 8 | 15.6% | 62.5% | -24.1% |
| DYNAMIC PLUS | 10 | equal | geographic | 32 | 8 | 16.1% | 62.5% | -24.9% |
| DYNAMIC PLUS | 10 | equal | geographic | 33 | 8 | 17.0% | 62.5% | -22.2% |
| DYNAMIC PLUS | 10 | equal | geographic | 34 | 8 | 15.6% | 50.0% | -21.0% |
| DYNAMIC PLUS | 10 | equal | geographic | 35 | 8 | 14.1% | 50.0% | -21.8% |
| DYNAMIC PLUS | 10 | equal | geographic | 36 | 8 | 13.4% | 62.5% | -21.4% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 1 | 109 | -0.9% | 41.3% | -1.5% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 2 | 108 | 96.0% | 48.1% | 94.4% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 3 | 107 | 703.7% | 47.7% | 700.8% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 4 | 106 | 372.7% | 49.1% | 368.9% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 5 | 105 | 436.5% | 55.2% | 431.9% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 6 | 104 | 211.4% | 58.7% | 205.6% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 7 | 103 | 302.0% | 64.1% | 294.9% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 8 | 102 | 545.1% | 57.8% | 537.1% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 9 | 101 | 436.0% | 59.4% | 427.1% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 10 | 100 | 460.4% | 60.0% | 450.6% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 11 | 99 | 499.1% | 58.6% | 488.1% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 12 | 98 | 380.1% | 55.1% | 368.0% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 13 | 97 | 371.2% | 59.8% | 358.1% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 14 | 96 | 892.1% | 56.2% | 877.8% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 15 | 95 | 756.8% | 61.1% | 740.9% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 16 | 94 | 692.7% | 58.5% | 675.8% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 17 | 93 | 817.8% | 61.3% | 799.7% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 18 | 92 | 835.6% | 59.8% | 816.3% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 19 | 91 | 875.7% | 60.4% | 854.8% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 20 | 90 | 1715.2% | 62.2% | 1692.9% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 21 | 89 | 2047.4% | 62.9% | 2023.8% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 22 | 88 | 2112.1% | 64.8% | 2087.9% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 23 | 87 | 1587.9% | 65.5% | 1563.0% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 24 | 86 | 1536.2% | 72.1% | 1510.3% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 25 | 85 | 626.0% | 70.6% | 599.4% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 26 | 84 | 587.6% | 67.9% | 560.4% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 27 | 83 | 1393.6% | 66.3% | 1365.6% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 28 | 82 | 1113.6% | 67.1% | 1085.2% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 29 | 81 | 605.5% | 67.9% | 576.3% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 30 | 80 | 479.5% | 68.8% | 449.1% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 31 | 79 | 420.6% | 67.1% | 388.6% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 32 | 78 | 535.5% | 62.8% | 502.6% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 33 | 77 | 382.0% | 59.7% | 347.7% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 34 | 76 | 371.1% | 61.8% | 335.6% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 35 | 75 | 434.3% | 62.7% | 397.9% |
| DYNAMIC PLUS | 10 | equal | leveraged_short | 36 | 74 | 519.8% | 67.6% | 482.0% |
| DYNAMIC PLUS | 10 | equal | mixed | 1 | 84 | 37.2% | 54.8% | 35.0% |
| DYNAMIC PLUS | 10 | equal | mixed | 2 | 84 | 9.6% | 54.8% | 6.6% |
| DYNAMIC PLUS | 10 | equal | mixed | 3 | 84 | 9.5% | 53.6% | 5.9% |
| DYNAMIC PLUS | 10 | equal | mixed | 4 | 84 | 8.4% | 52.4% | 3.7% |
| DYNAMIC PLUS | 10 | equal | mixed | 5 | 84 | 8.6% | 50.0% | 2.5% |
| DYNAMIC PLUS | 10 | equal | mixed | 6 | 84 | 7.9% | 48.8% | 0.9% |
| DYNAMIC PLUS | 10 | equal | mixed | 7 | 84 | 8.8% | 47.6% | 0.9% |
| DYNAMIC PLUS | 10 | equal | mixed | 8 | 84 | 10.7% | 54.8% | 1.5% |
| DYNAMIC PLUS | 10 | equal | mixed | 9 | 84 | 11.8% | 58.3% | 1.2% |
| DYNAMIC PLUS | 10 | equal | mixed | 10 | 84 | 39.8% | 60.7% | 28.8% |
| DYNAMIC PLUS | 10 | equal | mixed | 11 | 84 | 13.5% | 59.5% | 1.6% |
| DYNAMIC PLUS | 10 | equal | mixed | 12 | 84 | 43.6% | 59.5% | 31.2% |
| DYNAMIC PLUS | 10 | equal | mixed | 13 | 84 | 41.6% | 60.7% | 28.2% |
| DYNAMIC PLUS | 10 | equal | mixed | 14 | 84 | 11.7% | 54.8% | -2.7% |
| DYNAMIC PLUS | 10 | equal | mixed | 15 | 84 | 18.6% | 50.0% | 3.8% |
| DYNAMIC PLUS | 10 | equal | mixed | 16 | 84 | 19.2% | 48.8% | 3.9% |
| DYNAMIC PLUS | 10 | equal | mixed | 17 | 84 | 16.9% | 46.4% | 0.8% |
| DYNAMIC PLUS | 10 | equal | mixed | 18 | 84 | 21.3% | 48.8% | 4.5% |
| DYNAMIC PLUS | 10 | equal | mixed | 19 | 84 | 19.5% | 45.2% | 2.1% |
| DYNAMIC PLUS | 10 | equal | mixed | 20 | 84 | 21.0% | 41.7% | 3.1% |
| DYNAMIC PLUS | 10 | equal | mixed | 21 | 84 | 21.0% | 45.2% | 2.5% |
| DYNAMIC PLUS | 10 | equal | mixed | 22 | 84 | 23.8% | 50.0% | 4.3% |
| DYNAMIC PLUS | 10 | equal | mixed | 23 | 84 | 25.9% | 52.4% | 5.3% |
| DYNAMIC PLUS | 10 | equal | mixed | 24 | 84 | 28.7% | 52.4% | 7.2% |
| DYNAMIC PLUS | 10 | equal | mixed | 25 | 84 | 27.1% | 51.2% | 4.5% |
| DYNAMIC PLUS | 10 | equal | mixed | 26 | 84 | 34.1% | 56.0% | 10.3% |
| DYNAMIC PLUS | 10 | equal | mixed | 27 | 84 | 34.4% | 56.0% | 9.7% |
| DYNAMIC PLUS | 10 | equal | mixed | 28 | 84 | 64.3% | 54.8% | 38.3% |
| DYNAMIC PLUS | 10 | equal | mixed | 29 | 84 | 34.3% | 53.6% | 7.1% |
| DYNAMIC PLUS | 10 | equal | mixed | 30 | 84 | 35.1% | 48.8% | 7.3% |
| DYNAMIC PLUS | 10 | equal | mixed | 31 | 84 | 67.9% | 53.6% | 39.4% |
| DYNAMIC PLUS | 10 | equal | mixed | 32 | 84 | 111.2% | 52.4% | 81.1% |
| DYNAMIC PLUS | 10 | equal | mixed | 33 | 84 | 73.9% | 52.4% | 43.1% |
| DYNAMIC PLUS | 10 | equal | mixed | 34 | 84 | 76.6% | 56.0% | 44.6% |
| DYNAMIC PLUS | 10 | equal | mixed | 35 | 84 | 73.6% | 57.1% | 40.3% |
| DYNAMIC PLUS | 10 | equal | mixed | 36 | 84 | 66.0% | 58.3% | 32.1% |
| DYNAMIC PLUS | 10 | equal | thematic | 1 | 2 | 0.1% | 50.0% | -3.5% |
| DYNAMIC PLUS | 10 | equal | thematic | 2 | 2 | -0.7% | 0.0% | -7.2% |
| DYNAMIC PLUS | 10 | equal | thematic | 3 | 2 | 1.6% | 50.0% | -6.3% |
| DYNAMIC PLUS | 10 | equal | thematic | 4 | 2 | 3.3% | 100.0% | -5.8% |
| DYNAMIC PLUS | 10 | equal | thematic | 5 | 2 | 1.6% | 50.0% | -9.2% |
| DYNAMIC PLUS | 10 | equal | thematic | 6 | 2 | 0.4% | 50.0% | -9.3% |
| DYNAMIC PLUS | 10 | equal | thematic | 7 | 2 | 2.7% | 50.0% | -7.4% |
| DYNAMIC PLUS | 10 | equal | thematic | 8 | 2 | 5.7% | 100.0% | -6.1% |
| DYNAMIC PLUS | 10 | equal | thematic | 9 | 2 | 8.4% | 100.0% | -4.2% |
| DYNAMIC PLUS | 10 | equal | thematic | 10 | 2 | -0.2% | 50.0% | -12.4% |
| DYNAMIC PLUS | 10 | equal | thematic | 11 | 2 | -5.3% | 0.0% | -13.2% |
| DYNAMIC PLUS | 10 | equal | thematic | 12 | 2 | -4.8% | 0.0% | -12.0% |
| DYNAMIC PLUS | 10 | equal | thematic | 13 | 2 | -9.7% | 0.0% | -13.7% |
| DYNAMIC PLUS | 10 | equal | thematic | 14 | 2 | -15.6% | 0.0% | -15.4% |
| DYNAMIC PLUS | 10 | equal | thematic | 15 | 2 | -19.9% | 0.0% | -15.8% |
| DYNAMIC PLUS | 10 | equal | thematic | 16 | 2 | -19.3% | 0.0% | -14.4% |
| DYNAMIC PLUS | 10 | equal | thematic | 17 | 2 | -16.5% | 0.0% | -12.7% |
| DYNAMIC PLUS | 10 | equal | thematic | 18 | 2 | -21.3% | 0.0% | -11.0% |
| DYNAMIC PLUS | 10 | equal | thematic | 19 | 2 | -25.7% | 0.0% | -13.5% |
| DYNAMIC PLUS | 10 | equal | thematic | 20 | 2 | -25.8% | 0.0% | -20.1% |
| DYNAMIC PLUS | 10 | equal | thematic | 21 | 2 | -26.9% | 0.0% | -22.9% |
| DYNAMIC PLUS | 10 | equal | thematic | 22 | 2 | -24.2% | 0.0% | -21.3% |
| DYNAMIC PLUS | 10 | equal | thematic | 23 | 2 | -20.3% | 0.0% | -19.3% |
| DYNAMIC PLUS | 10 | equal | thematic | 24 | 2 | -20.0% | 0.0% | -18.9% |
| DYNAMIC PLUS | 10 | equal | thematic | 25 | 2 | -19.1% | 0.0% | -20.5% |
| DYNAMIC PLUS | 10 | equal | thematic | 26 | 2 | -16.9% | 0.0% | -18.5% |
| DYNAMIC PLUS | 10 | equal | thematic | 27 | 2 | -13.3% | 0.0% | -17.2% |
| DYNAMIC PLUS | 10 | equal | thematic | 28 | 2 | -9.9% | 0.0% | -18.7% |
| DYNAMIC PLUS | 10 | equal | thematic | 29 | 2 | -10.8% | 0.0% | -20.0% |
| DYNAMIC PLUS | 10 | equal | thematic | 30 | 2 | -15.6% | 0.0% | -20.9% |
| DYNAMIC PLUS | 10 | equal | thematic | 31 | 2 | -20.4% | 0.0% | -22.0% |
| DYNAMIC PLUS | 10 | equal | thematic | 32 | 2 | -18.5% | 0.0% | -23.3% |
| DYNAMIC PLUS | 10 | equal | thematic | 33 | 2 | -13.0% | 0.0% | -24.8% |
| DYNAMIC PLUS | 10 | equal | thematic | 34 | 2 | -12.3% | 0.0% | -26.9% |
| DYNAMIC PLUS | 10 | equal | thematic | 35 | 2 | -8.0% | 0.0% | -25.3% |
| DYNAMIC PLUS | 10 | equal | thematic | 36 | 2 | -3.0% | 0.0% | -24.9% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 1 | 1 | -0.1% | 0.0% | 2.6% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 2 | 1 | 1.8% | 100.0% | -0.7% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 3 | 1 | 0.7% | 100.0% | -3.8% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 4 | 1 | 2.3% | 100.0% | 3.4% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 5 | 1 | 3.5% | 100.0% | 2.4% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 6 | 1 | 4.7% | 100.0% | -2.8% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 7 | 1 | 4.9% | 100.0% | -2.3% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 8 | 1 | 9.7% | 100.0% | 12.5% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 9 | 1 | 9.5% | 100.0% | 15.7% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 10 | 1 | 7.4% | 100.0% | 4.9% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 11 | 1 | 11.8% | 100.0% | 13.7% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 12 | 1 | 9.9% | 100.0% | 2.2% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 13 | 1 | 9.6% | 100.0% | -2.2% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 14 | 1 | 9.8% | 100.0% | 0.5% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 15 | 1 | 9.1% | 100.0% | -8.8% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 16 | 1 | 6.6% | 100.0% | -12.5% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 17 | 1 | 7.9% | 100.0% | -14.9% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 18 | 1 | 6.3% | 100.0% | -15.5% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 19 | 1 | 6.3% | 100.0% | -21.3% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 20 | 1 | 8.2% | 100.0% | -16.9% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 21 | 1 | 7.5% | 100.0% | -15.4% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 22 | 1 | 9.8% | 100.0% | -10.3% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 23 | 1 | 15.9% | 100.0% | 4.6% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 24 | 1 | 15.8% | 100.0% | 16.2% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 25 | 1 | 14.5% | 100.0% | 3.6% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 26 | 1 | 13.5% | 100.0% | 3.8% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 27 | 1 | 16.9% | 100.0% | 8.3% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 28 | 1 | 21.9% | 100.0% | 7.3% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 29 | 1 | 22.3% | 100.0% | 2.1% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 30 | 1 | 23.0% | 100.0% | 1.4% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 31 | 1 | 23.1% | 100.0% | 2.9% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 32 | 1 | 25.1% | 100.0% | 16.1% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 33 | 1 | 23.3% | 100.0% | 8.8% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 34 | 1 | 25.5% | 100.0% | 10.0% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 35 | 1 | 26.6% | 100.0% | 7.9% |
| DYNAMIC PLUS | 10 | inverse_vol | bond | 36 | 1 | 27.7% | 100.0% | 5.7% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 1 | 5 | -0.2% | 40.0% | 0.9% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 2 | 5 | 1.8% | 60.0% | -1.2% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 3 | 5 | -0.1% | 40.0% | -3.2% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 4 | 5 | 4.0% | 40.0% | -1.3% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 5 | 5 | 3.9% | 40.0% | -1.9% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 6 | 5 | 6.7% | 40.0% | 1.7% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 7 | 5 | 3.2% | 60.0% | -1.2% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 8 | 5 | 0.7% | 60.0% | -6.2% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 9 | 5 | 3.0% | 60.0% | -3.3% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 10 | 5 | 2.3% | 60.0% | -3.9% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 11 | 5 | -2.3% | 40.0% | -7.1% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 12 | 5 | -2.3% | 40.0% | -10.5% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 13 | 5 | -2.5% | 40.0% | -12.1% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 14 | 5 | -2.8% | 60.0% | -11.2% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 15 | 5 | -4.9% | 60.0% | -12.9% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 16 | 5 | -6.2% | 60.0% | -19.0% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 17 | 5 | -7.9% | 40.0% | -19.0% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 18 | 5 | -7.3% | 60.0% | -18.7% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 19 | 5 | -11.6% | 40.0% | -22.8% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 20 | 5 | -11.2% | 40.0% | -22.5% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 21 | 5 | -11.7% | 40.0% | -24.1% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 22 | 5 | -15.3% | 60.0% | -28.2% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 23 | 5 | 18.8% | 40.0% | 5.7% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 24 | 5 | 16.4% | 40.0% | 1.6% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 25 | 5 | 16.2% | 20.0% | 4.3% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 26 | 5 | 11.0% | 20.0% | -1.3% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 27 | 5 | 47.9% | 40.0% | 36.0% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 28 | 5 | 43.6% | 40.0% | 30.9% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 29 | 5 | 43.0% | 40.0% | 27.3% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 30 | 5 | 36.8% | 40.0% | 21.5% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 31 | 5 | 34.0% | 40.0% | 16.9% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 32 | 5 | 28.9% | 40.0% | 11.6% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 33 | 5 | 28.9% | 40.0% | 7.4% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 34 | 5 | 30.5% | 40.0% | 8.8% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 35 | 5 | 33.9% | 40.0% | 12.4% |
| DYNAMIC PLUS | 10 | inverse_vol | commodity | 36 | 5 | 44.2% | 40.0% | 19.5% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 1 | 4 | 0.3% | 50.0% | 6.5% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 2 | 4 | 0.7% | 50.0% | 4.6% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 3 | 4 | 3.2% | 50.0% | 5.6% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 4 | 4 | 5.9% | 50.0% | 10.3% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 5 | 4 | 47.6% | 75.0% | 48.5% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 6 | 4 | -2.5% | 50.0% | -1.9% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 7 | 4 | -3.1% | 50.0% | -5.1% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 8 | 4 | -7.6% | 25.0% | -9.6% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 9 | 4 | -16.0% | 0.0% | -13.3% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 10 | 4 | -15.9% | 25.0% | -17.0% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 11 | 4 | -11.1% | 25.0% | -14.7% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 12 | 4 | -16.5% | 25.0% | -21.0% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 13 | 4 | -14.8% | 25.0% | -22.0% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 14 | 4 | -19.1% | 0.0% | -25.2% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 15 | 4 | 23.9% | 25.0% | 15.8% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 16 | 4 | 23.9% | 25.0% | 14.5% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 17 | 4 | 24.5% | 25.0% | 13.7% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 18 | 4 | -17.6% | 0.0% | -31.1% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 19 | 4 | -14.9% | 0.0% | -30.7% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 20 | 4 | -17.2% | 0.0% | -33.2% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 21 | 4 | -13.8% | 25.0% | -26.7% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 22 | 4 | -14.0% | 50.0% | -28.7% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 23 | 4 | -16.7% | 50.0% | -34.5% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 24 | 4 | -17.1% | 25.0% | -36.5% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 25 | 4 | -14.6% | 50.0% | -36.5% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 26 | 4 | -15.2% | 50.0% | -39.3% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 27 | 4 | -14.1% | 50.0% | -39.3% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 28 | 4 | -13.3% | 25.0% | -37.0% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 29 | 4 | -12.9% | 25.0% | -34.2% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 30 | 4 | -8.3% | 25.0% | -34.3% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 31 | 4 | -8.3% | 50.0% | -35.2% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 32 | 4 | -7.4% | 25.0% | -34.1% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 33 | 4 | -7.0% | 25.0% | -33.1% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 34 | 4 | -6.0% | 25.0% | -33.6% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 35 | 4 | -4.4% | 50.0% | -34.1% |
| DYNAMIC PLUS | 10 | inverse_vol | equity_global_sector | 36 | 4 | -4.5% | 50.0% | -35.7% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 1 | 8 | -2.9% | 37.5% | -2.9% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 2 | 8 | -1.0% | 37.5% | -2.5% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 3 | 8 | 1.0% | 62.5% | -2.8% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 4 | 8 | 4.3% | 62.5% | -2.4% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 5 | 8 | 2.5% | 62.5% | -2.9% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 6 | 8 | 3.1% | 62.5% | -1.9% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 7 | 8 | -0.0% | 62.5% | -4.3% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 8 | 8 | -3.1% | 37.5% | -5.4% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 9 | 8 | 0.0% | 50.0% | -4.6% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 10 | 8 | 0.7% | 50.0% | -7.1% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 11 | 8 | 1.8% | 50.0% | -8.0% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 12 | 8 | 2.3% | 50.0% | -10.5% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 13 | 8 | -1.4% | 37.5% | -14.1% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 14 | 8 | -0.5% | 37.5% | -14.2% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 15 | 8 | -2.7% | 25.0% | -17.0% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 16 | 8 | -1.4% | 37.5% | -19.5% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 17 | 8 | -2.0% | 37.5% | -23.6% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 18 | 8 | -2.3% | 37.5% | -26.0% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 19 | 8 | -1.5% | 37.5% | -26.5% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 20 | 8 | -1.5% | 25.0% | -27.7% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 21 | 8 | -0.1% | 25.0% | -28.3% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 22 | 8 | 2.4% | 50.0% | -29.1% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 23 | 8 | 3.7% | 62.5% | -30.5% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 24 | 8 | 7.0% | 50.0% | -28.1% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 25 | 8 | 9.4% | 50.0% | -27.7% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 26 | 8 | 10.3% | 62.5% | -27.4% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 27 | 8 | 9.2% | 50.0% | -30.1% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 28 | 8 | 12.3% | 50.0% | -29.6% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 29 | 8 | 12.8% | 50.0% | -27.9% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 30 | 8 | 13.4% | 50.0% | -28.5% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 31 | 8 | 15.6% | 62.5% | -24.1% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 32 | 8 | 16.1% | 62.5% | -24.9% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 33 | 8 | 17.0% | 62.5% | -22.2% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 34 | 8 | 15.6% | 50.0% | -21.0% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 35 | 8 | 14.1% | 50.0% | -21.8% |
| DYNAMIC PLUS | 10 | inverse_vol | geographic | 36 | 8 | 13.4% | 62.5% | -21.4% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 1 | 109 | -0.9% | 41.3% | -1.5% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 2 | 108 | 96.0% | 48.1% | 94.4% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 3 | 107 | 703.7% | 47.7% | 700.8% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 4 | 106 | 372.7% | 49.1% | 368.9% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 5 | 105 | 436.5% | 55.2% | 431.9% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 6 | 104 | 211.4% | 58.7% | 205.6% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 7 | 103 | 302.0% | 64.1% | 294.9% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 8 | 102 | 545.1% | 57.8% | 537.1% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 9 | 101 | 436.0% | 59.4% | 427.1% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 10 | 100 | 460.4% | 60.0% | 450.6% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 11 | 99 | 499.1% | 58.6% | 488.1% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 12 | 98 | 380.1% | 55.1% | 368.0% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 13 | 97 | 371.2% | 59.8% | 358.1% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 14 | 96 | 892.1% | 56.2% | 877.8% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 15 | 95 | 756.8% | 61.1% | 740.9% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 16 | 94 | 692.7% | 58.5% | 675.8% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 17 | 93 | 817.8% | 61.3% | 799.7% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 18 | 92 | 835.6% | 59.8% | 816.3% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 19 | 91 | 875.7% | 60.4% | 854.8% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 20 | 90 | 1715.2% | 62.2% | 1692.9% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 21 | 89 | 2047.4% | 62.9% | 2023.8% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 22 | 88 | 2112.1% | 64.8% | 2087.9% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 23 | 87 | 1587.9% | 65.5% | 1563.0% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 24 | 86 | 1536.2% | 72.1% | 1510.3% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 25 | 85 | 626.0% | 70.6% | 599.4% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 26 | 84 | 587.6% | 67.9% | 560.4% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 27 | 83 | 1393.6% | 66.3% | 1365.6% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 28 | 82 | 1113.6% | 67.1% | 1085.2% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 29 | 81 | 605.5% | 67.9% | 576.3% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 30 | 80 | 479.5% | 68.8% | 449.1% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 31 | 79 | 420.6% | 67.1% | 388.6% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 32 | 78 | 535.5% | 62.8% | 502.6% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 33 | 77 | 382.0% | 59.7% | 347.7% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 34 | 76 | 371.1% | 61.8% | 335.6% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 35 | 75 | 434.3% | 62.7% | 397.9% |
| DYNAMIC PLUS | 10 | inverse_vol | leveraged_short | 36 | 74 | 519.8% | 67.6% | 482.0% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 1 | 84 | 37.2% | 54.8% | 35.0% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 2 | 84 | 9.6% | 54.8% | 6.6% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 3 | 84 | 9.5% | 53.6% | 5.9% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 4 | 84 | 8.4% | 52.4% | 3.7% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 5 | 84 | 8.6% | 50.0% | 2.5% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 6 | 84 | 7.9% | 48.8% | 0.9% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 7 | 84 | 8.8% | 47.6% | 0.9% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 8 | 84 | 10.7% | 54.8% | 1.5% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 9 | 84 | 11.8% | 58.3% | 1.2% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 10 | 84 | 39.8% | 60.7% | 28.8% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 11 | 84 | 13.5% | 59.5% | 1.6% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 12 | 84 | 43.6% | 59.5% | 31.2% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 13 | 84 | 41.6% | 60.7% | 28.2% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 14 | 84 | 11.7% | 54.8% | -2.7% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 15 | 84 | 18.6% | 50.0% | 3.8% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 16 | 84 | 19.2% | 48.8% | 3.9% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 17 | 84 | 16.9% | 46.4% | 0.8% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 18 | 84 | 21.3% | 48.8% | 4.5% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 19 | 84 | 19.5% | 45.2% | 2.1% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 20 | 84 | 21.0% | 41.7% | 3.1% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 21 | 84 | 21.0% | 45.2% | 2.5% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 22 | 84 | 23.8% | 50.0% | 4.3% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 23 | 84 | 25.9% | 52.4% | 5.3% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 24 | 84 | 28.7% | 52.4% | 7.2% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 25 | 84 | 27.1% | 51.2% | 4.5% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 26 | 84 | 34.1% | 56.0% | 10.3% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 27 | 84 | 34.4% | 56.0% | 9.7% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 28 | 84 | 64.3% | 54.8% | 38.3% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 29 | 84 | 34.3% | 53.6% | 7.1% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 30 | 84 | 35.1% | 48.8% | 7.3% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 31 | 84 | 67.9% | 53.6% | 39.4% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 32 | 84 | 111.2% | 52.4% | 81.1% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 33 | 84 | 73.9% | 52.4% | 43.1% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 34 | 84 | 76.6% | 56.0% | 44.6% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 35 | 84 | 73.6% | 57.1% | 40.3% |
| DYNAMIC PLUS | 10 | inverse_vol | mixed | 36 | 84 | 66.0% | 58.3% | 32.1% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 1 | 2 | 0.1% | 50.0% | -3.5% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 2 | 2 | -0.7% | 0.0% | -7.2% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 3 | 2 | 1.6% | 50.0% | -6.3% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 4 | 2 | 3.3% | 100.0% | -5.8% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 5 | 2 | 1.6% | 50.0% | -9.2% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 6 | 2 | 0.4% | 50.0% | -9.3% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 7 | 2 | 2.7% | 50.0% | -7.4% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 8 | 2 | 5.7% | 100.0% | -6.1% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 9 | 2 | 8.4% | 100.0% | -4.2% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 10 | 2 | -0.2% | 50.0% | -12.4% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 11 | 2 | -5.3% | 0.0% | -13.2% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 12 | 2 | -4.8% | 0.0% | -12.0% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 13 | 2 | -9.7% | 0.0% | -13.7% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 14 | 2 | -15.6% | 0.0% | -15.4% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 15 | 2 | -19.9% | 0.0% | -15.8% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 16 | 2 | -19.3% | 0.0% | -14.4% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 17 | 2 | -16.5% | 0.0% | -12.7% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 18 | 2 | -21.3% | 0.0% | -11.0% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 19 | 2 | -25.7% | 0.0% | -13.5% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 20 | 2 | -25.8% | 0.0% | -20.1% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 21 | 2 | -26.9% | 0.0% | -22.9% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 22 | 2 | -24.2% | 0.0% | -21.3% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 23 | 2 | -20.3% | 0.0% | -19.3% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 24 | 2 | -20.0% | 0.0% | -18.9% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 25 | 2 | -19.1% | 0.0% | -20.5% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 26 | 2 | -16.9% | 0.0% | -18.5% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 27 | 2 | -13.3% | 0.0% | -17.2% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 28 | 2 | -9.9% | 0.0% | -18.7% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 29 | 2 | -10.8% | 0.0% | -20.0% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 30 | 2 | -15.6% | 0.0% | -20.9% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 31 | 2 | -20.4% | 0.0% | -22.0% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 32 | 2 | -18.5% | 0.0% | -23.3% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 33 | 2 | -13.0% | 0.0% | -24.8% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 34 | 2 | -12.3% | 0.0% | -26.9% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 35 | 2 | -8.0% | 0.0% | -25.3% |
| DYNAMIC PLUS | 10 | inverse_vol | thematic | 36 | 2 | -3.0% | 0.0% | -24.9% |
| DYNAMIC PLUS | 15 | equal | bond | 1 | 1 | -0.3% | 0.0% | 2.4% |
| DYNAMIC PLUS | 15 | equal | bond | 2 | 1 | 1.0% | 100.0% | -1.6% |
| DYNAMIC PLUS | 15 | equal | bond | 3 | 1 | -0.0% | 0.0% | -4.5% |
| DYNAMIC PLUS | 15 | equal | bond | 4 | 1 | 1.2% | 100.0% | 2.3% |
| DYNAMIC PLUS | 15 | equal | bond | 5 | 1 | 2.2% | 100.0% | 1.2% |
| DYNAMIC PLUS | 15 | equal | bond | 6 | 1 | 3.0% | 100.0% | -4.5% |
| DYNAMIC PLUS | 15 | equal | bond | 7 | 1 | 2.8% | 100.0% | -4.5% |
| DYNAMIC PLUS | 15 | equal | bond | 8 | 1 | 6.6% | 100.0% | 9.4% |
| DYNAMIC PLUS | 15 | equal | bond | 9 | 1 | 6.3% | 100.0% | 12.6% |
| DYNAMIC PLUS | 15 | equal | bond | 10 | 1 | 5.1% | 100.0% | 2.6% |
| DYNAMIC PLUS | 15 | equal | bond | 11 | 1 | 8.6% | 100.0% | 10.5% |
| DYNAMIC PLUS | 15 | equal | bond | 12 | 1 | 6.7% | 100.0% | -1.0% |
| DYNAMIC PLUS | 15 | equal | bond | 13 | 1 | 6.2% | 100.0% | -5.5% |
| DYNAMIC PLUS | 15 | equal | bond | 14 | 1 | 5.5% | 100.0% | -3.8% |
| DYNAMIC PLUS | 15 | equal | bond | 15 | 1 | 4.7% | 100.0% | -13.1% |
| DYNAMIC PLUS | 15 | equal | bond | 16 | 1 | 2.9% | 100.0% | -16.2% |
| DYNAMIC PLUS | 15 | equal | bond | 17 | 1 | 3.6% | 100.0% | -19.2% |
| DYNAMIC PLUS | 15 | equal | bond | 18 | 1 | 2.4% | 100.0% | -19.3% |
| DYNAMIC PLUS | 15 | equal | bond | 19 | 1 | 2.4% | 100.0% | -25.2% |
| DYNAMIC PLUS | 15 | equal | bond | 20 | 1 | 4.0% | 100.0% | -21.1% |
| DYNAMIC PLUS | 15 | equal | bond | 21 | 1 | 3.5% | 100.0% | -19.4% |
| DYNAMIC PLUS | 15 | equal | bond | 22 | 1 | 4.8% | 100.0% | -15.3% |
| DYNAMIC PLUS | 15 | equal | bond | 23 | 1 | 9.6% | 100.0% | -1.6% |
| DYNAMIC PLUS | 15 | equal | bond | 24 | 1 | 10.1% | 100.0% | 10.4% |
| DYNAMIC PLUS | 15 | equal | bond | 25 | 1 | 8.4% | 100.0% | -2.5% |
| DYNAMIC PLUS | 15 | equal | bond | 26 | 1 | 6.9% | 100.0% | -2.8% |
| DYNAMIC PLUS | 15 | equal | bond | 27 | 1 | 10.5% | 100.0% | 1.9% |
| DYNAMIC PLUS | 15 | equal | bond | 28 | 1 | 13.7% | 100.0% | -0.9% |
| DYNAMIC PLUS | 15 | equal | bond | 29 | 1 | 14.5% | 100.0% | -5.7% |
| DYNAMIC PLUS | 15 | equal | bond | 30 | 1 | 14.9% | 100.0% | -6.6% |
| DYNAMIC PLUS | 15 | equal | bond | 31 | 1 | 14.9% | 100.0% | -5.3% |
| DYNAMIC PLUS | 15 | equal | bond | 32 | 1 | 16.7% | 100.0% | 7.7% |
| DYNAMIC PLUS | 15 | equal | bond | 33 | 1 | 15.3% | 100.0% | 0.8% |
| DYNAMIC PLUS | 15 | equal | bond | 34 | 1 | 17.2% | 100.0% | 1.7% |
| DYNAMIC PLUS | 15 | equal | bond | 35 | 1 | 18.2% | 100.0% | -0.5% |
| DYNAMIC PLUS | 15 | equal | bond | 36 | 1 | 19.1% | 100.0% | -2.8% |
| DYNAMIC PLUS | 15 | equal | commodity | 1 | 2 | 6.3% | 100.0% | 2.5% |
| DYNAMIC PLUS | 15 | equal | commodity | 2 | 2 | 15.9% | 100.0% | 6.3% |
| DYNAMIC PLUS | 15 | equal | commodity | 3 | 2 | 20.4% | 100.0% | 11.4% |
| DYNAMIC PLUS | 15 | equal | commodity | 4 | 2 | 26.2% | 100.0% | 11.2% |
| DYNAMIC PLUS | 15 | equal | commodity | 5 | 2 | 20.8% | 100.0% | 5.6% |
| DYNAMIC PLUS | 15 | equal | commodity | 6 | 2 | 26.8% | 100.0% | 7.2% |
| DYNAMIC PLUS | 15 | equal | commodity | 7 | 2 | 24.6% | 100.0% | 6.6% |
| DYNAMIC PLUS | 15 | equal | commodity | 8 | 2 | 24.8% | 100.0% | 4.7% |
| DYNAMIC PLUS | 15 | equal | commodity | 9 | 2 | 24.2% | 100.0% | 6.7% |
| DYNAMIC PLUS | 15 | equal | commodity | 10 | 2 | 20.9% | 100.0% | 8.5% |
| DYNAMIC PLUS | 15 | equal | commodity | 11 | 2 | 13.0% | 50.0% | 7.3% |
| DYNAMIC PLUS | 15 | equal | commodity | 12 | 2 | 17.2% | 100.0% | 10.9% |
| DYNAMIC PLUS | 15 | equal | commodity | 13 | 2 | 7.1% | 100.0% | 7.3% |
| DYNAMIC PLUS | 15 | equal | commodity | 14 | 2 | 10.9% | 100.0% | 5.8% |
| DYNAMIC PLUS | 15 | equal | commodity | 15 | 2 | 13.1% | 100.0% | 5.9% |
| DYNAMIC PLUS | 15 | equal | commodity | 16 | 2 | 10.3% | 100.0% | 1.1% |
| DYNAMIC PLUS | 15 | equal | commodity | 17 | 2 | 13.4% | 100.0% | 0.6% |
| DYNAMIC PLUS | 15 | equal | commodity | 18 | 2 | 16.4% | 100.0% | 1.3% |
| DYNAMIC PLUS | 15 | equal | commodity | 19 | 2 | 9.3% | 50.0% | -1.4% |
| DYNAMIC PLUS | 15 | equal | commodity | 20 | 2 | 7.3% | 50.0% | -5.3% |
| DYNAMIC PLUS | 15 | equal | commodity | 21 | 2 | 7.8% | 100.0% | 0.5% |
| DYNAMIC PLUS | 15 | equal | commodity | 22 | 2 | 7.9% | 100.0% | -3.6% |
| DYNAMIC PLUS | 15 | equal | commodity | 23 | 2 | 11.1% | 100.0% | -2.3% |
| DYNAMIC PLUS | 15 | equal | commodity | 24 | 2 | 9.8% | 50.0% | -5.0% |
| DYNAMIC PLUS | 15 | equal | commodity | 25 | 2 | 14.9% | 100.0% | -2.4% |
| DYNAMIC PLUS | 15 | equal | commodity | 26 | 2 | 9.8% | 50.0% | -8.7% |
| DYNAMIC PLUS | 15 | equal | commodity | 27 | 2 | 86.2% | 100.0% | 64.5% |
| DYNAMIC PLUS | 15 | equal | commodity | 28 | 2 | 80.4% | 100.0% | 57.0% |
| DYNAMIC PLUS | 15 | equal | commodity | 29 | 2 | 84.1% | 100.0% | 57.2% |
| DYNAMIC PLUS | 15 | equal | commodity | 30 | 2 | 72.2% | 100.0% | 43.6% |
| DYNAMIC PLUS | 15 | equal | commodity | 31 | 2 | 73.3% | 100.0% | 43.7% |
| DYNAMIC PLUS | 15 | equal | commodity | 32 | 2 | 58.7% | 100.0% | 28.8% |
| DYNAMIC PLUS | 15 | equal | commodity | 33 | 2 | 57.2% | 100.0% | 24.8% |
| DYNAMIC PLUS | 15 | equal | commodity | 34 | 2 | 52.3% | 50.0% | 23.1% |
| DYNAMIC PLUS | 15 | equal | commodity | 35 | 2 | 51.2% | 50.0% | 15.5% |
| DYNAMIC PLUS | 15 | equal | commodity | 36 | 2 | 51.4% | 100.0% | 14.8% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 1 | 6 | -1.6% | 50.0% | 1.6% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 2 | 6 | -2.7% | 33.3% | -3.3% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 3 | 6 | -1.3% | 50.0% | -2.7% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 4 | 6 | -1.2% | 50.0% | -2.6% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 5 | 6 | 11.2% | 66.7% | 6.3% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 6 | 6 | -0.9% | 50.0% | -7.6% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 7 | 6 | 1.7% | 66.7% | -7.1% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 8 | 6 | 1.8% | 66.7% | -8.1% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 9 | 6 | 0.3% | 50.0% | -8.8% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 10 | 6 | -0.7% | 66.7% | -9.3% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 11 | 6 | -0.4% | 66.7% | -6.3% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 12 | 6 | -0.2% | 66.7% | -9.9% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 13 | 6 | -0.9% | 66.7% | -10.3% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 14 | 6 | -3.7% | 50.0% | -14.5% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 15 | 6 | 8.2% | 66.7% | -3.9% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 16 | 6 | 9.8% | 66.7% | -5.3% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 17 | 6 | 10.6% | 66.7% | -4.9% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 18 | 6 | -1.8% | 66.7% | -15.4% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 19 | 6 | 0.3% | 66.7% | -18.3% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 20 | 6 | -1.2% | 66.7% | -22.6% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 21 | 6 | 1.3% | 66.7% | -18.3% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 22 | 6 | 4.4% | 66.7% | -18.8% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 23 | 6 | 6.5% | 66.7% | -18.0% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 24 | 6 | 7.6% | 66.7% | -18.4% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 25 | 6 | 9.9% | 66.7% | -18.9% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 26 | 6 | 12.0% | 66.7% | -16.8% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 27 | 6 | 14.7% | 66.7% | -15.8% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 28 | 6 | 17.2% | 66.7% | -14.4% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 29 | 6 | 16.5% | 66.7% | -10.6% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 30 | 6 | 21.3% | 66.7% | -8.7% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 31 | 6 | 24.8% | 66.7% | -5.8% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 32 | 6 | 29.0% | 66.7% | -3.1% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 33 | 6 | 27.5% | 66.7% | -4.1% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 34 | 6 | 29.5% | 66.7% | -2.8% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 35 | 6 | 31.1% | 66.7% | -2.5% |
| DYNAMIC PLUS | 15 | equal | equity_global_sector | 36 | 6 | 33.2% | 66.7% | -0.9% |
| DYNAMIC PLUS | 15 | equal | geographic | 1 | 3 | -0.8% | 33.3% | -2.2% |
| DYNAMIC PLUS | 15 | equal | geographic | 2 | 3 | 1.5% | 66.7% | 0.8% |
| DYNAMIC PLUS | 15 | equal | geographic | 3 | 3 | -2.2% | 33.3% | -1.9% |
| DYNAMIC PLUS | 15 | equal | geographic | 4 | 3 | 0.1% | 33.3% | -3.1% |
| DYNAMIC PLUS | 15 | equal | geographic | 5 | 3 | 0.0% | 33.3% | -3.2% |
| DYNAMIC PLUS | 15 | equal | geographic | 6 | 3 | 3.0% | 100.0% | -0.2% |
| DYNAMIC PLUS | 15 | equal | geographic | 7 | 3 | 7.6% | 66.7% | 2.4% |
| DYNAMIC PLUS | 15 | equal | geographic | 8 | 3 | 8.7% | 66.7% | 5.7% |
| DYNAMIC PLUS | 15 | equal | geographic | 9 | 3 | 7.8% | 66.7% | 7.4% |
| DYNAMIC PLUS | 15 | equal | geographic | 10 | 3 | 8.0% | 66.7% | 3.5% |
| DYNAMIC PLUS | 15 | equal | geographic | 11 | 3 | 4.2% | 66.7% | -0.4% |
| DYNAMIC PLUS | 15 | equal | geographic | 12 | 3 | 2.0% | 66.7% | -1.1% |
| DYNAMIC PLUS | 15 | equal | geographic | 13 | 3 | -8.7% | 33.3% | -6.7% |
| DYNAMIC PLUS | 15 | equal | geographic | 14 | 3 | -7.3% | 33.3% | -9.2% |
| DYNAMIC PLUS | 15 | equal | geographic | 15 | 3 | -4.9% | 33.3% | -9.7% |
| DYNAMIC PLUS | 15 | equal | geographic | 16 | 3 | -2.7% | 33.3% | -7.6% |
| DYNAMIC PLUS | 15 | equal | geographic | 17 | 3 | -1.3% | 33.3% | -11.7% |
| DYNAMIC PLUS | 15 | equal | geographic | 18 | 3 | -5.4% | 33.3% | -18.2% |
| DYNAMIC PLUS | 15 | equal | geographic | 19 | 3 | -7.0% | 33.3% | -18.2% |
| DYNAMIC PLUS | 15 | equal | geographic | 20 | 3 | -6.8% | 0.0% | -20.3% |
| DYNAMIC PLUS | 15 | equal | geographic | 21 | 3 | -0.1% | 33.3% | -19.7% |
| DYNAMIC PLUS | 15 | equal | geographic | 22 | 3 | 2.8% | 66.7% | -20.8% |
| DYNAMIC PLUS | 15 | equal | geographic | 23 | 3 | 0.2% | 66.7% | -23.9% |
| DYNAMIC PLUS | 15 | equal | geographic | 24 | 3 | 4.0% | 66.7% | -22.9% |
| DYNAMIC PLUS | 15 | equal | geographic | 25 | 3 | 7.8% | 66.7% | -21.0% |
| DYNAMIC PLUS | 15 | equal | geographic | 26 | 3 | 9.2% | 66.7% | -22.9% |
| DYNAMIC PLUS | 15 | equal | geographic | 27 | 3 | 10.8% | 66.7% | -19.3% |
| DYNAMIC PLUS | 15 | equal | geographic | 28 | 3 | 13.7% | 66.7% | -19.9% |
| DYNAMIC PLUS | 15 | equal | geographic | 29 | 3 | 19.2% | 66.7% | -14.4% |
| DYNAMIC PLUS | 15 | equal | geographic | 30 | 3 | 20.6% | 66.7% | -17.0% |
| DYNAMIC PLUS | 15 | equal | geographic | 31 | 3 | 18.8% | 66.7% | -15.2% |
| DYNAMIC PLUS | 15 | equal | geographic | 32 | 3 | 24.2% | 100.0% | -11.5% |
| DYNAMIC PLUS | 15 | equal | geographic | 33 | 3 | 25.4% | 100.0% | -10.6% |
| DYNAMIC PLUS | 15 | equal | geographic | 34 | 3 | 28.6% | 100.0% | -6.5% |
| DYNAMIC PLUS | 15 | equal | geographic | 35 | 3 | 24.8% | 100.0% | -8.3% |
| DYNAMIC PLUS | 15 | equal | geographic | 36 | 3 | 21.7% | 100.0% | -7.5% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 1 | 84 | -0.3% | 45.2% | -1.0% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 2 | 83 | 250.9% | 55.4% | 248.9% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 3 | 82 | 739.3% | 57.3% | 736.0% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 4 | 81 | 431.0% | 56.8% | 426.8% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 5 | 81 | 438.0% | 65.4% | 433.3% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 6 | 80 | 213.2% | 62.5% | 207.1% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 7 | 79 | 145.0% | 64.6% | 137.4% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 8 | 78 | 245.0% | 59.0% | 236.6% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 9 | 77 | 191.2% | 57.1% | 182.2% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 10 | 76 | 200.4% | 61.8% | 190.4% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 11 | 75 | 222.9% | 61.3% | 211.4% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 12 | 74 | 195.2% | 62.2% | 182.6% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 13 | 73 | 312.2% | 57.5% | 298.1% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 14 | 72 | 763.2% | 55.6% | 747.6% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 15 | 71 | 601.9% | 60.6% | 585.3% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 16 | 70 | 570.7% | 60.0% | 552.7% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 17 | 69 | 673.9% | 60.9% | 654.8% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 18 | 68 | 686.7% | 67.6% | 666.1% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 19 | 67 | 959.5% | 55.2% | 937.3% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 20 | 66 | 1873.7% | 60.6% | 1850.2% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 21 | 65 | 2219.2% | 58.5% | 2194.5% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 22 | 64 | 2153.9% | 64.1% | 2128.4% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 23 | 63 | 1653.6% | 65.1% | 1627.5% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 24 | 62 | 1400.8% | 66.1% | 1373.3% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 25 | 61 | 519.5% | 70.5% | 491.4% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 26 | 60 | 667.1% | 68.3% | 638.3% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 27 | 59 | 1359.6% | 71.2% | 1330.1% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 28 | 58 | 933.5% | 65.5% | 904.0% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 29 | 57 | 387.7% | 61.4% | 357.0% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 30 | 56 | 257.0% | 66.1% | 225.4% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 31 | 55 | 237.7% | 61.8% | 204.6% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 32 | 54 | 307.6% | 63.0% | 274.1% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 33 | 53 | 152.3% | 62.3% | 117.0% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 34 | 52 | 157.9% | 65.4% | 121.5% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 35 | 51 | 226.9% | 66.7% | 189.4% |
| DYNAMIC PLUS | 15 | equal | leveraged_short | 36 | 50 | 294.4% | 70.0% | 255.4% |
| DYNAMIC PLUS | 15 | equal | mixed | 1 | 116 | 14.8% | 50.9% | 13.2% |
| DYNAMIC PLUS | 15 | equal | mixed | 2 | 116 | 12.3% | 51.7% | 10.1% |
| DYNAMIC PLUS | 15 | equal | mixed | 3 | 116 | 8.4% | 45.7% | 5.3% |
| DYNAMIC PLUS | 15 | equal | mixed | 4 | 116 | 7.7% | 50.9% | 3.6% |
| DYNAMIC PLUS | 15 | equal | mixed | 5 | 115 | 8.6% | 48.7% | 3.2% |
| DYNAMIC PLUS | 15 | equal | mixed | 6 | 115 | 9.6% | 53.9% | 3.6% |
| DYNAMIC PLUS | 15 | equal | mixed | 7 | 115 | 69.6% | 49.6% | 63.0% |
| DYNAMIC PLUS | 15 | equal | mixed | 8 | 115 | 74.3% | 48.7% | 66.6% |
| DYNAMIC PLUS | 15 | equal | mixed | 9 | 115 | 86.1% | 54.8% | 76.8% |
| DYNAMIC PLUS | 15 | equal | mixed | 10 | 115 | 99.1% | 56.5% | 88.9% |
| DYNAMIC PLUS | 15 | equal | mixed | 11 | 115 | 83.8% | 60.9% | 72.6% |
| DYNAMIC PLUS | 15 | equal | mixed | 12 | 115 | 86.9% | 59.1% | 74.9% |
| DYNAMIC PLUS | 15 | equal | mixed | 13 | 115 | 83.9% | 59.1% | 70.9% |
| DYNAMIC PLUS | 15 | equal | mixed | 14 | 115 | 73.7% | 60.0% | 60.1% |
| DYNAMIC PLUS | 15 | equal | mixed | 15 | 115 | 73.0% | 60.9% | 58.7% |
| DYNAMIC PLUS | 15 | equal | mixed | 16 | 115 | 71.1% | 57.4% | 56.0% |
| DYNAMIC PLUS | 15 | equal | mixed | 17 | 115 | 75.1% | 52.2% | 59.2% |
| DYNAMIC PLUS | 15 | equal | mixed | 18 | 115 | 80.9% | 54.8% | 64.1% |
| DYNAMIC PLUS | 15 | equal | mixed | 19 | 115 | 91.1% | 57.4% | 73.7% |
| DYNAMIC PLUS | 15 | equal | mixed | 20 | 115 | 95.5% | 54.8% | 77.3% |
| DYNAMIC PLUS | 15 | equal | mixed | 21 | 115 | 96.4% | 54.8% | 77.5% |
| DYNAMIC PLUS | 15 | equal | mixed | 22 | 115 | 102.6% | 60.0% | 82.7% |
| DYNAMIC PLUS | 15 | equal | mixed | 23 | 115 | 101.8% | 60.9% | 80.8% |
| DYNAMIC PLUS | 15 | equal | mixed | 24 | 115 | 100.5% | 64.3% | 78.8% |
| DYNAMIC PLUS | 15 | equal | mixed | 25 | 115 | 94.2% | 63.5% | 71.7% |
| DYNAMIC PLUS | 15 | equal | mixed | 26 | 115 | 102.2% | 59.1% | 78.6% |
| DYNAMIC PLUS | 15 | equal | mixed | 27 | 115 | 104.4% | 63.5% | 79.8% |
| DYNAMIC PLUS | 15 | equal | mixed | 28 | 115 | 110.9% | 67.8% | 85.1% |
| DYNAMIC PLUS | 15 | equal | mixed | 29 | 115 | 102.1% | 63.5% | 75.3% |
| DYNAMIC PLUS | 15 | equal | mixed | 30 | 115 | 107.8% | 64.3% | 80.4% |
| DYNAMIC PLUS | 15 | equal | mixed | 31 | 115 | 125.7% | 68.7% | 97.2% |
| DYNAMIC PLUS | 15 | equal | mixed | 32 | 115 | 144.1% | 67.0% | 114.0% |
| DYNAMIC PLUS | 15 | equal | mixed | 33 | 115 | 132.1% | 71.3% | 101.4% |
| DYNAMIC PLUS | 15 | equal | mixed | 34 | 115 | 130.1% | 72.2% | 98.2% |
| DYNAMIC PLUS | 15 | equal | mixed | 35 | 115 | 125.8% | 71.3% | 92.9% |
| DYNAMIC PLUS | 15 | equal | mixed | 36 | 115 | 122.8% | 69.6% | 89.1% |
| DYNAMIC PLUS | 15 | equal | thematic | 1 | 1 | -1.8% | 0.0% | -4.7% |
| DYNAMIC PLUS | 15 | equal | thematic | 2 | 1 | -0.1% | 0.0% | -7.3% |
| DYNAMIC PLUS | 15 | equal | thematic | 3 | 1 | -2.6% | 0.0% | -11.4% |
| DYNAMIC PLUS | 15 | equal | thematic | 4 | 1 | 3.9% | 100.0% | -6.3% |
| DYNAMIC PLUS | 15 | equal | thematic | 5 | 1 | -1.3% | 0.0% | -12.5% |
| DYNAMIC PLUS | 15 | equal | thematic | 6 | 1 | 0.9% | 100.0% | -12.7% |
| DYNAMIC PLUS | 15 | equal | thematic | 7 | 1 | -2.3% | 0.0% | -11.1% |
| DYNAMIC PLUS | 15 | equal | thematic | 8 | 1 | 2.8% | 100.0% | -11.8% |
| DYNAMIC PLUS | 15 | equal | thematic | 9 | 1 | 6.5% | 100.0% | -5.5% |
| DYNAMIC PLUS | 15 | equal | thematic | 10 | 1 | 3.0% | 100.0% | -13.4% |
| DYNAMIC PLUS | 15 | equal | thematic | 11 | 1 | -6.9% | 0.0% | -18.0% |
| DYNAMIC PLUS | 15 | equal | thematic | 12 | 1 | -7.5% | 0.0% | -15.1% |
| DYNAMIC PLUS | 15 | equal | thematic | 13 | 1 | -8.5% | 0.0% | -18.3% |
| DYNAMIC PLUS | 15 | equal | thematic | 14 | 1 | -16.3% | 0.0% | -17.2% |
| DYNAMIC PLUS | 15 | equal | thematic | 15 | 1 | -17.4% | 0.0% | -18.8% |
| DYNAMIC PLUS | 15 | equal | thematic | 16 | 1 | -22.3% | 0.0% | -15.4% |
| DYNAMIC PLUS | 15 | equal | thematic | 17 | 1 | -15.8% | 0.0% | -15.5% |
| DYNAMIC PLUS | 15 | equal | thematic | 18 | 1 | -18.5% | 0.0% | -13.9% |
| DYNAMIC PLUS | 15 | equal | thematic | 19 | 1 | -25.5% | 0.0% | -11.9% |
| DYNAMIC PLUS | 15 | equal | thematic | 20 | 1 | -27.6% | 0.0% | -19.5% |
| DYNAMIC PLUS | 15 | equal | thematic | 21 | 1 | -25.2% | 0.0% | -24.8% |
| DYNAMIC PLUS | 15 | equal | thematic | 22 | 1 | -29.2% | 0.0% | -24.1% |
| DYNAMIC PLUS | 15 | equal | thematic | 23 | 1 | -21.3% | 0.0% | -23.4% |
| DYNAMIC PLUS | 15 | equal | thematic | 24 | 1 | -22.8% | 0.0% | -21.5% |
| DYNAMIC PLUS | 15 | equal | thematic | 25 | 1 | -19.0% | 0.0% | -21.0% |
| DYNAMIC PLUS | 15 | equal | thematic | 26 | 1 | -19.8% | 0.0% | -23.4% |
| DYNAMIC PLUS | 15 | equal | thematic | 27 | 1 | -18.3% | 0.0% | -20.8% |
| DYNAMIC PLUS | 15 | equal | thematic | 28 | 1 | -15.6% | 0.0% | -24.0% |
| DYNAMIC PLUS | 15 | equal | thematic | 29 | 1 | -12.4% | 0.0% | -24.8% |
| DYNAMIC PLUS | 15 | equal | thematic | 30 | 1 | -17.6% | 0.0% | -26.7% |
| DYNAMIC PLUS | 15 | equal | thematic | 31 | 1 | -21.2% | 0.0% | -25.6% |
| DYNAMIC PLUS | 15 | equal | thematic | 32 | 1 | -25.6% | 0.0% | -27.3% |
| DYNAMIC PLUS | 15 | equal | thematic | 33 | 1 | -20.0% | 0.0% | -30.7% |
| DYNAMIC PLUS | 15 | equal | thematic | 34 | 1 | -16.4% | 0.0% | -32.5% |
| DYNAMIC PLUS | 15 | equal | thematic | 35 | 1 | -14.6% | 0.0% | -31.1% |
| DYNAMIC PLUS | 15 | equal | thematic | 36 | 1 | -9.4% | 0.0% | -31.1% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 1 | 1 | -0.3% | 0.0% | 2.4% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 2 | 1 | 1.0% | 100.0% | -1.6% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 3 | 1 | -0.0% | 0.0% | -4.5% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 4 | 1 | 1.2% | 100.0% | 2.3% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 5 | 1 | 2.2% | 100.0% | 1.2% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 6 | 1 | 3.0% | 100.0% | -4.5% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 7 | 1 | 2.8% | 100.0% | -4.5% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 8 | 1 | 6.6% | 100.0% | 9.4% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 9 | 1 | 6.3% | 100.0% | 12.6% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 10 | 1 | 5.1% | 100.0% | 2.6% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 11 | 1 | 8.6% | 100.0% | 10.5% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 12 | 1 | 6.7% | 100.0% | -1.0% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 13 | 1 | 6.2% | 100.0% | -5.5% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 14 | 1 | 5.5% | 100.0% | -3.8% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 15 | 1 | 4.7% | 100.0% | -13.1% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 16 | 1 | 2.9% | 100.0% | -16.2% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 17 | 1 | 3.6% | 100.0% | -19.2% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 18 | 1 | 2.4% | 100.0% | -19.3% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 19 | 1 | 2.4% | 100.0% | -25.2% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 20 | 1 | 4.0% | 100.0% | -21.1% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 21 | 1 | 3.5% | 100.0% | -19.4% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 22 | 1 | 4.8% | 100.0% | -15.3% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 23 | 1 | 9.6% | 100.0% | -1.6% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 24 | 1 | 10.1% | 100.0% | 10.4% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 25 | 1 | 8.4% | 100.0% | -2.5% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 26 | 1 | 6.9% | 100.0% | -2.8% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 27 | 1 | 10.5% | 100.0% | 1.9% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 28 | 1 | 13.7% | 100.0% | -0.9% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 29 | 1 | 14.5% | 100.0% | -5.7% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 30 | 1 | 14.9% | 100.0% | -6.6% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 31 | 1 | 14.9% | 100.0% | -5.3% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 32 | 1 | 16.7% | 100.0% | 7.7% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 33 | 1 | 15.3% | 100.0% | 0.8% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 34 | 1 | 17.2% | 100.0% | 1.7% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 35 | 1 | 18.2% | 100.0% | -0.5% |
| DYNAMIC PLUS | 15 | inverse_vol | bond | 36 | 1 | 19.1% | 100.0% | -2.8% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 1 | 2 | 6.3% | 100.0% | 2.5% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 2 | 2 | 15.9% | 100.0% | 6.3% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 3 | 2 | 20.4% | 100.0% | 11.4% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 4 | 2 | 26.2% | 100.0% | 11.2% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 5 | 2 | 20.8% | 100.0% | 5.6% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 6 | 2 | 26.8% | 100.0% | 7.2% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 7 | 2 | 24.6% | 100.0% | 6.6% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 8 | 2 | 24.8% | 100.0% | 4.7% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 9 | 2 | 24.2% | 100.0% | 6.7% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 10 | 2 | 20.9% | 100.0% | 8.5% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 11 | 2 | 13.0% | 50.0% | 7.3% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 12 | 2 | 17.2% | 100.0% | 10.9% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 13 | 2 | 7.1% | 100.0% | 7.3% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 14 | 2 | 10.9% | 100.0% | 5.8% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 15 | 2 | 13.1% | 100.0% | 5.9% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 16 | 2 | 10.3% | 100.0% | 1.1% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 17 | 2 | 13.4% | 100.0% | 0.6% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 18 | 2 | 16.4% | 100.0% | 1.3% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 19 | 2 | 9.3% | 50.0% | -1.4% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 20 | 2 | 7.3% | 50.0% | -5.3% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 21 | 2 | 7.8% | 100.0% | 0.5% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 22 | 2 | 7.9% | 100.0% | -3.6% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 23 | 2 | 11.1% | 100.0% | -2.3% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 24 | 2 | 9.8% | 50.0% | -5.0% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 25 | 2 | 14.9% | 100.0% | -2.4% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 26 | 2 | 9.8% | 50.0% | -8.7% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 27 | 2 | 86.2% | 100.0% | 64.5% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 28 | 2 | 80.4% | 100.0% | 57.0% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 29 | 2 | 84.1% | 100.0% | 57.2% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 30 | 2 | 72.2% | 100.0% | 43.6% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 31 | 2 | 73.3% | 100.0% | 43.7% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 32 | 2 | 58.7% | 100.0% | 28.8% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 33 | 2 | 57.2% | 100.0% | 24.8% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 34 | 2 | 52.3% | 50.0% | 23.1% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 35 | 2 | 51.2% | 50.0% | 15.5% |
| DYNAMIC PLUS | 15 | inverse_vol | commodity | 36 | 2 | 51.4% | 100.0% | 14.8% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 1 | 6 | -1.6% | 50.0% | 1.6% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 2 | 6 | -2.7% | 33.3% | -3.3% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 3 | 6 | -1.3% | 50.0% | -2.7% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 4 | 6 | -1.2% | 50.0% | -2.6% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 5 | 6 | 11.2% | 66.7% | 6.3% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 6 | 6 | -0.9% | 50.0% | -7.6% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 7 | 6 | 1.7% | 66.7% | -7.1% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 8 | 6 | 1.8% | 66.7% | -8.1% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 9 | 6 | 0.3% | 50.0% | -8.8% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 10 | 6 | -0.7% | 66.7% | -9.3% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 11 | 6 | -0.4% | 66.7% | -6.3% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 12 | 6 | -0.2% | 66.7% | -9.9% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 13 | 6 | -0.9% | 66.7% | -10.3% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 14 | 6 | -3.7% | 50.0% | -14.5% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 15 | 6 | 8.2% | 66.7% | -3.9% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 16 | 6 | 9.8% | 66.7% | -5.3% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 17 | 6 | 10.6% | 66.7% | -4.9% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 18 | 6 | -1.8% | 66.7% | -15.4% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 19 | 6 | 0.3% | 66.7% | -18.3% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 20 | 6 | -1.2% | 66.7% | -22.6% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 21 | 6 | 1.3% | 66.7% | -18.3% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 22 | 6 | 4.4% | 66.7% | -18.8% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 23 | 6 | 6.5% | 66.7% | -18.0% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 24 | 6 | 7.6% | 66.7% | -18.4% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 25 | 6 | 9.9% | 66.7% | -18.9% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 26 | 6 | 12.0% | 66.7% | -16.8% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 27 | 6 | 14.7% | 66.7% | -15.8% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 28 | 6 | 17.2% | 66.7% | -14.4% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 29 | 6 | 16.5% | 66.7% | -10.6% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 30 | 6 | 21.3% | 66.7% | -8.7% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 31 | 6 | 24.8% | 66.7% | -5.8% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 32 | 6 | 29.0% | 66.7% | -3.1% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 33 | 6 | 27.5% | 66.7% | -4.1% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 34 | 6 | 29.5% | 66.7% | -2.8% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 35 | 6 | 31.1% | 66.7% | -2.5% |
| DYNAMIC PLUS | 15 | inverse_vol | equity_global_sector | 36 | 6 | 33.2% | 66.7% | -0.9% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 1 | 3 | -0.8% | 33.3% | -2.2% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 2 | 3 | 1.5% | 66.7% | 0.8% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 3 | 3 | -2.2% | 33.3% | -1.9% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 4 | 3 | 0.1% | 33.3% | -3.1% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 5 | 3 | 0.0% | 33.3% | -3.2% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 6 | 3 | 3.0% | 100.0% | -0.2% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 7 | 3 | 7.6% | 66.7% | 2.4% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 8 | 3 | 8.7% | 66.7% | 5.7% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 9 | 3 | 7.8% | 66.7% | 7.4% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 10 | 3 | 8.0% | 66.7% | 3.5% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 11 | 3 | 4.2% | 66.7% | -0.4% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 12 | 3 | 2.0% | 66.7% | -1.1% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 13 | 3 | -8.7% | 33.3% | -6.7% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 14 | 3 | -7.3% | 33.3% | -9.2% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 15 | 3 | -4.9% | 33.3% | -9.7% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 16 | 3 | -2.7% | 33.3% | -7.6% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 17 | 3 | -1.3% | 33.3% | -11.7% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 18 | 3 | -5.4% | 33.3% | -18.2% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 19 | 3 | -7.0% | 33.3% | -18.2% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 20 | 3 | -6.8% | 0.0% | -20.3% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 21 | 3 | -0.1% | 33.3% | -19.7% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 22 | 3 | 2.8% | 66.7% | -20.8% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 23 | 3 | 0.2% | 66.7% | -23.9% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 24 | 3 | 4.0% | 66.7% | -22.9% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 25 | 3 | 7.8% | 66.7% | -21.0% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 26 | 3 | 9.2% | 66.7% | -22.9% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 27 | 3 | 10.8% | 66.7% | -19.3% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 28 | 3 | 13.7% | 66.7% | -19.9% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 29 | 3 | 19.2% | 66.7% | -14.4% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 30 | 3 | 20.6% | 66.7% | -17.0% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 31 | 3 | 18.8% | 66.7% | -15.2% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 32 | 3 | 24.2% | 100.0% | -11.5% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 33 | 3 | 25.4% | 100.0% | -10.6% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 34 | 3 | 28.6% | 100.0% | -6.5% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 35 | 3 | 24.8% | 100.0% | -8.3% |
| DYNAMIC PLUS | 15 | inverse_vol | geographic | 36 | 3 | 21.7% | 100.0% | -7.5% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 1 | 84 | -0.3% | 45.2% | -1.0% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 2 | 83 | 250.9% | 55.4% | 248.9% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 3 | 82 | 739.3% | 57.3% | 736.0% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 4 | 81 | 431.0% | 56.8% | 426.8% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 5 | 81 | 438.0% | 65.4% | 433.3% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 6 | 80 | 213.2% | 62.5% | 207.1% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 7 | 79 | 145.0% | 64.6% | 137.4% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 8 | 78 | 245.0% | 59.0% | 236.6% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 9 | 77 | 191.2% | 57.1% | 182.2% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 10 | 76 | 200.4% | 61.8% | 190.4% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 11 | 75 | 222.9% | 61.3% | 211.4% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 12 | 74 | 195.2% | 62.2% | 182.6% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 13 | 73 | 312.2% | 57.5% | 298.1% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 14 | 72 | 763.2% | 55.6% | 747.6% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 15 | 71 | 601.9% | 60.6% | 585.3% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 16 | 70 | 570.7% | 60.0% | 552.7% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 17 | 69 | 673.9% | 60.9% | 654.8% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 18 | 68 | 686.7% | 67.6% | 666.1% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 19 | 67 | 959.5% | 55.2% | 937.3% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 20 | 66 | 1873.7% | 60.6% | 1850.2% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 21 | 65 | 2219.2% | 58.5% | 2194.5% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 22 | 64 | 2153.9% | 64.1% | 2128.4% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 23 | 63 | 1653.6% | 65.1% | 1627.5% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 24 | 62 | 1400.8% | 66.1% | 1373.3% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 25 | 61 | 519.5% | 70.5% | 491.4% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 26 | 60 | 667.1% | 68.3% | 638.3% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 27 | 59 | 1359.6% | 71.2% | 1330.1% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 28 | 58 | 933.5% | 65.5% | 904.0% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 29 | 57 | 387.7% | 61.4% | 357.0% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 30 | 56 | 257.0% | 66.1% | 225.4% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 31 | 55 | 237.7% | 61.8% | 204.6% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 32 | 54 | 307.6% | 63.0% | 274.1% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 33 | 53 | 152.3% | 62.3% | 117.0% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 34 | 52 | 157.9% | 65.4% | 121.5% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 35 | 51 | 226.9% | 66.7% | 189.4% |
| DYNAMIC PLUS | 15 | inverse_vol | leveraged_short | 36 | 50 | 294.4% | 70.0% | 255.4% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 1 | 116 | 14.8% | 50.9% | 13.2% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 2 | 116 | 12.3% | 51.7% | 10.1% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 3 | 116 | 8.4% | 45.7% | 5.3% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 4 | 116 | 7.7% | 50.9% | 3.6% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 5 | 115 | 8.6% | 48.7% | 3.2% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 6 | 115 | 9.6% | 53.9% | 3.6% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 7 | 115 | 69.6% | 49.6% | 63.0% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 8 | 115 | 74.3% | 48.7% | 66.6% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 9 | 115 | 86.1% | 54.8% | 76.8% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 10 | 115 | 99.1% | 56.5% | 88.9% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 11 | 115 | 83.8% | 60.9% | 72.6% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 12 | 115 | 86.9% | 59.1% | 74.9% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 13 | 115 | 83.9% | 59.1% | 70.9% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 14 | 115 | 73.7% | 60.0% | 60.1% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 15 | 115 | 73.0% | 60.9% | 58.7% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 16 | 115 | 71.1% | 57.4% | 56.0% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 17 | 115 | 75.1% | 52.2% | 59.2% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 18 | 115 | 80.9% | 54.8% | 64.1% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 19 | 115 | 91.1% | 57.4% | 73.7% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 20 | 115 | 95.5% | 54.8% | 77.3% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 21 | 115 | 96.4% | 54.8% | 77.5% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 22 | 115 | 102.6% | 60.0% | 82.7% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 23 | 115 | 101.8% | 60.9% | 80.8% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 24 | 115 | 100.5% | 64.3% | 78.8% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 25 | 115 | 94.2% | 63.5% | 71.7% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 26 | 115 | 102.2% | 59.1% | 78.6% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 27 | 115 | 104.4% | 63.5% | 79.8% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 28 | 115 | 110.9% | 67.8% | 85.1% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 29 | 115 | 102.1% | 63.5% | 75.3% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 30 | 115 | 107.8% | 64.3% | 80.4% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 31 | 115 | 125.7% | 68.7% | 97.2% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 32 | 115 | 144.1% | 67.0% | 114.0% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 33 | 115 | 132.1% | 71.3% | 101.4% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 34 | 115 | 130.1% | 72.2% | 98.2% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 35 | 115 | 125.8% | 71.3% | 92.9% |
| DYNAMIC PLUS | 15 | inverse_vol | mixed | 36 | 115 | 122.8% | 69.6% | 89.1% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 1 | 1 | -1.8% | 0.0% | -4.7% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 2 | 1 | -0.1% | 0.0% | -7.3% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 3 | 1 | -2.6% | 0.0% | -11.4% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 4 | 1 | 3.9% | 100.0% | -6.3% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 5 | 1 | -1.3% | 0.0% | -12.5% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 6 | 1 | 0.9% | 100.0% | -12.7% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 7 | 1 | -2.3% | 0.0% | -11.1% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 8 | 1 | 2.8% | 100.0% | -11.8% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 9 | 1 | 6.5% | 100.0% | -5.5% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 10 | 1 | 3.0% | 100.0% | -13.4% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 11 | 1 | -6.9% | 0.0% | -18.0% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 12 | 1 | -7.5% | 0.0% | -15.1% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 13 | 1 | -8.5% | 0.0% | -18.3% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 14 | 1 | -16.3% | 0.0% | -17.2% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 15 | 1 | -17.4% | 0.0% | -18.8% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 16 | 1 | -22.3% | 0.0% | -15.4% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 17 | 1 | -15.8% | 0.0% | -15.5% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 18 | 1 | -18.5% | 0.0% | -13.9% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 19 | 1 | -25.5% | 0.0% | -11.9% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 20 | 1 | -27.6% | 0.0% | -19.5% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 21 | 1 | -25.2% | 0.0% | -24.8% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 22 | 1 | -29.2% | 0.0% | -24.1% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 23 | 1 | -21.3% | 0.0% | -23.4% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 24 | 1 | -22.8% | 0.0% | -21.5% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 25 | 1 | -19.0% | 0.0% | -21.0% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 26 | 1 | -19.8% | 0.0% | -23.4% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 27 | 1 | -18.3% | 0.0% | -20.8% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 28 | 1 | -15.6% | 0.0% | -24.0% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 29 | 1 | -12.4% | 0.0% | -24.8% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 30 | 1 | -17.6% | 0.0% | -26.7% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 31 | 1 | -21.2% | 0.0% | -25.6% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 32 | 1 | -25.6% | 0.0% | -27.3% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 33 | 1 | -20.0% | 0.0% | -30.7% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 34 | 1 | -16.4% | 0.0% | -32.5% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 35 | 1 | -14.6% | 0.0% | -31.1% |
| DYNAMIC PLUS | 15 | inverse_vol | thematic | 36 | 1 | -9.4% | 0.0% | -31.1% |
| MOMENTUM | 5 | equal | bond | 1 | 1 | -2.8% | 0.0% | -12.1% |
| MOMENTUM | 5 | equal | bond | 2 | 1 | -8.6% | 0.0% | -31.8% |
| MOMENTUM | 5 | equal | bond | 3 | 1 | -13.6% | 0.0% | -49.7% |
| MOMENTUM | 5 | equal | bond | 4 | 1 | -12.6% | 0.0% | -46.6% |
| MOMENTUM | 5 | equal | bond | 5 | 1 | -13.8% | 0.0% | -60.4% |
| MOMENTUM | 5 | equal | bond | 6 | 1 | -14.3% | 0.0% | -65.3% |
| MOMENTUM | 5 | equal | bond | 7 | 1 | -15.1% | 0.0% | -73.4% |
| MOMENTUM | 5 | equal | bond | 8 | 1 | -15.5% | 0.0% | -69.5% |
| MOMENTUM | 5 | equal | bond | 9 | 1 | -15.2% | 0.0% | -77.6% |
| MOMENTUM | 5 | equal | bond | 10 | 1 | -17.3% | 0.0% | -82.8% |
| MOMENTUM | 5 | equal | bond | 11 | 1 | -14.5% | 0.0% | -71.2% |
| MOMENTUM | 5 | equal | bond | 12 | 1 | -13.3% | 0.0% | -73.3% |
| MOMENTUM | 5 | equal | bond | 13 | 1 | -14.8% | 0.0% | -85.0% |
| MOMENTUM | 5 | equal | bond | 14 | 1 | -14.2% | 0.0% | -84.0% |
| MOMENTUM | 5 | equal | bond | 15 | 1 | -10.6% | 0.0% | -64.5% |
| MOMENTUM | 5 | equal | bond | 16 | 1 | -10.4% | 0.0% | -58.8% |
| MOMENTUM | 5 | equal | bond | 17 | 1 | -12.2% | 0.0% | -74.5% |
| MOMENTUM | 5 | equal | bond | 18 | 1 | -5.8% | 0.0% | -61.1% |
| MOMENTUM | 5 | equal | bond | 19 | 1 | -10.1% | 0.0% | -80.7% |
| MOMENTUM | 5 | equal | bond | 20 | 1 | -12.4% | 0.0% | -89.4% |
| MOMENTUM | 5 | equal | bond | 21 | 1 | -13.0% | 0.0% | -86.1% |
| MOMENTUM | 5 | equal | bond | 22 | 1 | -16.3% | 0.0% | -102.9% |
| MOMENTUM | 5 | equal | bond | 23 | 1 | -18.1% | 0.0% | -106.6% |
| MOMENTUM | 5 | equal | bond | 24 | 1 | -19.1% | 0.0% | -113.5% |
| MOMENTUM | 5 | equal | bond | 25 | 1 | -19.5% | 0.0% | -112.2% |
| MOMENTUM | 5 | equal | bond | 26 | 1 | -21.1% | 0.0% | -123.1% |
| MOMENTUM | 5 | equal | bond | 27 | 1 | -18.3% | 0.0% | -116.4% |
| MOMENTUM | 5 | equal | bond | 28 | 1 | -19.7% | 0.0% | -114.3% |
| MOMENTUM | 5 | equal | bond | 29 | 1 | -18.1% | 0.0% | -108.3% |
| MOMENTUM | 5 | equal | bond | 30 | 1 | -10.6% | 0.0% | -86.8% |
| MOMENTUM | 5 | equal | bond | 31 | 1 | -7.4% | 0.0% | -65.2% |
| MOMENTUM | 5 | equal | bond | 32 | 1 | -13.3% | 0.0% | -88.9% |
| MOMENTUM | 5 | equal | bond | 33 | 1 | -13.7% | 0.0% | -87.3% |
| MOMENTUM | 5 | equal | bond | 34 | 1 | -8.7% | 0.0% | -80.6% |
| MOMENTUM | 5 | equal | bond | 35 | 1 | -10.1% | 0.0% | -91.4% |
| MOMENTUM | 5 | equal | bond | 36 | 1 | -10.8% | 0.0% | -101.1% |
| MOMENTUM | 5 | equal | commodity | 1 | 13 | 1.0% | 38.5% | -0.5% |
| MOMENTUM | 5 | equal | commodity | 2 | 13 | 1.0% | 38.5% | -1.4% |
| MOMENTUM | 5 | equal | commodity | 3 | 13 | 2.6% | 38.5% | -1.3% |
| MOMENTUM | 5 | equal | commodity | 4 | 13 | 0.9% | 46.2% | -4.5% |
| MOMENTUM | 5 | equal | commodity | 5 | 13 | 206.4% | 46.2% | 199.5% |
| MOMENTUM | 5 | equal | commodity | 6 | 13 | 216.8% | 53.8% | 208.4% |
| MOMENTUM | 5 | equal | commodity | 7 | 13 | 2.1% | 53.8% | -7.0% |
| MOMENTUM | 5 | equal | commodity | 8 | 13 | 212.6% | 61.5% | 203.5% |
| MOMENTUM | 5 | equal | commodity | 9 | 13 | 210.3% | 61.5% | 199.6% |
| MOMENTUM | 5 | equal | commodity | 10 | 13 | 221.3% | 69.2% | 210.1% |
| MOMENTUM | 5 | equal | commodity | 11 | 13 | -0.5% | 61.5% | -12.6% |
| MOMENTUM | 5 | equal | commodity | 12 | 13 | -0.7% | 61.5% | -13.4% |
| MOMENTUM | 5 | equal | commodity | 13 | 13 | -1.6% | 46.2% | -15.4% |
| MOMENTUM | 5 | equal | commodity | 14 | 13 | -2.9% | 38.5% | -17.4% |
| MOMENTUM | 5 | equal | commodity | 15 | 13 | 219.2% | 53.8% | 204.1% |
| MOMENTUM | 5 | equal | commodity | 16 | 13 | 447.8% | 38.5% | 433.0% |
| MOMENTUM | 5 | equal | commodity | 17 | 13 | 454.2% | 38.5% | 438.4% |
| MOMENTUM | 5 | equal | commodity | 18 | 13 | 232.9% | 15.4% | 217.4% |
| MOMENTUM | 5 | equal | commodity | 19 | 13 | -10.7% | 7.7% | -26.0% |
| MOMENTUM | 5 | equal | commodity | 20 | 13 | -11.8% | 7.7% | -26.7% |
| MOMENTUM | 5 | equal | commodity | 21 | 13 | -13.8% | 7.7% | -28.6% |
| MOMENTUM | 5 | equal | commodity | 22 | 13 | -14.6% | 7.7% | -29.5% |
| MOMENTUM | 5 | equal | commodity | 23 | 13 | -16.6% | 7.7% | -31.9% |
| MOMENTUM | 5 | equal | commodity | 24 | 13 | -17.2% | 7.7% | -31.9% |
| MOMENTUM | 5 | equal | commodity | 25 | 13 | -19.1% | 7.7% | -33.0% |
| MOMENTUM | 5 | equal | commodity | 26 | 13 | -20.0% | 7.7% | -32.6% |
| MOMENTUM | 5 | equal | commodity | 27 | 13 | -22.5% | 0.0% | -34.9% |
| MOMENTUM | 5 | equal | commodity | 28 | 13 | -23.5% | 0.0% | -34.9% |
| MOMENTUM | 5 | equal | commodity | 29 | 13 | -24.6% | 0.0% | -36.0% |
| MOMENTUM | 5 | equal | commodity | 30 | 13 | -25.2% | 0.0% | -37.8% |
| MOMENTUM | 5 | equal | commodity | 31 | 13 | -25.6% | 0.0% | -39.1% |
| MOMENTUM | 5 | equal | commodity | 32 | 13 | -27.0% | 0.0% | -41.7% |
| MOMENTUM | 5 | equal | commodity | 33 | 13 | -27.5% | 0.0% | -42.2% |
| MOMENTUM | 5 | equal | commodity | 34 | 13 | -28.0% | 0.0% | -44.0% |
| MOMENTUM | 5 | equal | commodity | 35 | 13 | -28.7% | 0.0% | -46.1% |
| MOMENTUM | 5 | equal | commodity | 36 | 13 | -28.7% | 0.0% | -46.9% |
| MOMENTUM | 5 | equal | equity_global_sector | 1 | 1 | -15.4% | 0.0% | -6.1% |
| MOMENTUM | 5 | equal | equity_global_sector | 2 | 1 | -16.8% | 0.0% | -4.2% |
| MOMENTUM | 5 | equal | equity_global_sector | 3 | 1 | -3.6% | 0.0% | 0.8% |
| MOMENTUM | 5 | equal | equity_global_sector | 4 | 1 | -4.8% | 0.0% | 3.7% |
| MOMENTUM | 5 | equal | equity_global_sector | 5 | 1 | 16.3% | 100.0% | 15.9% |
| MOMENTUM | 5 | equal | equity_global_sector | 6 | 1 | 41.2% | 100.0% | 37.0% |
| MOMENTUM | 5 | equal | equity_global_sector | 7 | 1 | 33.1% | 100.0% | 31.2% |
| MOMENTUM | 5 | equal | equity_global_sector | 8 | 1 | 49.3% | 100.0% | 39.4% |
| MOMENTUM | 5 | equal | equity_global_sector | 9 | 1 | 70.4% | 100.0% | 59.3% |
| MOMENTUM | 5 | equal | equity_global_sector | 10 | 1 | 60.8% | 100.0% | 46.3% |
| MOMENTUM | 5 | equal | equity_global_sector | 11 | 1 | 40.2% | 100.0% | 26.7% |
| MOMENTUM | 5 | equal | equity_global_sector | 12 | 1 | 24.1% | 100.0% | 5.2% |
| MOMENTUM | 5 | equal | equity_global_sector | 13 | 1 | 20.8% | 100.0% | 4.1% |
| MOMENTUM | 5 | equal | equity_global_sector | 14 | 1 | 36.6% | 100.0% | 22.0% |
| MOMENTUM | 5 | equal | equity_global_sector | 15 | 1 | 55.3% | 100.0% | 43.3% |
| MOMENTUM | 5 | equal | equity_global_sector | 16 | 1 | 41.1% | 100.0% | 37.4% |
| MOMENTUM | 5 | equal | equity_global_sector | 17 | 1 | 16.6% | 100.0% | 23.6% |
| MOMENTUM | 5 | equal | equity_global_sector | 18 | 1 | 22.9% | 100.0% | 19.5% |
| MOMENTUM | 5 | equal | equity_global_sector | 19 | 1 | 8.2% | 100.0% | 5.9% |
| MOMENTUM | 5 | equal | equity_global_sector | 20 | 1 | 9.0% | 100.0% | 7.7% |
| MOMENTUM | 5 | equal | equity_global_sector | 21 | 1 | 3.0% | 100.0% | -3.8% |
| MOMENTUM | 5 | equal | equity_global_sector | 22 | 1 | 23.4% | 100.0% | 11.3% |
| MOMENTUM | 5 | equal | equity_global_sector | 23 | 1 | 4.3% | 100.0% | -9.1% |
| MOMENTUM | 5 | equal | equity_global_sector | 24 | 1 | -4.6% | 0.0% | -16.7% |
| MOMENTUM | 5 | equal | equity_global_sector | 25 | 1 | -11.8% | 0.0% | -13.4% |
| MOMENTUM | 5 | equal | equity_global_sector | 26 | 1 | -7.7% | 0.0% | -14.5% |
| MOMENTUM | 5 | equal | equity_global_sector | 27 | 1 | 4.8% | 100.0% | -2.9% |
| MOMENTUM | 5 | equal | equity_global_sector | 28 | 1 | -7.4% | 0.0% | -18.1% |
| MOMENTUM | 5 | equal | equity_global_sector | 29 | 1 | -7.0% | 0.0% | -20.7% |
| MOMENTUM | 5 | equal | equity_global_sector | 30 | 1 | -13.4% | 0.0% | -26.5% |
| MOMENTUM | 5 | equal | equity_global_sector | 31 | 1 | -12.4% | 0.0% | -27.3% |
| MOMENTUM | 5 | equal | equity_global_sector | 32 | 1 | -11.9% | 0.0% | -30.1% |
| MOMENTUM | 5 | equal | equity_global_sector | 33 | 1 | -11.2% | 0.0% | -33.9% |
| MOMENTUM | 5 | equal | equity_global_sector | 34 | 1 | -9.5% | 0.0% | -32.1% |
| MOMENTUM | 5 | equal | equity_global_sector | 35 | 1 | -6.8% | 0.0% | -31.6% |
| MOMENTUM | 5 | equal | equity_global_sector | 36 | 1 | -11.0% | 0.0% | -39.4% |
| MOMENTUM | 5 | equal | leveraged_short | 1 | 174 | 70.4% | 52.3% | 69.3% |
| MOMENTUM | 5 | equal | leveraged_short | 2 | 173 | 60.3% | 48.0% | 58.4% |
| MOMENTUM | 5 | equal | leveraged_short | 3 | 172 | 2030.8% | 48.8% | 2028.0% |
| MOMENTUM | 5 | equal | leveraged_short | 4 | 171 | 794.9% | 42.1% | 791.1% |
| MOMENTUM | 5 | equal | leveraged_short | 5 | 170 | 1015.3% | 41.8% | 1010.7% |
| MOMENTUM | 5 | equal | leveraged_short | 6 | 169 | 373.4% | 42.0% | 367.8% |
| MOMENTUM | 5 | equal | leveraged_short | 7 | 168 | 122.9% | 43.5% | 116.2% |
| MOMENTUM | 5 | equal | leveraged_short | 8 | 167 | 46.8% | 43.7% | 39.0% |
| MOMENTUM | 5 | equal | leveraged_short | 9 | 166 | 78.4% | 48.8% | 69.7% |
| MOMENTUM | 5 | equal | leveraged_short | 10 | 165 | 56.8% | 46.7% | 47.2% |
| MOMENTUM | 5 | equal | leveraged_short | 11 | 164 | 82.1% | 41.5% | 71.6% |
| MOMENTUM | 5 | equal | leveraged_short | 12 | 163 | 60.9% | 44.2% | 49.6% |
| MOMENTUM | 5 | equal | leveraged_short | 13 | 162 | 56.8% | 43.8% | 44.3% |
| MOMENTUM | 5 | equal | leveraged_short | 14 | 161 | 1760.7% | 42.9% | 1747.0% |
| MOMENTUM | 5 | equal | leveraged_short | 15 | 160 | 1254.0% | 40.0% | 1239.3% |
| MOMENTUM | 5 | equal | leveraged_short | 16 | 159 | 968.7% | 34.0% | 952.6% |
| MOMENTUM | 5 | equal | leveraged_short | 17 | 158 | 1379.5% | 36.7% | 1362.3% |
| MOMENTUM | 5 | equal | leveraged_short | 18 | 157 | 1363.7% | 36.3% | 1345.3% |
| MOMENTUM | 5 | equal | leveraged_short | 19 | 156 | 1595.9% | 34.6% | 1576.1% |
| MOMENTUM | 5 | equal | leveraged_short | 20 | 155 | 4385.0% | 37.4% | 4364.1% |
| MOMENTUM | 5 | equal | leveraged_short | 21 | 154 | 5339.3% | 37.7% | 5317.3% |
| MOMENTUM | 5 | equal | leveraged_short | 22 | 153 | 5414.5% | 39.2% | 5391.4% |
| MOMENTUM | 5 | equal | leveraged_short | 23 | 152 | 3766.3% | 36.2% | 3742.2% |
| MOMENTUM | 5 | equal | leveraged_short | 24 | 151 | 3652.4% | 37.7% | 3627.2% |
| MOMENTUM | 5 | equal | leveraged_short | 25 | 150 | 955.4% | 36.7% | 929.2% |
| MOMENTUM | 5 | equal | leveraged_short | 26 | 149 | 862.9% | 37.6% | 835.8% |
| MOMENTUM | 5 | equal | leveraged_short | 27 | 148 | 3244.2% | 37.8% | 3216.2% |
| MOMENTUM | 5 | equal | leveraged_short | 28 | 147 | 2028.0% | 38.1% | 1999.0% |
| MOMENTUM | 5 | equal | leveraged_short | 29 | 146 | 526.8% | 38.4% | 497.0% |
| MOMENTUM | 5 | equal | leveraged_short | 30 | 145 | 185.6% | 33.8% | 154.6% |
| MOMENTUM | 5 | equal | leveraged_short | 31 | 144 | 217.8% | 36.1% | 185.4% |
| MOMENTUM | 5 | equal | leveraged_short | 32 | 143 | 441.3% | 35.7% | 408.0% |
| MOMENTUM | 5 | equal | leveraged_short | 33 | 142 | 47.2% | 39.4% | 12.6% |
| MOMENTUM | 5 | equal | leveraged_short | 34 | 141 | 64.3% | 37.6% | 28.9% |
| MOMENTUM | 5 | equal | leveraged_short | 35 | 140 | 74.9% | 40.0% | 38.5% |
| MOMENTUM | 5 | equal | leveraged_short | 36 | 139 | 110.6% | 41.7% | 73.3% |
| MOMENTUM | 5 | equal | mixed | 1 | 21 | 136.5% | 38.1% | 135.8% |
| MOMENTUM | 5 | equal | mixed | 2 | 21 | -2.9% | 52.4% | -6.0% |
| MOMENTUM | 5 | equal | mixed | 3 | 21 | -4.3% | 47.6% | -8.1% |
| MOMENTUM | 5 | equal | mixed | 4 | 21 | 100.8% | 38.1% | 95.7% |
| MOMENTUM | 5 | equal | mixed | 5 | 21 | 99.2% | 47.6% | 93.3% |
| MOMENTUM | 5 | equal | mixed | 6 | 21 | -6.7% | 28.6% | -13.1% |
| MOMENTUM | 5 | equal | mixed | 7 | 21 | -4.8% | 28.6% | -11.5% |
| MOMENTUM | 5 | equal | mixed | 8 | 21 | -3.4% | 52.4% | -9.6% |
| MOMENTUM | 5 | equal | mixed | 9 | 21 | -4.8% | 33.3% | -12.1% |
| MOMENTUM | 5 | equal | mixed | 10 | 21 | 132.7% | 38.1% | 123.4% |
| MOMENTUM | 5 | equal | mixed | 11 | 21 | -4.0% | 33.3% | -15.0% |
| MOMENTUM | 5 | equal | mixed | 12 | 21 | 155.2% | 42.9% | 142.4% |
| MOMENTUM | 5 | equal | mixed | 13 | 21 | 148.7% | 38.1% | 135.8% |
| MOMENTUM | 5 | equal | mixed | 14 | 21 | -5.5% | 33.3% | -18.2% |
| MOMENTUM | 5 | equal | mixed | 15 | 21 | -11.5% | 23.8% | -25.5% |
| MOMENTUM | 5 | equal | mixed | 16 | 21 | -13.3% | 28.6% | -27.8% |
| MOMENTUM | 5 | equal | mixed | 17 | 21 | -15.1% | 23.8% | -30.9% |
| MOMENTUM | 5 | equal | mixed | 18 | 21 | -16.8% | 23.8% | -32.8% |
| MOMENTUM | 5 | equal | mixed | 19 | 21 | -16.3% | 23.8% | -32.4% |
| MOMENTUM | 5 | equal | mixed | 20 | 21 | -14.6% | 28.6% | -31.1% |
| MOMENTUM | 5 | equal | mixed | 21 | 21 | -12.4% | 28.6% | -28.7% |
| MOMENTUM | 5 | equal | mixed | 22 | 21 | -13.7% | 19.0% | -30.4% |
| MOMENTUM | 5 | equal | mixed | 23 | 21 | -12.3% | 23.8% | -29.5% |
| MOMENTUM | 5 | equal | mixed | 24 | 21 | -12.4% | 28.6% | -29.5% |
| MOMENTUM | 5 | equal | mixed | 25 | 21 | -12.9% | 28.6% | -32.4% |
| MOMENTUM | 5 | equal | mixed | 26 | 21 | -12.4% | 19.0% | -32.6% |
| MOMENTUM | 5 | equal | mixed | 27 | 21 | -9.0% | 19.0% | -31.4% |
| MOMENTUM | 5 | equal | mixed | 28 | 21 | 146.4% | 23.8% | 122.4% |
| MOMENTUM | 5 | equal | mixed | 29 | 21 | -9.6% | 19.0% | -34.9% |
| MOMENTUM | 5 | equal | mixed | 30 | 21 | -10.1% | 23.8% | -34.8% |
| MOMENTUM | 5 | equal | mixed | 31 | 21 | -6.5% | 23.8% | -31.5% |
| MOMENTUM | 5 | equal | mixed | 32 | 21 | 156.7% | 28.6% | 130.4% |
| MOMENTUM | 5 | equal | mixed | 33 | 21 | -4.8% | 23.8% | -31.4% |
| MOMENTUM | 5 | equal | mixed | 34 | 21 | -6.6% | 23.8% | -35.5% |
| MOMENTUM | 5 | equal | mixed | 35 | 21 | -5.8% | 19.0% | -35.6% |
| MOMENTUM | 5 | equal | mixed | 36 | 21 | -8.8% | 28.6% | -38.8% |
| MOMENTUM | 5 | equal | thematic | 1 | 3 | 2.8% | 66.7% | -0.4% |
| MOMENTUM | 5 | equal | thematic | 2 | 3 | 7.8% | 100.0% | 2.2% |
| MOMENTUM | 5 | equal | thematic | 3 | 3 | 5.4% | 100.0% | -3.0% |
| MOMENTUM | 5 | equal | thematic | 4 | 3 | 3.0% | 66.7% | -7.4% |
| MOMENTUM | 5 | equal | thematic | 5 | 3 | 8.9% | 100.0% | -3.9% |
| MOMENTUM | 5 | equal | thematic | 6 | 3 | 8.7% | 100.0% | -5.8% |
| MOMENTUM | 5 | equal | thematic | 7 | 3 | 11.5% | 100.0% | -2.7% |
| MOMENTUM | 5 | equal | thematic | 8 | 3 | 14.9% | 100.0% | 0.0% |
| MOMENTUM | 5 | equal | thematic | 9 | 3 | 22.0% | 100.0% | 5.1% |
| MOMENTUM | 5 | equal | thematic | 10 | 3 | 20.3% | 100.0% | 4.6% |
| MOMENTUM | 5 | equal | thematic | 11 | 3 | 15.3% | 66.7% | -2.2% |
| MOMENTUM | 5 | equal | thematic | 12 | 3 | 9.7% | 33.3% | -4.0% |
| MOMENTUM | 5 | equal | thematic | 13 | 3 | 10.3% | 66.7% | -4.4% |
| MOMENTUM | 5 | equal | thematic | 14 | 3 | -1.2% | 66.7% | -11.7% |
| MOMENTUM | 5 | equal | thematic | 15 | 3 | -10.9% | 0.0% | -17.4% |
| MOMENTUM | 5 | equal | thematic | 16 | 3 | -16.9% | 33.3% | -21.6% |
| MOMENTUM | 5 | equal | thematic | 17 | 3 | -21.3% | 0.0% | -22.2% |
| MOMENTUM | 5 | equal | thematic | 18 | 3 | -20.6% | 0.0% | -22.4% |
| MOMENTUM | 5 | equal | thematic | 19 | 3 | -26.2% | 0.0% | -20.7% |
| MOMENTUM | 5 | equal | thematic | 20 | 3 | -26.7% | 0.0% | -22.3% |
| MOMENTUM | 5 | equal | thematic | 21 | 3 | -27.9% | 0.0% | -26.3% |
| MOMENTUM | 5 | equal | thematic | 22 | 3 | -32.6% | 0.0% | -28.9% |
| MOMENTUM | 5 | equal | thematic | 23 | 3 | -32.0% | 0.0% | -31.1% |
| MOMENTUM | 5 | equal | thematic | 24 | 3 | -30.5% | 0.0% | -33.7% |
| MOMENTUM | 5 | equal | thematic | 25 | 3 | -32.3% | 0.0% | -33.7% |
| MOMENTUM | 5 | equal | thematic | 26 | 3 | -31.4% | 0.0% | -37.0% |
| MOMENTUM | 5 | equal | thematic | 27 | 3 | -31.0% | 0.0% | -35.6% |
| MOMENTUM | 5 | equal | thematic | 28 | 3 | -25.8% | 0.0% | -33.2% |
| MOMENTUM | 5 | equal | thematic | 29 | 3 | -23.5% | 0.0% | -34.8% |
| MOMENTUM | 5 | equal | thematic | 30 | 3 | -21.7% | 0.0% | -32.8% |
| MOMENTUM | 5 | equal | thematic | 31 | 3 | -24.6% | 0.0% | -35.2% |
| MOMENTUM | 5 | equal | thematic | 32 | 3 | -26.8% | 0.0% | -36.3% |
| MOMENTUM | 5 | equal | thematic | 33 | 3 | -27.0% | 0.0% | -37.5% |
| MOMENTUM | 5 | equal | thematic | 34 | 3 | -22.6% | 0.0% | -36.3% |
| MOMENTUM | 5 | equal | thematic | 35 | 3 | -21.1% | 0.0% | -35.7% |
| MOMENTUM | 5 | equal | thematic | 36 | 3 | -16.6% | 0.0% | -36.3% |
| MOMENTUM | 5 | inverse_vol | commodity | 1 | 14 | 0.4% | 35.7% | -0.8% |
| MOMENTUM | 5 | inverse_vol | commodity | 2 | 14 | 0.5% | 42.9% | -2.6% |
| MOMENTUM | 5 | inverse_vol | commodity | 3 | 14 | 0.6% | 42.9% | -3.1% |
| MOMENTUM | 5 | inverse_vol | commodity | 4 | 14 | 0.7% | 42.9% | -4.6% |
| MOMENTUM | 5 | inverse_vol | commodity | 5 | 14 | 0.5% | 50.0% | -5.0% |
| MOMENTUM | 5 | inverse_vol | commodity | 6 | 14 | 96.0% | 57.1% | 90.1% |
| MOMENTUM | 5 | inverse_vol | commodity | 7 | 14 | 1.8% | 57.1% | -5.6% |
| MOMENTUM | 5 | inverse_vol | commodity | 8 | 14 | -1.9% | 42.9% | -8.0% |
| MOMENTUM | 5 | inverse_vol | commodity | 9 | 14 | -0.2% | 57.1% | -7.6% |
| MOMENTUM | 5 | inverse_vol | commodity | 10 | 14 | -1.1% | 57.1% | -8.7% |
| MOMENTUM | 5 | inverse_vol | commodity | 11 | 14 | -1.3% | 57.1% | -9.2% |
| MOMENTUM | 5 | inverse_vol | commodity | 12 | 14 | 0.1% | 57.1% | -8.7% |
| MOMENTUM | 5 | inverse_vol | commodity | 13 | 14 | -0.5% | 57.1% | -9.9% |
| MOMENTUM | 5 | inverse_vol | commodity | 14 | 14 | -2.2% | 50.0% | -11.0% |
| MOMENTUM | 5 | inverse_vol | commodity | 15 | 14 | -2.3% | 57.1% | -13.2% |
| MOMENTUM | 5 | inverse_vol | commodity | 16 | 14 | 97.5% | 57.1% | 86.8% |
| MOMENTUM | 5 | inverse_vol | commodity | 17 | 14 | 93.2% | 57.1% | 80.9% |
| MOMENTUM | 5 | inverse_vol | commodity | 18 | 14 | 98.2% | 57.1% | 86.1% |
| MOMENTUM | 5 | inverse_vol | commodity | 19 | 14 | -10.1% | 35.7% | -21.5% |
| MOMENTUM | 5 | inverse_vol | commodity | 20 | 14 | -11.2% | 28.6% | -22.6% |
| MOMENTUM | 5 | inverse_vol | commodity | 21 | 14 | -12.1% | 28.6% | -23.9% |
| MOMENTUM | 5 | inverse_vol | commodity | 22 | 14 | -11.8% | 14.3% | -23.4% |
| MOMENTUM | 5 | inverse_vol | commodity | 23 | 14 | -14.6% | 14.3% | -27.0% |
| MOMENTUM | 5 | inverse_vol | commodity | 24 | 14 | -16.1% | 7.1% | -28.1% |
| MOMENTUM | 5 | inverse_vol | commodity | 25 | 14 | -17.3% | 14.3% | -29.0% |
| MOMENTUM | 5 | inverse_vol | commodity | 26 | 14 | -17.8% | 14.3% | -29.5% |
| MOMENTUM | 5 | inverse_vol | commodity | 27 | 14 | -19.3% | 7.1% | -31.3% |
| MOMENTUM | 5 | inverse_vol | commodity | 28 | 14 | -20.3% | 7.1% | -31.8% |
| MOMENTUM | 5 | inverse_vol | commodity | 29 | 14 | -20.8% | 7.1% | -32.9% |
| MOMENTUM | 5 | inverse_vol | commodity | 30 | 14 | -23.0% | 7.1% | -36.4% |
| MOMENTUM | 5 | inverse_vol | commodity | 31 | 14 | -23.0% | 14.3% | -38.3% |
| MOMENTUM | 5 | inverse_vol | commodity | 32 | 14 | -25.4% | 0.0% | -42.0% |
| MOMENTUM | 5 | inverse_vol | commodity | 33 | 14 | -24.9% | 7.1% | -42.1% |
| MOMENTUM | 5 | inverse_vol | commodity | 34 | 14 | -24.4% | 7.1% | -42.4% |
| MOMENTUM | 5 | inverse_vol | commodity | 35 | 14 | -24.5% | 7.1% | -44.3% |
| MOMENTUM | 5 | inverse_vol | commodity | 36 | 14 | -24.0% | 14.3% | -45.1% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 1 | 6 | -0.9% | 50.0% | -1.1% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 2 | 6 | -0.5% | 50.0% | 0.4% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 3 | 6 | 3.5% | 50.0% | 4.2% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 4 | 6 | -3.7% | 50.0% | -5.3% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 5 | 6 | -3.3% | 50.0% | -7.8% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 6 | 6 | -1.4% | 66.7% | -8.5% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 7 | 6 | -4.5% | 50.0% | -11.7% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 8 | 6 | -2.4% | 66.7% | -13.0% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 9 | 6 | -1.2% | 33.3% | -13.9% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 10 | 6 | 0.3% | 66.7% | -14.7% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 11 | 6 | -3.4% | 50.0% | -19.9% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 12 | 6 | -4.8% | 33.3% | -23.4% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 13 | 6 | -7.8% | 50.0% | -26.1% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 14 | 6 | -8.1% | 50.0% | -25.9% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 15 | 6 | -8.1% | 33.3% | -27.1% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 16 | 6 | -10.2% | 33.3% | -27.1% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 17 | 6 | -12.8% | 33.3% | -31.5% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 18 | 6 | -13.1% | 33.3% | -32.6% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 19 | 6 | -15.0% | 16.7% | -35.1% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 20 | 6 | -16.7% | 16.7% | -39.8% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 21 | 6 | -14.9% | 16.7% | -36.3% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 22 | 6 | -15.6% | 16.7% | -40.6% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 23 | 6 | -15.9% | 16.7% | -38.7% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 24 | 6 | -18.5% | 16.7% | -43.6% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 25 | 6 | -17.9% | 16.7% | -41.7% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 26 | 6 | -17.5% | 16.7% | -40.0% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 27 | 6 | -15.9% | 16.7% | -39.4% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 28 | 6 | -16.7% | 16.7% | -46.0% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 29 | 6 | -16.9% | 0.0% | -43.5% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 30 | 6 | -18.2% | 0.0% | -46.2% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 31 | 6 | -17.3% | 0.0% | -43.5% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 32 | 6 | -16.0% | 0.0% | -43.0% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 33 | 6 | -15.1% | 16.7% | -44.5% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 34 | 6 | -14.1% | 33.3% | -44.9% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 35 | 6 | -12.9% | 50.0% | -44.8% |
| MOMENTUM | 5 | inverse_vol | equity_global_sector | 36 | 6 | -13.9% | 50.0% | -49.2% |
| MOMENTUM | 5 | inverse_vol | geographic | 1 | 5 | -3.8% | 20.0% | -4.3% |
| MOMENTUM | 5 | inverse_vol | geographic | 2 | 5 | -2.5% | 20.0% | -5.1% |
| MOMENTUM | 5 | inverse_vol | geographic | 3 | 5 | -1.8% | 40.0% | -6.5% |
| MOMENTUM | 5 | inverse_vol | geographic | 4 | 5 | -1.1% | 60.0% | -4.9% |
| MOMENTUM | 5 | inverse_vol | geographic | 5 | 5 | 2461.0% | 60.0% | 2455.8% |
| MOMENTUM | 5 | inverse_vol | geographic | 6 | 5 | 0.8% | 40.0% | -7.5% |
| MOMENTUM | 5 | inverse_vol | geographic | 7 | 5 | -0.6% | 60.0% | -7.7% |
| MOMENTUM | 5 | inverse_vol | geographic | 8 | 5 | -6.3% | 40.0% | -13.8% |
| MOMENTUM | 5 | inverse_vol | geographic | 9 | 5 | -6.2% | 20.0% | -16.1% |
| MOMENTUM | 5 | inverse_vol | geographic | 10 | 5 | -3.4% | 40.0% | -16.3% |
| MOMENTUM | 5 | inverse_vol | geographic | 11 | 5 | -0.2% | 40.0% | -14.8% |
| MOMENTUM | 5 | inverse_vol | geographic | 12 | 5 | -2.9% | 20.0% | -19.4% |
| MOMENTUM | 5 | inverse_vol | geographic | 13 | 5 | -4.2% | 20.0% | -23.7% |
| MOMENTUM | 5 | inverse_vol | geographic | 14 | 5 | -5.5% | 40.0% | -25.1% |
| MOMENTUM | 5 | inverse_vol | geographic | 15 | 5 | 2666.0% | 40.0% | 2644.7% |
| MOMENTUM | 5 | inverse_vol | geographic | 16 | 5 | 2634.9% | 40.0% | 2611.5% |
| MOMENTUM | 5 | inverse_vol | geographic | 17 | 5 | 2773.2% | 40.0% | 2750.1% |
| MOMENTUM | 5 | inverse_vol | geographic | 18 | 5 | -3.9% | 40.0% | -26.8% |
| MOMENTUM | 5 | inverse_vol | geographic | 19 | 5 | -5.8% | 40.0% | -26.1% |
| MOMENTUM | 5 | inverse_vol | geographic | 20 | 5 | -8.7% | 20.0% | -27.2% |
| MOMENTUM | 5 | inverse_vol | geographic | 21 | 5 | -2.4% | 20.0% | -23.1% |
| MOMENTUM | 5 | inverse_vol | geographic | 22 | 5 | 0.5% | 40.0% | -23.5% |
| MOMENTUM | 5 | inverse_vol | geographic | 23 | 5 | 4.9% | 40.0% | -19.6% |
| MOMENTUM | 5 | inverse_vol | geographic | 24 | 5 | 7.0% | 60.0% | -18.0% |
| MOMENTUM | 5 | inverse_vol | geographic | 25 | 5 | 7.6% | 60.0% | -20.4% |
| MOMENTUM | 5 | inverse_vol | geographic | 26 | 5 | 3.7% | 60.0% | -19.4% |
| MOMENTUM | 5 | inverse_vol | geographic | 27 | 5 | 7.3% | 80.0% | -20.6% |
| MOMENTUM | 5 | inverse_vol | geographic | 28 | 5 | 2.7% | 60.0% | -21.2% |
| MOMENTUM | 5 | inverse_vol | geographic | 29 | 5 | -0.3% | 40.0% | -25.5% |
| MOMENTUM | 5 | inverse_vol | geographic | 30 | 5 | 6.7% | 40.0% | -20.5% |
| MOMENTUM | 5 | inverse_vol | geographic | 31 | 5 | 10.3% | 40.0% | -15.6% |
| MOMENTUM | 5 | inverse_vol | geographic | 32 | 5 | 12.2% | 80.0% | -16.6% |
| MOMENTUM | 5 | inverse_vol | geographic | 33 | 5 | 13.5% | 80.0% | -12.6% |
| MOMENTUM | 5 | inverse_vol | geographic | 34 | 5 | 12.4% | 60.0% | -13.0% |
| MOMENTUM | 5 | inverse_vol | geographic | 35 | 5 | 11.7% | 60.0% | -12.4% |
| MOMENTUM | 5 | inverse_vol | geographic | 36 | 5 | 4.7% | 60.0% | -19.9% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 1 | 142 | 11.8% | 52.8% | 11.0% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 2 | 141 | 3.7% | 48.9% | 2.0% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 3 | 140 | 1865.2% | 51.4% | 1862.3% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 4 | 139 | 732.9% | 45.3% | 729.4% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 5 | 138 | 985.1% | 44.9% | 980.5% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 6 | 137 | 339.7% | 40.9% | 334.1% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 7 | 136 | 129.6% | 41.9% | 123.0% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 8 | 135 | 65.7% | 40.7% | 57.7% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 9 | 134 | 74.2% | 47.0% | 65.3% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 10 | 133 | 69.3% | 43.6% | 59.8% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 11 | 132 | 69.9% | 43.9% | 59.4% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 12 | 131 | 57.4% | 46.6% | 46.0% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 13 | 130 | 50.7% | 44.6% | 38.2% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 14 | 129 | 1652.3% | 40.3% | 1638.7% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 15 | 128 | 1145.0% | 38.3% | 1130.1% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 16 | 127 | 884.7% | 36.2% | 868.4% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 17 | 126 | 1231.3% | 35.7% | 1214.0% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 18 | 125 | 1249.5% | 36.8% | 1230.6% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 19 | 124 | 1496.1% | 36.3% | 1475.5% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 20 | 123 | 4112.9% | 40.7% | 4090.9% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 21 | 122 | 5001.4% | 39.3% | 4978.0% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 22 | 121 | 5099.3% | 39.7% | 5074.9% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 23 | 120 | 3561.5% | 39.2% | 3536.1% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 24 | 119 | 3461.5% | 37.8% | 3435.0% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 25 | 118 | 922.1% | 42.4% | 894.4% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 26 | 117 | 834.7% | 39.3% | 806.1% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 27 | 116 | 3119.6% | 40.5% | 3090.1% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 28 | 115 | 1965.0% | 40.0% | 1935.0% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 29 | 114 | 479.4% | 40.4% | 448.5% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 30 | 113 | 176.9% | 40.7% | 145.0% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 31 | 112 | 212.7% | 36.6% | 179.5% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 32 | 111 | 460.1% | 36.9% | 425.9% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 33 | 110 | 48.2% | 40.0% | 12.8% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 34 | 109 | 95.7% | 38.5% | 59.0% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 35 | 108 | 145.1% | 41.7% | 107.4% |
| MOMENTUM | 5 | inverse_vol | leveraged_short | 36 | 107 | 168.8% | 43.9% | 130.1% |
| MOMENTUM | 5 | inverse_vol | mixed | 1 | 43 | 242.8% | 53.5% | 240.9% |
| MOMENTUM | 5 | inverse_vol | mixed | 2 | 43 | -2.3% | 37.2% | -5.6% |
| MOMENTUM | 5 | inverse_vol | mixed | 3 | 43 | 105.4% | 41.9% | 101.3% |
| MOMENTUM | 5 | inverse_vol | mixed | 4 | 43 | 110.9% | 46.5% | 105.0% |
| MOMENTUM | 5 | inverse_vol | mixed | 5 | 43 | -2.7% | 39.5% | -9.2% |
| MOMENTUM | 5 | inverse_vol | mixed | 6 | 43 | -2.5% | 41.9% | -9.9% |
| MOMENTUM | 5 | inverse_vol | mixed | 7 | 43 | -1.7% | 44.2% | -10.2% |
| MOMENTUM | 5 | inverse_vol | mixed | 8 | 43 | -1.5% | 39.5% | -9.7% |
| MOMENTUM | 5 | inverse_vol | mixed | 9 | 43 | -0.6% | 48.8% | -9.7% |
| MOMENTUM | 5 | inverse_vol | mixed | 10 | 43 | 129.9% | 51.2% | 119.2% |
| MOMENTUM | 5 | inverse_vol | mixed | 11 | 43 | 112.9% | 41.9% | 101.3% |
| MOMENTUM | 5 | inverse_vol | mixed | 12 | 43 | 261.9% | 46.5% | 249.0% |
| MOMENTUM | 5 | inverse_vol | mixed | 13 | 43 | 140.5% | 44.2% | 126.9% |
| MOMENTUM | 5 | inverse_vol | mixed | 14 | 43 | -2.8% | 39.5% | -18.0% |
| MOMENTUM | 5 | inverse_vol | mixed | 15 | 43 | 129.8% | 37.2% | 114.9% |
| MOMENTUM | 5 | inverse_vol | mixed | 16 | 43 | 136.6% | 32.6% | 121.1% |
| MOMENTUM | 5 | inverse_vol | mixed | 17 | 43 | 141.8% | 34.9% | 124.8% |
| MOMENTUM | 5 | inverse_vol | mixed | 18 | 43 | -9.7% | 30.2% | -26.7% |
| MOMENTUM | 5 | inverse_vol | mixed | 19 | 43 | -12.1% | 23.3% | -29.8% |
| MOMENTUM | 5 | inverse_vol | mixed | 20 | 43 | -12.0% | 25.6% | -29.7% |
| MOMENTUM | 5 | inverse_vol | mixed | 21 | 43 | -13.0% | 25.6% | -30.4% |
| MOMENTUM | 5 | inverse_vol | mixed | 22 | 43 | -12.5% | 25.6% | -31.0% |
| MOMENTUM | 5 | inverse_vol | mixed | 23 | 43 | -10.8% | 27.9% | -30.3% |
| MOMENTUM | 5 | inverse_vol | mixed | 24 | 43 | 179.3% | 30.2% | 159.4% |
| MOMENTUM | 5 | inverse_vol | mixed | 25 | 43 | -10.5% | 27.9% | -31.6% |
| MOMENTUM | 5 | inverse_vol | mixed | 26 | 43 | -7.7% | 30.2% | -30.4% |
| MOMENTUM | 5 | inverse_vol | mixed | 27 | 43 | -6.9% | 30.2% | -30.7% |
| MOMENTUM | 5 | inverse_vol | mixed | 28 | 43 | 137.9% | 30.2% | 112.3% |
| MOMENTUM | 5 | inverse_vol | mixed | 29 | 43 | -7.4% | 30.2% | -34.3% |
| MOMENTUM | 5 | inverse_vol | mixed | 30 | 43 | -6.6% | 32.6% | -34.0% |
| MOMENTUM | 5 | inverse_vol | mixed | 31 | 43 | -6.3% | 30.2% | -34.5% |
| MOMENTUM | 5 | inverse_vol | mixed | 32 | 43 | 146.0% | 37.2% | 116.6% |
| MOMENTUM | 5 | inverse_vol | mixed | 33 | 43 | -5.8% | 34.9% | -36.2% |
| MOMENTUM | 5 | inverse_vol | mixed | 34 | 43 | 199.7% | 39.5% | 168.6% |
| MOMENTUM | 5 | inverse_vol | mixed | 35 | 43 | 197.1% | 39.5% | 164.8% |
| MOMENTUM | 5 | inverse_vol | mixed | 36 | 43 | 208.2% | 46.5% | 175.3% |
| MOMENTUM | 5 | inverse_vol | thematic | 1 | 3 | 1.5% | 33.3% | -1.8% |
| MOMENTUM | 5 | inverse_vol | thematic | 2 | 3 | 3.9% | 66.7% | -1.7% |
| MOMENTUM | 5 | inverse_vol | thematic | 3 | 3 | 0.4% | 33.3% | -8.0% |
| MOMENTUM | 5 | inverse_vol | thematic | 4 | 3 | -1.1% | 66.7% | -11.5% |
| MOMENTUM | 5 | inverse_vol | thematic | 5 | 3 | 2.3% | 100.0% | -10.5% |
| MOMENTUM | 5 | inverse_vol | thematic | 6 | 3 | 1.5% | 33.3% | -12.9% |
| MOMENTUM | 5 | inverse_vol | thematic | 7 | 3 | 3.6% | 100.0% | -10.6% |
| MOMENTUM | 5 | inverse_vol | thematic | 8 | 3 | 6.5% | 66.7% | -8.4% |
| MOMENTUM | 5 | inverse_vol | thematic | 9 | 3 | 10.4% | 100.0% | -6.5% |
| MOMENTUM | 5 | inverse_vol | thematic | 10 | 3 | 7.8% | 100.0% | -7.9% |
| MOMENTUM | 5 | inverse_vol | thematic | 11 | 3 | 2.5% | 66.7% | -15.0% |
| MOMENTUM | 5 | inverse_vol | thematic | 12 | 3 | -1.6% | 33.3% | -15.2% |
| MOMENTUM | 5 | inverse_vol | thematic | 13 | 3 | -2.6% | 33.3% | -17.3% |
| MOMENTUM | 5 | inverse_vol | thematic | 14 | 3 | -10.2% | 0.0% | -20.8% |
| MOMENTUM | 5 | inverse_vol | thematic | 15 | 3 | -16.4% | 0.0% | -22.9% |
| MOMENTUM | 5 | inverse_vol | thematic | 16 | 3 | -20.8% | 0.0% | -25.4% |
| MOMENTUM | 5 | inverse_vol | thematic | 17 | 3 | -21.6% | 0.0% | -22.5% |
| MOMENTUM | 5 | inverse_vol | thematic | 18 | 3 | -20.3% | 0.0% | -22.1% |
| MOMENTUM | 5 | inverse_vol | thematic | 19 | 3 | -24.3% | 0.0% | -18.7% |
| MOMENTUM | 5 | inverse_vol | thematic | 20 | 3 | -25.5% | 0.0% | -21.1% |
| MOMENTUM | 5 | inverse_vol | thematic | 21 | 3 | -26.7% | 0.0% | -25.1% |
| MOMENTUM | 5 | inverse_vol | thematic | 22 | 3 | -30.0% | 0.0% | -26.4% |
| MOMENTUM | 5 | inverse_vol | thematic | 23 | 3 | -30.0% | 0.0% | -29.1% |
| MOMENTUM | 5 | inverse_vol | thematic | 24 | 3 | -28.9% | 0.0% | -32.0% |
| MOMENTUM | 5 | inverse_vol | thematic | 25 | 3 | -30.4% | 0.0% | -31.9% |
| MOMENTUM | 5 | inverse_vol | thematic | 26 | 3 | -30.3% | 0.0% | -36.0% |
| MOMENTUM | 5 | inverse_vol | thematic | 27 | 3 | -30.0% | 0.0% | -34.6% |
| MOMENTUM | 5 | inverse_vol | thematic | 28 | 3 | -26.7% | 0.0% | -34.1% |
| MOMENTUM | 5 | inverse_vol | thematic | 29 | 3 | -25.9% | 0.0% | -37.1% |
| MOMENTUM | 5 | inverse_vol | thematic | 30 | 3 | -25.3% | 0.0% | -36.4% |
| MOMENTUM | 5 | inverse_vol | thematic | 31 | 3 | -28.7% | 0.0% | -39.3% |
| MOMENTUM | 5 | inverse_vol | thematic | 32 | 3 | -30.8% | 0.0% | -40.3% |
| MOMENTUM | 5 | inverse_vol | thematic | 33 | 3 | -31.5% | 0.0% | -41.9% |
| MOMENTUM | 5 | inverse_vol | thematic | 34 | 3 | -27.5% | 0.0% | -41.1% |
| MOMENTUM | 5 | inverse_vol | thematic | 35 | 3 | -27.1% | 0.0% | -41.7% |
| MOMENTUM | 5 | inverse_vol | thematic | 36 | 3 | -24.4% | 0.0% | -44.1% |
| MOMENTUM | 10 | equal | bond | 1 | 1 | -1.2% | 0.0% | -10.4% |
| MOMENTUM | 10 | equal | bond | 2 | 1 | -3.8% | 0.0% | -27.0% |
| MOMENTUM | 10 | equal | bond | 3 | 1 | -6.7% | 0.0% | -42.8% |
| MOMENTUM | 10 | equal | bond | 4 | 1 | -5.4% | 0.0% | -39.4% |
| MOMENTUM | 10 | equal | bond | 5 | 1 | -5.2% | 0.0% | -51.9% |
| MOMENTUM | 10 | equal | bond | 6 | 1 | -5.1% | 0.0% | -56.1% |
| MOMENTUM | 10 | equal | bond | 7 | 1 | -5.7% | 0.0% | -64.0% |
| MOMENTUM | 10 | equal | bond | 8 | 1 | -5.8% | 0.0% | -59.9% |
| MOMENTUM | 10 | equal | bond | 9 | 1 | -5.5% | 0.0% | -67.9% |
| MOMENTUM | 10 | equal | bond | 10 | 1 | -7.1% | 0.0% | -72.6% |
| MOMENTUM | 10 | equal | bond | 11 | 1 | -5.1% | 0.0% | -61.8% |
| MOMENTUM | 10 | equal | bond | 12 | 1 | -4.3% | 0.0% | -64.4% |
| MOMENTUM | 10 | equal | bond | 13 | 1 | -4.6% | 0.0% | -74.8% |
| MOMENTUM | 10 | equal | bond | 14 | 1 | -4.6% | 0.0% | -74.4% |
| MOMENTUM | 10 | equal | bond | 15 | 1 | -1.4% | 0.0% | -55.3% |
| MOMENTUM | 10 | equal | bond | 16 | 1 | -1.3% | 0.0% | -49.7% |
| MOMENTUM | 10 | equal | bond | 17 | 1 | -2.0% | 0.0% | -64.3% |
| MOMENTUM | 10 | equal | bond | 18 | 1 | 2.7% | 100.0% | -52.6% |
| MOMENTUM | 10 | equal | bond | 19 | 1 | -0.4% | 0.0% | -71.0% |
| MOMENTUM | 10 | equal | bond | 20 | 1 | -2.3% | 0.0% | -79.2% |
| MOMENTUM | 10 | equal | bond | 21 | 1 | -3.5% | 0.0% | -76.6% |
| MOMENTUM | 10 | equal | bond | 22 | 1 | -5.8% | 0.0% | -92.4% |
| MOMENTUM | 10 | equal | bond | 23 | 1 | -6.9% | 0.0% | -95.5% |
| MOMENTUM | 10 | equal | bond | 24 | 1 | -7.3% | 0.0% | -101.7% |
| MOMENTUM | 10 | equal | bond | 25 | 1 | -8.1% | 0.0% | -100.9% |
| MOMENTUM | 10 | equal | bond | 26 | 1 | -9.0% | 0.0% | -111.0% |
| MOMENTUM | 10 | equal | bond | 27 | 1 | -6.7% | 0.0% | -104.8% |
| MOMENTUM | 10 | equal | bond | 28 | 1 | -7.9% | 0.0% | -102.5% |
| MOMENTUM | 10 | equal | bond | 29 | 1 | -6.4% | 0.0% | -96.6% |
| MOMENTUM | 10 | equal | bond | 30 | 1 | -1.0% | 0.0% | -77.1% |
| MOMENTUM | 10 | equal | bond | 31 | 1 | 1.2% | 100.0% | -56.5% |
| MOMENTUM | 10 | equal | bond | 32 | 1 | -2.7% | 0.0% | -78.3% |
| MOMENTUM | 10 | equal | bond | 33 | 1 | -4.0% | 0.0% | -77.6% |
| MOMENTUM | 10 | equal | bond | 34 | 1 | 0.8% | 100.0% | -71.2% |
| MOMENTUM | 10 | equal | bond | 35 | 1 | 1.1% | 100.0% | -80.3% |
| MOMENTUM | 10 | equal | bond | 36 | 1 | 1.3% | 100.0% | -89.1% |
| MOMENTUM | 10 | equal | commodity | 1 | 1 | 6.5% | 100.0% | 1.0% |
| MOMENTUM | 10 | equal | commodity | 2 | 1 | -3.8% | 0.0% | -14.5% |
| MOMENTUM | 10 | equal | commodity | 3 | 1 | -8.6% | 0.0% | -20.5% |
| MOMENTUM | 10 | equal | commodity | 4 | 1 | -9.5% | 0.0% | -20.1% |
| MOMENTUM | 10 | equal | commodity | 5 | 1 | -12.8% | 0.0% | -13.1% |
| MOMENTUM | 10 | equal | commodity | 6 | 1 | -12.3% | 0.0% | -17.8% |
| MOMENTUM | 10 | equal | commodity | 7 | 1 | -0.9% | 0.0% | -7.2% |
| MOMENTUM | 10 | equal | commodity | 8 | 1 | 10.6% | 100.0% | 1.3% |
| MOMENTUM | 10 | equal | commodity | 9 | 1 | 12.8% | 100.0% | 0.6% |
| MOMENTUM | 10 | equal | commodity | 10 | 1 | -0.7% | 0.0% | -12.4% |
| MOMENTUM | 10 | equal | commodity | 11 | 1 | -0.2% | 0.0% | -13.7% |
| MOMENTUM | 10 | equal | commodity | 12 | 1 | 7.0% | 100.0% | -9.8% |
| MOMENTUM | 10 | equal | commodity | 13 | 1 | 9.8% | 100.0% | -11.4% |
| MOMENTUM | 10 | equal | commodity | 14 | 1 | 2.8% | 100.0% | -18.2% |
| MOMENTUM | 10 | equal | commodity | 15 | 1 | -7.6% | 0.0% | -30.9% |
| MOMENTUM | 10 | equal | commodity | 16 | 1 | -18.4% | 0.0% | -45.1% |
| MOMENTUM | 10 | equal | commodity | 17 | 1 | -22.8% | 0.0% | -49.0% |
| MOMENTUM | 10 | equal | commodity | 18 | 1 | -32.0% | 0.0% | -54.9% |
| MOMENTUM | 10 | equal | commodity | 19 | 1 | -31.0% | 0.0% | -59.6% |
| MOMENTUM | 10 | equal | commodity | 20 | 1 | -25.7% | 0.0% | -51.3% |
| MOMENTUM | 10 | equal | commodity | 21 | 1 | -13.5% | 0.0% | -46.1% |
| MOMENTUM | 10 | equal | commodity | 22 | 1 | -31.5% | 0.0% | -69.4% |
| MOMENTUM | 10 | equal | commodity | 23 | 1 | -35.8% | 0.0% | -75.7% |
| MOMENTUM | 10 | equal | commodity | 24 | 1 | -38.0% | 0.0% | -80.9% |
| MOMENTUM | 10 | equal | commodity | 25 | 1 | -36.0% | 0.0% | -72.3% |
| MOMENTUM | 10 | equal | commodity | 26 | 1 | -32.1% | 0.0% | -75.4% |
| MOMENTUM | 10 | equal | commodity | 27 | 1 | -33.4% | 0.0% | -77.6% |
| MOMENTUM | 10 | equal | commodity | 28 | 1 | -32.7% | 0.0% | -78.6% |
| MOMENTUM | 10 | equal | commodity | 29 | 1 | -35.2% | 0.0% | -84.0% |
| MOMENTUM | 10 | equal | commodity | 30 | 1 | -31.5% | 0.0% | -83.0% |
| MOMENTUM | 10 | equal | commodity | 31 | 1 | -15.4% | 0.0% | -64.8% |
| MOMENTUM | 10 | equal | commodity | 32 | 1 | -15.1% | 0.0% | -68.3% |
| MOMENTUM | 10 | equal | commodity | 33 | 1 | -17.7% | 0.0% | -65.7% |
| MOMENTUM | 10 | equal | commodity | 34 | 1 | -40.5% | 0.0% | -90.4% |
| MOMENTUM | 10 | equal | commodity | 35 | 1 | -36.7% | 0.0% | -88.6% |
| MOMENTUM | 10 | equal | commodity | 36 | 1 | -36.4% | 0.0% | -84.8% |
| MOMENTUM | 10 | equal | leveraged_short | 1 | 134 | 955.8% | 49.3% | 954.8% |
| MOMENTUM | 10 | equal | leveraged_short | 2 | 133 | 737.3% | 48.1% | 735.5% |
| MOMENTUM | 10 | equal | leveraged_short | 3 | 132 | 1716.2% | 47.0% | 1713.5% |
| MOMENTUM | 10 | equal | leveraged_short | 4 | 131 | 1159.9% | 45.8% | 1156.0% |
| MOMENTUM | 10 | equal | leveraged_short | 5 | 130 | 1253.6% | 46.9% | 1248.9% |
| MOMENTUM | 10 | equal | leveraged_short | 6 | 129 | 949.9% | 44.2% | 944.1% |
| MOMENTUM | 10 | equal | leveraged_short | 7 | 128 | 1926.5% | 49.2% | 1919.8% |
| MOMENTUM | 10 | equal | leveraged_short | 8 | 127 | 2240.1% | 49.6% | 2232.2% |
| MOMENTUM | 10 | equal | leveraged_short | 9 | 126 | 2325.2% | 49.2% | 2316.4% |
| MOMENTUM | 10 | equal | leveraged_short | 10 | 125 | 1679.9% | 52.0% | 1670.2% |
| MOMENTUM | 10 | equal | leveraged_short | 11 | 124 | 1608.2% | 50.0% | 1597.6% |
| MOMENTUM | 10 | equal | leveraged_short | 12 | 123 | 522.3% | 48.8% | 510.4% |
| MOMENTUM | 10 | equal | leveraged_short | 13 | 122 | 465.9% | 50.0% | 453.2% |
| MOMENTUM | 10 | equal | leveraged_short | 14 | 121 | 2451.7% | 46.3% | 2437.7% |
| MOMENTUM | 10 | equal | leveraged_short | 15 | 120 | 1659.7% | 45.8% | 1644.3% |
| MOMENTUM | 10 | equal | leveraged_short | 16 | 119 | 807.1% | 44.5% | 790.5% |
| MOMENTUM | 10 | equal | leveraged_short | 17 | 118 | 892.4% | 46.6% | 874.4% |
| MOMENTUM | 10 | equal | leveraged_short | 18 | 117 | 910.3% | 45.3% | 890.8% |
| MOMENTUM | 10 | equal | leveraged_short | 19 | 116 | 1163.7% | 44.8% | 1142.7% |
| MOMENTUM | 10 | equal | leveraged_short | 20 | 115 | 2660.7% | 47.8% | 2638.6% |
| MOMENTUM | 10 | equal | leveraged_short | 21 | 114 | 3271.5% | 49.1% | 3248.1% |
| MOMENTUM | 10 | equal | leveraged_short | 22 | 113 | 3341.6% | 48.7% | 3317.1% |
| MOMENTUM | 10 | equal | leveraged_short | 23 | 112 | 2371.6% | 45.5% | 2346.0% |
| MOMENTUM | 10 | equal | leveraged_short | 24 | 111 | 2282.1% | 45.9% | 2255.5% |
| MOMENTUM | 10 | equal | leveraged_short | 25 | 110 | 664.1% | 45.5% | 636.6% |
| MOMENTUM | 10 | equal | leveraged_short | 26 | 109 | 560.0% | 47.7% | 531.8% |
| MOMENTUM | 10 | equal | leveraged_short | 27 | 108 | 2009.3% | 49.1% | 1980.4% |
| MOMENTUM | 10 | equal | leveraged_short | 28 | 107 | 1335.7% | 46.7% | 1306.2% |
| MOMENTUM | 10 | equal | leveraged_short | 29 | 106 | 372.2% | 47.2% | 342.0% |
| MOMENTUM | 10 | equal | leveraged_short | 30 | 105 | 154.5% | 48.6% | 123.1% |
| MOMENTUM | 10 | equal | leveraged_short | 31 | 104 | 162.8% | 42.3% | 130.3% |
| MOMENTUM | 10 | equal | leveraged_short | 32 | 103 | 310.1% | 43.7% | 276.3% |
| MOMENTUM | 10 | equal | leveraged_short | 33 | 102 | 42.8% | 44.1% | 7.8% |
| MOMENTUM | 10 | equal | leveraged_short | 34 | 101 | 35.9% | 43.6% | -0.2% |
| MOMENTUM | 10 | equal | leveraged_short | 35 | 100 | 44.0% | 50.0% | 6.9% |
| MOMENTUM | 10 | equal | leveraged_short | 36 | 99 | 61.7% | 51.5% | 23.2% |
| MOMENTUM | 10 | equal | mixed | 1 | 76 | 56.0% | 50.0% | 55.1% |
| MOMENTUM | 10 | equal | mixed | 2 | 76 | 57.7% | 61.8% | 55.4% |
| MOMENTUM | 10 | equal | mixed | 3 | 76 | 76.4% | 61.8% | 73.0% |
| MOMENTUM | 10 | equal | mixed | 4 | 76 | 90.0% | 56.6% | 85.9% |
| MOMENTUM | 10 | equal | mixed | 5 | 76 | 43.9% | 53.9% | 38.3% |
| MOMENTUM | 10 | equal | mixed | 6 | 76 | 63.7% | 51.3% | 57.6% |
| MOMENTUM | 10 | equal | mixed | 7 | 76 | 10.6% | 55.3% | 3.5% |
| MOMENTUM | 10 | equal | mixed | 8 | 76 | 42.5% | 56.6% | 34.8% |
| MOMENTUM | 10 | equal | mixed | 9 | 76 | 42.7% | 59.2% | 34.1% |
| MOMENTUM | 10 | equal | mixed | 10 | 76 | 29.2% | 52.6% | 19.4% |
| MOMENTUM | 10 | equal | mixed | 11 | 76 | 46.1% | 52.6% | 35.4% |
| MOMENTUM | 10 | equal | mixed | 12 | 76 | 23.0% | 50.0% | 11.7% |
| MOMENTUM | 10 | equal | mixed | 13 | 76 | 7.4% | 48.7% | -5.0% |
| MOMENTUM | 10 | equal | mixed | 14 | 76 | 5.6% | 47.4% | -7.3% |
| MOMENTUM | 10 | equal | mixed | 15 | 76 | 61.3% | 48.7% | 47.9% |
| MOMENTUM | 10 | equal | mixed | 16 | 76 | 74.6% | 47.4% | 60.4% |
| MOMENTUM | 10 | equal | mixed | 17 | 76 | 98.0% | 48.7% | 83.4% |
| MOMENTUM | 10 | equal | mixed | 18 | 76 | 46.7% | 43.4% | 31.7% |
| MOMENTUM | 10 | equal | mixed | 19 | 76 | 0.5% | 38.2% | -14.6% |
| MOMENTUM | 10 | equal | mixed | 20 | 76 | 16.8% | 40.8% | 0.9% |
| MOMENTUM | 10 | equal | mixed | 21 | 76 | 41.6% | 36.8% | 25.3% |
| MOMENTUM | 10 | equal | mixed | 22 | 76 | 44.1% | 39.5% | 27.4% |
| MOMENTUM | 10 | equal | mixed | 23 | 76 | 28.6% | 42.1% | 11.2% |
| MOMENTUM | 10 | equal | mixed | 24 | 76 | 29.1% | 44.7% | 11.1% |
| MOMENTUM | 10 | equal | mixed | 25 | 76 | 5.3% | 38.2% | -14.0% |
| MOMENTUM | 10 | equal | mixed | 26 | 76 | 7.3% | 38.2% | -12.9% |
| MOMENTUM | 10 | equal | mixed | 27 | 76 | 7.7% | 43.4% | -13.6% |
| MOMENTUM | 10 | equal | mixed | 28 | 76 | 16.4% | 40.8% | -6.4% |
| MOMENTUM | 10 | equal | mixed | 29 | 76 | 40.2% | 38.2% | 16.2% |
| MOMENTUM | 10 | equal | mixed | 30 | 76 | 16.9% | 36.8% | -7.6% |
| MOMENTUM | 10 | equal | mixed | 31 | 76 | 16.3% | 39.5% | -9.5% |
| MOMENTUM | 10 | equal | mixed | 32 | 76 | 15.7% | 40.8% | -10.9% |
| MOMENTUM | 10 | equal | mixed | 33 | 76 | 41.3% | 46.1% | 13.8% |
| MOMENTUM | 10 | equal | mixed | 34 | 76 | 43.4% | 42.1% | 15.0% |
| MOMENTUM | 10 | equal | mixed | 35 | 76 | 44.1% | 43.4% | 14.9% |
| MOMENTUM | 10 | equal | mixed | 36 | 76 | 45.6% | 43.4% | 15.7% |
| MOMENTUM | 10 | equal | thematic | 1 | 1 | -0.0% | 0.0% | -2.3% |
| MOMENTUM | 10 | equal | thematic | 2 | 1 | -2.1% | 0.0% | -7.3% |
| MOMENTUM | 10 | equal | thematic | 3 | 1 | -1.3% | 0.0% | -11.0% |
| MOMENTUM | 10 | equal | thematic | 4 | 1 | -6.5% | 0.0% | -17.8% |
| MOMENTUM | 10 | equal | thematic | 5 | 1 | 1.8% | 100.0% | -10.9% |
| MOMENTUM | 10 | equal | thematic | 6 | 1 | 0.4% | 100.0% | -13.4% |
| MOMENTUM | 10 | equal | thematic | 7 | 1 | 4.9% | 100.0% | -11.3% |
| MOMENTUM | 10 | equal | thematic | 8 | 1 | 0.5% | 100.0% | -10.7% |
| MOMENTUM | 10 | equal | thematic | 9 | 1 | 9.2% | 100.0% | -8.0% |
| MOMENTUM | 10 | equal | thematic | 10 | 1 | 10.9% | 100.0% | -3.6% |
| MOMENTUM | 10 | equal | thematic | 11 | 1 | 7.7% | 100.0% | -11.4% |
| MOMENTUM | 10 | equal | thematic | 12 | 1 | -6.9% | 0.0% | -20.5% |
| MOMENTUM | 10 | equal | thematic | 13 | 1 | -9.3% | 0.0% | -19.4% |
| MOMENTUM | 10 | equal | thematic | 14 | 1 | -6.8% | 0.0% | -19.1% |
| MOMENTUM | 10 | equal | thematic | 15 | 1 | -15.8% | 0.0% | -19.0% |
| MOMENTUM | 10 | equal | thematic | 16 | 1 | -21.2% | 0.0% | -24.9% |
| MOMENTUM | 10 | equal | thematic | 17 | 1 | -28.0% | 0.0% | -23.2% |
| MOMENTUM | 10 | equal | thematic | 18 | 1 | -20.2% | 0.0% | -22.2% |
| MOMENTUM | 10 | equal | thematic | 19 | 1 | -20.9% | 0.0% | -18.4% |
| MOMENTUM | 10 | equal | thematic | 20 | 1 | -27.7% | 0.0% | -16.1% |
| MOMENTUM | 10 | equal | thematic | 21 | 1 | -29.0% | 0.0% | -23.0% |
| MOMENTUM | 10 | equal | thematic | 22 | 1 | -29.2% | 0.0% | -31.1% |
| MOMENTUM | 10 | equal | thematic | 23 | 1 | -35.0% | 0.0% | -32.2% |
| MOMENTUM | 10 | equal | thematic | 24 | 1 | -27.8% | 0.0% | -32.3% |
| MOMENTUM | 10 | equal | thematic | 25 | 1 | -27.5% | 0.0% | -28.5% |
| MOMENTUM | 10 | equal | thematic | 26 | 1 | -25.3% | 0.0% | -29.7% |
| MOMENTUM | 10 | equal | thematic | 27 | 1 | -29.6% | 0.0% | -35.6% |
| MOMENTUM | 10 | equal | thematic | 28 | 1 | -23.3% | 0.0% | -28.1% |
| MOMENTUM | 10 | equal | thematic | 29 | 1 | -20.1% | 0.0% | -31.0% |
| MOMENTUM | 10 | equal | thematic | 30 | 1 | -16.3% | 0.0% | -31.2% |
| MOMENTUM | 10 | equal | thematic | 31 | 1 | -21.2% | 0.0% | -32.8% |
| MOMENTUM | 10 | equal | thematic | 32 | 1 | -24.8% | 0.0% | -31.6% |
| MOMENTUM | 10 | equal | thematic | 33 | 1 | -29.7% | 0.0% | -33.8% |
| MOMENTUM | 10 | equal | thematic | 34 | 1 | -22.5% | 0.0% | -35.8% |
| MOMENTUM | 10 | equal | thematic | 35 | 1 | -16.1% | 0.0% | -34.9% |
| MOMENTUM | 10 | equal | thematic | 36 | 1 | -16.3% | 0.0% | -35.4% |
| MOMENTUM | 10 | inverse_vol | bond | 1 | 2 | -0.4% | 0.0% | -3.7% |
| MOMENTUM | 10 | inverse_vol | bond | 2 | 2 | -0.1% | 50.0% | -13.0% |
| MOMENTUM | 10 | inverse_vol | bond | 3 | 2 | -1.4% | 50.0% | -21.7% |
| MOMENTUM | 10 | inverse_vol | bond | 4 | 2 | 0.2% | 50.0% | -16.2% |
| MOMENTUM | 10 | inverse_vol | bond | 5 | 2 | 1.0% | 50.0% | -22.8% |
| MOMENTUM | 10 | inverse_vol | bond | 6 | 2 | 1.8% | 50.0% | -27.5% |
| MOMENTUM | 10 | inverse_vol | bond | 7 | 2 | 1.6% | 50.0% | -31.2% |
| MOMENTUM | 10 | inverse_vol | bond | 8 | 2 | 4.0% | 50.0% | -21.7% |
| MOMENTUM | 10 | inverse_vol | bond | 9 | 2 | 3.9% | 50.0% | -24.2% |
| MOMENTUM | 10 | inverse_vol | bond | 10 | 2 | 2.1% | 50.0% | -31.9% |
| MOMENTUM | 10 | inverse_vol | bond | 11 | 2 | 5.3% | 50.0% | -22.1% |
| MOMENTUM | 10 | inverse_vol | bond | 12 | 2 | 4.4% | 50.0% | -29.5% |
| MOMENTUM | 10 | inverse_vol | bond | 13 | 2 | 4.3% | 50.0% | -36.6% |
| MOMENTUM | 10 | inverse_vol | bond | 14 | 2 | 4.4% | 50.0% | -35.2% |
| MOMENTUM | 10 | inverse_vol | bond | 15 | 2 | 5.5% | 100.0% | -30.4% |
| MOMENTUM | 10 | inverse_vol | bond | 16 | 2 | 4.4% | 100.0% | -29.3% |
| MOMENTUM | 10 | inverse_vol | bond | 17 | 2 | 4.9% | 100.0% | -37.6% |
| MOMENTUM | 10 | inverse_vol | bond | 18 | 2 | 6.1% | 100.0% | -32.4% |
| MOMENTUM | 10 | inverse_vol | bond | 19 | 2 | 4.7% | 100.0% | -44.3% |
| MOMENTUM | 10 | inverse_vol | bond | 20 | 2 | 4.8% | 100.0% | -46.2% |
| MOMENTUM | 10 | inverse_vol | bond | 21 | 2 | 3.9% | 100.0% | -44.1% |
| MOMENTUM | 10 | inverse_vol | bond | 22 | 2 | 4.1% | 50.0% | -49.2% |
| MOMENTUM | 10 | inverse_vol | bond | 23 | 2 | 6.8% | 50.0% | -43.1% |
| MOMENTUM | 10 | inverse_vol | bond | 24 | 2 | 6.8% | 50.0% | -40.3% |
| MOMENTUM | 10 | inverse_vol | bond | 25 | 2 | 5.5% | 50.0% | -46.3% |
| MOMENTUM | 10 | inverse_vol | bond | 26 | 2 | 4.8% | 50.0% | -51.1% |
| MOMENTUM | 10 | inverse_vol | bond | 27 | 2 | 7.5% | 50.0% | -45.8% |
| MOMENTUM | 10 | inverse_vol | bond | 28 | 2 | 9.3% | 50.0% | -45.2% |
| MOMENTUM | 10 | inverse_vol | bond | 29 | 2 | 10.4% | 50.0% | -44.8% |
| MOMENTUM | 10 | inverse_vol | bond | 30 | 2 | 12.9% | 100.0% | -36.0% |
| MOMENTUM | 10 | inverse_vol | bond | 31 | 2 | 13.9% | 100.0% | -25.1% |
| MOMENTUM | 10 | inverse_vol | bond | 32 | 2 | 13.6% | 100.0% | -28.8% |
| MOMENTUM | 10 | inverse_vol | bond | 33 | 2 | 12.0% | 100.0% | -32.1% |
| MOMENTUM | 10 | inverse_vol | bond | 34 | 2 | 15.4% | 100.0% | -28.4% |
| MOMENTUM | 10 | inverse_vol | bond | 35 | 2 | 16.4% | 100.0% | -33.6% |
| MOMENTUM | 10 | inverse_vol | bond | 36 | 2 | 17.0% | 100.0% | -39.1% |
| MOMENTUM | 10 | inverse_vol | commodity | 1 | 7 | -2.5% | 28.6% | -0.5% |
| MOMENTUM | 10 | inverse_vol | commodity | 2 | 7 | 2.9% | 71.4% | 0.1% |
| MOMENTUM | 10 | inverse_vol | commodity | 3 | 7 | 2.8% | 57.1% | -1.2% |
| MOMENTUM | 10 | inverse_vol | commodity | 4 | 7 | 6.5% | 57.1% | 0.5% |
| MOMENTUM | 10 | inverse_vol | commodity | 5 | 7 | 7.6% | 57.1% | 1.0% |
| MOMENTUM | 10 | inverse_vol | commodity | 6 | 7 | 7.3% | 57.1% | 3.6% |
| MOMENTUM | 10 | inverse_vol | commodity | 7 | 7 | 4.1% | 57.1% | -0.9% |
| MOMENTUM | 10 | inverse_vol | commodity | 8 | 7 | 4.1% | 71.4% | -2.8% |
| MOMENTUM | 10 | inverse_vol | commodity | 9 | 7 | 4.9% | 71.4% | -1.6% |
| MOMENTUM | 10 | inverse_vol | commodity | 10 | 7 | 5.4% | 71.4% | -1.8% |
| MOMENTUM | 10 | inverse_vol | commodity | 11 | 7 | 1.0% | 57.1% | -5.5% |
| MOMENTUM | 10 | inverse_vol | commodity | 12 | 7 | 2.2% | 57.1% | -7.4% |
| MOMENTUM | 10 | inverse_vol | commodity | 13 | 7 | 2.9% | 57.1% | -8.7% |
| MOMENTUM | 10 | inverse_vol | commodity | 14 | 7 | 0.7% | 71.4% | -10.4% |
| MOMENTUM | 10 | inverse_vol | commodity | 15 | 7 | -3.0% | 57.1% | -12.6% |
| MOMENTUM | 10 | inverse_vol | commodity | 16 | 7 | -10.2% | 57.1% | -21.4% |
| MOMENTUM | 10 | inverse_vol | commodity | 17 | 7 | -14.0% | 28.6% | -25.9% |
| MOMENTUM | 10 | inverse_vol | commodity | 18 | 7 | -12.3% | 42.9% | -25.0% |
| MOMENTUM | 10 | inverse_vol | commodity | 19 | 7 | -14.7% | 28.6% | -27.3% |
| MOMENTUM | 10 | inverse_vol | commodity | 20 | 7 | -13.8% | 28.6% | -28.1% |
| MOMENTUM | 10 | inverse_vol | commodity | 21 | 7 | -12.3% | 42.9% | -28.0% |
| MOMENTUM | 10 | inverse_vol | commodity | 22 | 7 | -17.4% | 42.9% | -33.8% |
| MOMENTUM | 10 | inverse_vol | commodity | 23 | 7 | 5.7% | 28.6% | -11.3% |
| MOMENTUM | 10 | inverse_vol | commodity | 24 | 7 | 6.1% | 28.6% | -14.3% |
| MOMENTUM | 10 | inverse_vol | commodity | 25 | 7 | 6.7% | 14.3% | -12.9% |
| MOMENTUM | 10 | inverse_vol | commodity | 26 | 7 | 3.7% | 14.3% | -15.2% |
| MOMENTUM | 10 | inverse_vol | commodity | 27 | 7 | 32.1% | 28.6% | 12.0% |
| MOMENTUM | 10 | inverse_vol | commodity | 28 | 7 | 29.1% | 28.6% | 7.7% |
| MOMENTUM | 10 | inverse_vol | commodity | 29 | 7 | 29.6% | 42.9% | 5.0% |
| MOMENTUM | 10 | inverse_vol | commodity | 30 | 7 | 25.7% | 42.9% | 0.6% |
| MOMENTUM | 10 | inverse_vol | commodity | 31 | 7 | 26.3% | 42.9% | -0.8% |
| MOMENTUM | 10 | inverse_vol | commodity | 32 | 7 | 22.8% | 42.9% | -4.3% |
| MOMENTUM | 10 | inverse_vol | commodity | 33 | 7 | 22.8% | 42.9% | -8.4% |
| MOMENTUM | 10 | inverse_vol | commodity | 34 | 7 | 24.4% | 42.9% | -5.2% |
| MOMENTUM | 10 | inverse_vol | commodity | 35 | 7 | 27.8% | 42.9% | -3.0% |
| MOMENTUM | 10 | inverse_vol | commodity | 36 | 7 | 32.7% | 42.9% | -0.3% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 1 | 4 | 0.3% | 50.0% | 6.5% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 2 | 4 | 0.7% | 50.0% | 4.6% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 3 | 4 | 3.2% | 50.0% | 5.6% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 4 | 4 | 5.9% | 50.0% | 10.3% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 5 | 4 | 47.6% | 75.0% | 48.5% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 6 | 4 | -2.5% | 50.0% | -1.9% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 7 | 4 | -3.1% | 50.0% | -5.1% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 8 | 4 | -7.6% | 25.0% | -9.6% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 9 | 4 | -16.0% | 0.0% | -13.3% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 10 | 4 | -15.9% | 25.0% | -17.0% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 11 | 4 | -11.1% | 25.0% | -14.7% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 12 | 4 | -16.5% | 25.0% | -21.0% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 13 | 4 | -14.8% | 25.0% | -22.0% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 14 | 4 | -19.1% | 0.0% | -25.2% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 15 | 4 | 23.9% | 25.0% | 15.8% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 16 | 4 | 23.9% | 25.0% | 14.5% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 17 | 4 | 24.5% | 25.0% | 13.7% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 18 | 4 | -17.6% | 0.0% | -31.1% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 19 | 4 | -14.9% | 0.0% | -30.7% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 20 | 4 | -17.2% | 0.0% | -33.2% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 21 | 4 | -13.8% | 25.0% | -26.7% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 22 | 4 | -14.0% | 50.0% | -28.7% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 23 | 4 | -16.7% | 50.0% | -34.5% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 24 | 4 | -17.1% | 25.0% | -36.5% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 25 | 4 | -14.6% | 50.0% | -36.5% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 26 | 4 | -15.2% | 50.0% | -39.3% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 27 | 4 | -14.1% | 50.0% | -39.3% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 28 | 4 | -13.3% | 25.0% | -37.0% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 29 | 4 | -12.9% | 25.0% | -34.2% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 30 | 4 | -8.3% | 25.0% | -34.3% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 31 | 4 | -8.3% | 50.0% | -35.2% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 32 | 4 | -7.4% | 25.0% | -34.1% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 33 | 4 | -7.0% | 25.0% | -33.1% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 34 | 4 | -6.0% | 25.0% | -33.6% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 35 | 4 | -4.4% | 50.0% | -34.1% |
| MOMENTUM | 10 | inverse_vol | equity_global_sector | 36 | 4 | -4.5% | 50.0% | -35.7% |
| MOMENTUM | 10 | inverse_vol | geographic | 1 | 4 | -4.1% | 25.0% | -3.1% |
| MOMENTUM | 10 | inverse_vol | geographic | 2 | 4 | -2.1% | 25.0% | -3.3% |
| MOMENTUM | 10 | inverse_vol | geographic | 3 | 4 | 1.0% | 50.0% | -3.8% |
| MOMENTUM | 10 | inverse_vol | geographic | 4 | 4 | 4.6% | 50.0% | -2.3% |
| MOMENTUM | 10 | inverse_vol | geographic | 5 | 4 | 1.5% | 50.0% | -3.9% |
| MOMENTUM | 10 | inverse_vol | geographic | 6 | 4 | -1.4% | 25.0% | -3.9% |
| MOMENTUM | 10 | inverse_vol | geographic | 7 | 4 | -8.8% | 25.0% | -8.7% |
| MOMENTUM | 10 | inverse_vol | geographic | 8 | 4 | -13.2% | 25.0% | -11.0% |
| MOMENTUM | 10 | inverse_vol | geographic | 9 | 4 | -10.1% | 25.0% | -14.4% |
| MOMENTUM | 10 | inverse_vol | geographic | 10 | 4 | -8.4% | 25.0% | -15.7% |
| MOMENTUM | 10 | inverse_vol | geographic | 11 | 4 | -5.8% | 25.0% | -15.2% |
| MOMENTUM | 10 | inverse_vol | geographic | 12 | 4 | -4.3% | 25.0% | -19.5% |
| MOMENTUM | 10 | inverse_vol | geographic | 13 | 4 | -7.4% | 25.0% | -24.3% |
| MOMENTUM | 10 | inverse_vol | geographic | 14 | 4 | -7.7% | 25.0% | -24.4% |
| MOMENTUM | 10 | inverse_vol | geographic | 15 | 4 | -5.9% | 25.0% | -26.8% |
| MOMENTUM | 10 | inverse_vol | geographic | 16 | 4 | -4.6% | 25.0% | -30.0% |
| MOMENTUM | 10 | inverse_vol | geographic | 17 | 4 | -7.4% | 25.0% | -33.1% |
| MOMENTUM | 10 | inverse_vol | geographic | 18 | 4 | -9.5% | 25.0% | -35.4% |
| MOMENTUM | 10 | inverse_vol | geographic | 19 | 4 | -9.4% | 25.0% | -36.4% |
| MOMENTUM | 10 | inverse_vol | geographic | 20 | 4 | -11.4% | 0.0% | -38.5% |
| MOMENTUM | 10 | inverse_vol | geographic | 21 | 4 | -12.5% | 0.0% | -39.7% |
| MOMENTUM | 10 | inverse_vol | geographic | 22 | 4 | -10.2% | 25.0% | -41.3% |
| MOMENTUM | 10 | inverse_vol | geographic | 23 | 4 | -10.3% | 25.0% | -42.1% |
| MOMENTUM | 10 | inverse_vol | geographic | 24 | 4 | -9.2% | 0.0% | -39.4% |
| MOMENTUM | 10 | inverse_vol | geographic | 25 | 4 | -9.0% | 0.0% | -40.3% |
| MOMENTUM | 10 | inverse_vol | geographic | 26 | 4 | -11.0% | 25.0% | -41.8% |
| MOMENTUM | 10 | inverse_vol | geographic | 27 | 4 | -10.2% | 0.0% | -44.6% |
| MOMENTUM | 10 | inverse_vol | geographic | 28 | 4 | -11.1% | 0.0% | -46.5% |
| MOMENTUM | 10 | inverse_vol | geographic | 29 | 4 | -11.3% | 0.0% | -44.2% |
| MOMENTUM | 10 | inverse_vol | geographic | 30 | 4 | -8.8% | 0.0% | -41.4% |
| MOMENTUM | 10 | inverse_vol | geographic | 31 | 4 | -4.9% | 25.0% | -35.3% |
| MOMENTUM | 10 | inverse_vol | geographic | 32 | 4 | -4.6% | 25.0% | -35.6% |
| MOMENTUM | 10 | inverse_vol | geographic | 33 | 4 | -2.8% | 25.0% | -31.8% |
| MOMENTUM | 10 | inverse_vol | geographic | 34 | 4 | -9.0% | 0.0% | -34.5% |
| MOMENTUM | 10 | inverse_vol | geographic | 35 | 4 | -8.9% | 0.0% | -35.1% |
| MOMENTUM | 10 | inverse_vol | geographic | 36 | 4 | -5.8% | 25.0% | -34.6% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 1 | 118 | 526.4% | 44.1% | 525.5% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 2 | 117 | 439.9% | 46.2% | 438.1% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 3 | 116 | 894.4% | 44.8% | 891.6% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 4 | 115 | 573.8% | 43.5% | 569.7% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 5 | 114 | 580.3% | 47.4% | 575.6% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 6 | 113 | 376.1% | 49.6% | 369.9% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 7 | 112 | 592.2% | 50.9% | 585.0% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 8 | 111 | 636.8% | 46.8% | 628.6% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 9 | 110 | 693.6% | 48.2% | 684.6% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 10 | 109 | 542.8% | 50.5% | 532.8% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 11 | 108 | 506.7% | 45.4% | 495.6% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 12 | 107 | 221.8% | 43.0% | 209.6% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 13 | 106 | 176.8% | 47.2% | 163.7% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 14 | 105 | 953.1% | 43.8% | 938.7% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 15 | 104 | 676.0% | 45.2% | 660.4% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 16 | 103 | 369.3% | 41.7% | 352.3% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 17 | 102 | 430.5% | 44.1% | 412.0% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 18 | 101 | 435.6% | 44.6% | 415.6% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 19 | 100 | 541.9% | 46.0% | 520.3% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 20 | 99 | 1311.6% | 49.5% | 1288.6% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 21 | 98 | 1620.4% | 46.9% | 1595.8% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 22 | 97 | 1670.6% | 47.4% | 1645.1% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 23 | 96 | 1200.5% | 47.9% | 1173.8% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 24 | 95 | 1157.9% | 51.6% | 1130.3% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 25 | 94 | 363.0% | 51.1% | 334.6% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 26 | 93 | 308.0% | 49.5% | 278.7% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 27 | 92 | 1018.3% | 46.7% | 988.5% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 28 | 91 | 692.3% | 47.3% | 662.2% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 29 | 90 | 219.0% | 48.9% | 188.4% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 30 | 89 | 103.2% | 48.3% | 71.5% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 31 | 88 | 98.4% | 48.9% | 65.2% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 32 | 87 | 186.8% | 46.0% | 152.8% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 33 | 86 | 56.2% | 43.0% | 20.9% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 34 | 85 | 75.9% | 44.7% | 39.6% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 35 | 84 | 126.8% | 47.6% | 89.3% |
| MOMENTUM | 10 | inverse_vol | leveraged_short | 36 | 83 | 140.8% | 49.4% | 102.3% |
| MOMENTUM | 10 | inverse_vol | mixed | 1 | 76 | 69.4% | 60.5% | 67.5% |
| MOMENTUM | 10 | inverse_vol | mixed | 2 | 76 | 10.7% | 56.6% | 8.1% |
| MOMENTUM | 10 | inverse_vol | mixed | 3 | 76 | 37.8% | 59.2% | 34.5% |
| MOMENTUM | 10 | inverse_vol | mixed | 4 | 76 | 37.6% | 56.6% | 33.6% |
| MOMENTUM | 10 | inverse_vol | mixed | 5 | 76 | 10.3% | 53.9% | 4.9% |
| MOMENTUM | 10 | inverse_vol | mixed | 6 | 76 | 9.5% | 51.3% | 3.1% |
| MOMENTUM | 10 | inverse_vol | mixed | 7 | 76 | 9.6% | 51.3% | 2.3% |
| MOMENTUM | 10 | inverse_vol | mixed | 8 | 76 | 10.6% | 55.3% | 2.1% |
| MOMENTUM | 10 | inverse_vol | mixed | 9 | 76 | 11.7% | 60.5% | 2.0% |
| MOMENTUM | 10 | inverse_vol | mixed | 10 | 76 | 42.1% | 63.2% | 31.9% |
| MOMENTUM | 10 | inverse_vol | mixed | 11 | 76 | 39.7% | 57.9% | 28.5% |
| MOMENTUM | 10 | inverse_vol | mixed | 12 | 76 | 73.8% | 59.2% | 62.2% |
| MOMENTUM | 10 | inverse_vol | mixed | 13 | 76 | 43.7% | 61.8% | 31.3% |
| MOMENTUM | 10 | inverse_vol | mixed | 14 | 76 | 9.3% | 53.9% | -3.9% |
| MOMENTUM | 10 | inverse_vol | mixed | 15 | 76 | 42.3% | 47.4% | 28.2% |
| MOMENTUM | 10 | inverse_vol | mixed | 16 | 76 | 44.1% | 47.4% | 29.6% |
| MOMENTUM | 10 | inverse_vol | mixed | 17 | 76 | 42.4% | 43.4% | 27.5% |
| MOMENTUM | 10 | inverse_vol | mixed | 18 | 76 | 10.0% | 46.1% | -5.5% |
| MOMENTUM | 10 | inverse_vol | mixed | 19 | 76 | 7.7% | 38.2% | -8.0% |
| MOMENTUM | 10 | inverse_vol | mixed | 20 | 76 | 7.6% | 32.9% | -8.3% |
| MOMENTUM | 10 | inverse_vol | mixed | 21 | 76 | 7.0% | 38.2% | -9.2% |
| MOMENTUM | 10 | inverse_vol | mixed | 22 | 76 | 9.5% | 44.7% | -7.4% |
| MOMENTUM | 10 | inverse_vol | mixed | 23 | 76 | 10.9% | 48.7% | -6.7% |
| MOMENTUM | 10 | inverse_vol | mixed | 24 | 76 | 58.7% | 48.7% | 40.2% |
| MOMENTUM | 10 | inverse_vol | mixed | 25 | 76 | 12.1% | 46.1% | -7.5% |
| MOMENTUM | 10 | inverse_vol | mixed | 26 | 76 | 13.3% | 50.0% | -7.4% |
| MOMENTUM | 10 | inverse_vol | mixed | 27 | 76 | 13.8% | 48.7% | -8.0% |
| MOMENTUM | 10 | inverse_vol | mixed | 28 | 76 | 68.3% | 47.4% | 44.8% |
| MOMENTUM | 10 | inverse_vol | mixed | 29 | 76 | 33.4% | 46.1% | 8.5% |
| MOMENTUM | 10 | inverse_vol | mixed | 30 | 76 | 35.6% | 43.4% | 9.7% |
| MOMENTUM | 10 | inverse_vol | mixed | 31 | 76 | 34.4% | 44.7% | 7.6% |
| MOMENTUM | 10 | inverse_vol | mixed | 32 | 76 | 70.4% | 44.7% | 42.0% |
| MOMENTUM | 10 | inverse_vol | mixed | 33 | 76 | 37.3% | 46.1% | 8.3% |
| MOMENTUM | 10 | inverse_vol | mixed | 34 | 76 | 88.9% | 48.7% | 58.5% |
| MOMENTUM | 10 | inverse_vol | mixed | 35 | 76 | 88.9% | 51.3% | 57.7% |
| MOMENTUM | 10 | inverse_vol | mixed | 36 | 76 | 90.2% | 52.6% | 58.4% |
| MOMENTUM | 10 | inverse_vol | thematic | 1 | 2 | 0.1% | 50.0% | -3.5% |
| MOMENTUM | 10 | inverse_vol | thematic | 2 | 2 | -0.7% | 0.0% | -7.2% |
| MOMENTUM | 10 | inverse_vol | thematic | 3 | 2 | 1.6% | 50.0% | -6.3% |
| MOMENTUM | 10 | inverse_vol | thematic | 4 | 2 | 3.3% | 100.0% | -5.8% |
| MOMENTUM | 10 | inverse_vol | thematic | 5 | 2 | 1.6% | 50.0% | -9.2% |
| MOMENTUM | 10 | inverse_vol | thematic | 6 | 2 | 0.4% | 50.0% | -9.3% |
| MOMENTUM | 10 | inverse_vol | thematic | 7 | 2 | 2.7% | 50.0% | -7.4% |
| MOMENTUM | 10 | inverse_vol | thematic | 8 | 2 | 5.7% | 100.0% | -6.1% |
| MOMENTUM | 10 | inverse_vol | thematic | 9 | 2 | 8.4% | 100.0% | -4.2% |
| MOMENTUM | 10 | inverse_vol | thematic | 10 | 2 | -0.2% | 50.0% | -12.4% |
| MOMENTUM | 10 | inverse_vol | thematic | 11 | 2 | -5.3% | 0.0% | -13.2% |
| MOMENTUM | 10 | inverse_vol | thematic | 12 | 2 | -4.8% | 0.0% | -12.0% |
| MOMENTUM | 10 | inverse_vol | thematic | 13 | 2 | -9.7% | 0.0% | -13.7% |
| MOMENTUM | 10 | inverse_vol | thematic | 14 | 2 | -15.6% | 0.0% | -15.4% |
| MOMENTUM | 10 | inverse_vol | thematic | 15 | 2 | -19.9% | 0.0% | -15.8% |
| MOMENTUM | 10 | inverse_vol | thematic | 16 | 2 | -19.3% | 0.0% | -14.4% |
| MOMENTUM | 10 | inverse_vol | thematic | 17 | 2 | -16.5% | 0.0% | -12.7% |
| MOMENTUM | 10 | inverse_vol | thematic | 18 | 2 | -21.3% | 0.0% | -11.0% |
| MOMENTUM | 10 | inverse_vol | thematic | 19 | 2 | -25.7% | 0.0% | -13.5% |
| MOMENTUM | 10 | inverse_vol | thematic | 20 | 2 | -25.8% | 0.0% | -20.1% |
| MOMENTUM | 10 | inverse_vol | thematic | 21 | 2 | -26.9% | 0.0% | -22.9% |
| MOMENTUM | 10 | inverse_vol | thematic | 22 | 2 | -24.2% | 0.0% | -21.3% |
| MOMENTUM | 10 | inverse_vol | thematic | 23 | 2 | -20.3% | 0.0% | -19.3% |
| MOMENTUM | 10 | inverse_vol | thematic | 24 | 2 | -20.0% | 0.0% | -18.9% |
| MOMENTUM | 10 | inverse_vol | thematic | 25 | 2 | -19.1% | 0.0% | -20.5% |
| MOMENTUM | 10 | inverse_vol | thematic | 26 | 2 | -16.9% | 0.0% | -18.5% |
| MOMENTUM | 10 | inverse_vol | thematic | 27 | 2 | -13.3% | 0.0% | -17.2% |
| MOMENTUM | 10 | inverse_vol | thematic | 28 | 2 | -9.9% | 0.0% | -18.7% |
| MOMENTUM | 10 | inverse_vol | thematic | 29 | 2 | -10.8% | 0.0% | -20.0% |
| MOMENTUM | 10 | inverse_vol | thematic | 30 | 2 | -15.6% | 0.0% | -20.9% |
| MOMENTUM | 10 | inverse_vol | thematic | 31 | 2 | -20.4% | 0.0% | -22.0% |
| MOMENTUM | 10 | inverse_vol | thematic | 32 | 2 | -18.5% | 0.0% | -23.3% |
| MOMENTUM | 10 | inverse_vol | thematic | 33 | 2 | -13.0% | 0.0% | -24.8% |
| MOMENTUM | 10 | inverse_vol | thematic | 34 | 2 | -12.3% | 0.0% | -26.9% |
| MOMENTUM | 10 | inverse_vol | thematic | 35 | 2 | -8.0% | 0.0% | -25.3% |
| MOMENTUM | 10 | inverse_vol | thematic | 36 | 2 | -3.0% | 0.0% | -24.9% |
| MOMENTUM | 15 | equal | bond | 1 | 1 | -0.8% | 0.0% | -10.0% |
| MOMENTUM | 15 | equal | bond | 2 | 1 | -2.4% | 0.0% | -25.6% |
| MOMENTUM | 15 | equal | bond | 3 | 1 | -5.0% | 0.0% | -41.0% |
| MOMENTUM | 15 | equal | bond | 4 | 1 | -3.7% | 0.0% | -37.7% |
| MOMENTUM | 15 | equal | bond | 5 | 1 | -3.3% | 0.0% | -49.9% |
| MOMENTUM | 15 | equal | bond | 6 | 1 | -3.1% | 0.0% | -54.1% |
| MOMENTUM | 15 | equal | bond | 7 | 1 | -3.3% | 0.0% | -61.7% |
| MOMENTUM | 15 | equal | bond | 8 | 1 | -3.5% | 0.0% | -57.6% |
| MOMENTUM | 15 | equal | bond | 9 | 1 | -3.2% | 0.0% | -65.6% |
| MOMENTUM | 15 | equal | bond | 10 | 1 | -4.2% | 0.0% | -69.7% |
| MOMENTUM | 15 | equal | bond | 11 | 1 | -2.6% | 0.0% | -59.3% |
| MOMENTUM | 15 | equal | bond | 12 | 1 | -1.7% | 0.0% | -61.7% |
| MOMENTUM | 15 | equal | bond | 13 | 1 | -1.5% | 0.0% | -71.7% |
| MOMENTUM | 15 | equal | bond | 14 | 1 | -1.8% | 0.0% | -71.7% |
| MOMENTUM | 15 | equal | bond | 15 | 1 | 1.3% | 100.0% | -52.6% |
| MOMENTUM | 15 | equal | bond | 16 | 1 | 1.1% | 100.0% | -47.3% |
| MOMENTUM | 15 | equal | bond | 17 | 1 | 0.5% | 100.0% | -61.7% |
| MOMENTUM | 15 | equal | bond | 18 | 1 | 4.4% | 100.0% | -51.0% |
| MOMENTUM | 15 | equal | bond | 19 | 1 | 1.6% | 100.0% | -69.0% |
| MOMENTUM | 15 | equal | bond | 20 | 1 | 0.1% | 100.0% | -76.9% |
| MOMENTUM | 15 | equal | bond | 21 | 1 | -1.2% | 0.0% | -74.3% |
| MOMENTUM | 15 | equal | bond | 22 | 1 | -2.8% | 0.0% | -89.4% |
| MOMENTUM | 15 | equal | bond | 23 | 1 | -3.8% | 0.0% | -92.4% |
| MOMENTUM | 15 | equal | bond | 24 | 1 | -4.1% | 0.0% | -98.5% |
| MOMENTUM | 15 | equal | bond | 25 | 1 | -5.0% | 0.0% | -97.7% |
| MOMENTUM | 15 | equal | bond | 26 | 1 | -5.9% | 0.0% | -107.9% |
| MOMENTUM | 15 | equal | bond | 27 | 1 | -3.9% | 0.0% | -101.9% |
| MOMENTUM | 15 | equal | bond | 28 | 1 | -4.8% | 0.0% | -99.4% |
| MOMENTUM | 15 | equal | bond | 29 | 1 | -3.9% | 0.0% | -94.0% |
| MOMENTUM | 15 | equal | bond | 30 | 1 | 0.6% | 100.0% | -75.6% |
| MOMENTUM | 15 | equal | bond | 31 | 1 | 2.4% | 100.0% | -55.4% |
| MOMENTUM | 15 | equal | bond | 32 | 1 | -0.9% | 0.0% | -76.5% |
| MOMENTUM | 15 | equal | bond | 33 | 1 | -2.5% | 0.0% | -76.1% |
| MOMENTUM | 15 | equal | bond | 34 | 1 | 2.0% | 100.0% | -69.9% |
| MOMENTUM | 15 | equal | bond | 35 | 1 | 2.8% | 100.0% | -78.6% |
| MOMENTUM | 15 | equal | bond | 36 | 1 | 3.4% | 100.0% | -87.0% |
| MOMENTUM | 15 | equal | commodity | 1 | 2 | 5.6% | 100.0% | -2.0% |
| MOMENTUM | 15 | equal | commodity | 2 | 2 | 5.7% | 100.0% | -6.6% |
| MOMENTUM | 15 | equal | commodity | 3 | 2 | 10.3% | 50.0% | -1.4% |
| MOMENTUM | 15 | equal | commodity | 4 | 2 | 13.5% | 50.0% | -1.9% |
| MOMENTUM | 15 | equal | commodity | 5 | 2 | 7.8% | 50.0% | -3.1% |
| MOMENTUM | 15 | equal | commodity | 6 | 2 | 14.2% | 50.0% | -1.1% |
| MOMENTUM | 15 | equal | commodity | 7 | 2 | 21.0% | 100.0% | 5.7% |
| MOMENTUM | 15 | equal | commodity | 8 | 2 | 33.7% | 100.0% | 14.0% |
| MOMENTUM | 15 | equal | commodity | 9 | 2 | 27.6% | 100.0% | 7.7% |
| MOMENTUM | 15 | equal | commodity | 10 | 2 | 15.5% | 100.0% | -3.0% |
| MOMENTUM | 15 | equal | commodity | 11 | 2 | 23.3% | 100.0% | 5.4% |
| MOMENTUM | 15 | equal | commodity | 12 | 2 | 28.8% | 100.0% | 13.7% |
| MOMENTUM | 15 | equal | commodity | 13 | 2 | 16.5% | 100.0% | 5.2% |
| MOMENTUM | 15 | equal | commodity | 14 | 2 | 17.6% | 100.0% | 0.6% |
| MOMENTUM | 15 | equal | commodity | 15 | 2 | 14.3% | 50.0% | -3.2% |
| MOMENTUM | 15 | equal | commodity | 16 | 2 | 3.3% | 50.0% | -15.4% |
| MOMENTUM | 15 | equal | commodity | 17 | 2 | 9.3% | 50.0% | -12.2% |
| MOMENTUM | 15 | equal | commodity | 18 | 2 | 5.2% | 50.0% | -17.6% |
| MOMENTUM | 15 | equal | commodity | 19 | 2 | 1.4% | 50.0% | -24.9% |
| MOMENTUM | 15 | equal | commodity | 20 | 2 | 3.4% | 50.0% | -20.7% |
| MOMENTUM | 15 | equal | commodity | 21 | 2 | 3.4% | 50.0% | -18.5% |
| MOMENTUM | 15 | equal | commodity | 22 | 2 | -4.2% | 50.0% | -31.5% |
| MOMENTUM | 15 | equal | commodity | 23 | 2 | -3.0% | 50.0% | -31.8% |
| MOMENTUM | 15 | equal | commodity | 24 | 2 | -1.6% | 50.0% | -33.6% |
| MOMENTUM | 15 | equal | commodity | 25 | 2 | 3.3% | 50.0% | -27.0% |
| MOMENTUM | 15 | equal | commodity | 26 | 2 | 1.2% | 50.0% | -32.3% |
| MOMENTUM | 15 | equal | commodity | 27 | 2 | 2.1% | 50.0% | -32.8% |
| MOMENTUM | 15 | equal | commodity | 28 | 2 | -3.3% | 50.0% | -40.9% |
| MOMENTUM | 15 | equal | commodity | 29 | 2 | -3.3% | 50.0% | -44.7% |
| MOMENTUM | 15 | equal | commodity | 30 | 2 | -3.3% | 50.0% | -46.1% |
| MOMENTUM | 15 | equal | commodity | 31 | 2 | 3.8% | 50.0% | -39.1% |
| MOMENTUM | 15 | equal | commodity | 32 | 2 | -4.3% | 50.0% | -51.0% |
| MOMENTUM | 15 | equal | commodity | 33 | 2 | -8.1% | 50.0% | -52.0% |
| MOMENTUM | 15 | equal | commodity | 34 | 2 | -23.2% | 0.0% | -66.2% |
| MOMENTUM | 15 | equal | commodity | 35 | 2 | -20.3% | 0.0% | -67.5% |
| MOMENTUM | 15 | equal | commodity | 36 | 2 | -16.1% | 50.0% | -59.8% |
| MOMENTUM | 15 | equal | equity_global_sector | 1 | 1 | -1.9% | 0.0% | 4.2% |
| MOMENTUM | 15 | equal | equity_global_sector | 2 | 1 | 1.8% | 100.0% | 1.7% |
| MOMENTUM | 15 | equal | equity_global_sector | 3 | 1 | 6.4% | 100.0% | 6.3% |
| MOMENTUM | 15 | equal | equity_global_sector | 4 | 1 | 7.8% | 100.0% | 9.9% |
| MOMENTUM | 15 | equal | equity_global_sector | 5 | 1 | 12.8% | 100.0% | 12.7% |
| MOMENTUM | 15 | equal | equity_global_sector | 6 | 1 | 12.9% | 100.0% | 10.0% |
| MOMENTUM | 15 | equal | equity_global_sector | 7 | 1 | 17.6% | 100.0% | 12.3% |
| MOMENTUM | 15 | equal | equity_global_sector | 8 | 1 | 17.8% | 100.0% | 8.9% |
| MOMENTUM | 15 | equal | equity_global_sector | 9 | 1 | 28.1% | 100.0% | 20.8% |
| MOMENTUM | 15 | equal | equity_global_sector | 10 | 1 | 26.0% | 100.0% | 26.8% |
| MOMENTUM | 15 | equal | equity_global_sector | 11 | 1 | 12.2% | 100.0% | 26.2% |
| MOMENTUM | 15 | equal | equity_global_sector | 12 | 1 | 11.8% | 100.0% | 17.4% |
| MOMENTUM | 15 | equal | equity_global_sector | 13 | 1 | 10.7% | 100.0% | 11.5% |
| MOMENTUM | 15 | equal | equity_global_sector | 14 | 1 | 8.4% | 100.0% | 6.3% |
| MOMENTUM | 15 | equal | equity_global_sector | 15 | 1 | 9.0% | 100.0% | 1.4% |
| MOMENTUM | 15 | equal | equity_global_sector | 16 | 1 | 11.3% | 100.0% | -2.8% |
| MOMENTUM | 15 | equal | equity_global_sector | 17 | 1 | 13.1% | 100.0% | 2.4% |
| MOMENTUM | 15 | equal | equity_global_sector | 18 | 1 | 11.0% | 100.0% | 2.7% |
| MOMENTUM | 15 | equal | equity_global_sector | 19 | 1 | 15.4% | 100.0% | -5.6% |
| MOMENTUM | 15 | equal | equity_global_sector | 20 | 1 | 13.7% | 100.0% | -12.9% |
| MOMENTUM | 15 | equal | equity_global_sector | 21 | 1 | 14.7% | 100.0% | -11.5% |
| MOMENTUM | 15 | equal | equity_global_sector | 22 | 1 | 15.4% | 100.0% | -13.7% |
| MOMENTUM | 15 | equal | equity_global_sector | 23 | 1 | 28.9% | 100.0% | -3.9% |
| MOMENTUM | 15 | equal | equity_global_sector | 24 | 1 | 34.8% | 100.0% | -3.7% |
| MOMENTUM | 15 | equal | equity_global_sector | 25 | 1 | 30.2% | 100.0% | -10.3% |
| MOMENTUM | 15 | equal | equity_global_sector | 26 | 1 | 35.1% | 100.0% | -7.1% |
| MOMENTUM | 15 | equal | equity_global_sector | 27 | 1 | 37.5% | 100.0% | -6.1% |
| MOMENTUM | 15 | equal | equity_global_sector | 28 | 1 | 38.3% | 100.0% | -8.4% |
| MOMENTUM | 15 | equal | equity_global_sector | 29 | 1 | 28.2% | 100.0% | -12.3% |
| MOMENTUM | 15 | equal | equity_global_sector | 30 | 1 | 34.2% | 100.0% | -13.9% |
| MOMENTUM | 15 | equal | equity_global_sector | 31 | 1 | 34.3% | 100.0% | -10.3% |
| MOMENTUM | 15 | equal | equity_global_sector | 32 | 1 | 44.1% | 100.0% | -6.1% |
| MOMENTUM | 15 | equal | equity_global_sector | 33 | 1 | 41.6% | 100.0% | -1.8% |
| MOMENTUM | 15 | equal | equity_global_sector | 34 | 1 | 41.0% | 100.0% | 2.0% |
| MOMENTUM | 15 | equal | equity_global_sector | 35 | 1 | 48.4% | 100.0% | 6.7% |
| MOMENTUM | 15 | equal | equity_global_sector | 36 | 1 | 51.2% | 100.0% | 20.9% |
| MOMENTUM | 15 | equal | leveraged_short | 1 | 110 | 768.2% | 50.9% | 767.4% |
| MOMENTUM | 15 | equal | leveraged_short | 2 | 109 | 966.2% | 52.3% | 964.5% |
| MOMENTUM | 15 | equal | leveraged_short | 3 | 108 | 1504.7% | 50.0% | 1502.2% |
| MOMENTUM | 15 | equal | leveraged_short | 4 | 107 | 1120.4% | 54.2% | 1117.1% |
| MOMENTUM | 15 | equal | leveraged_short | 5 | 106 | 1064.8% | 55.7% | 1060.4% |
| MOMENTUM | 15 | equal | leveraged_short | 6 | 105 | 783.6% | 47.6% | 778.1% |
| MOMENTUM | 15 | equal | leveraged_short | 7 | 104 | 1580.5% | 51.0% | 1574.2% |
| MOMENTUM | 15 | equal | leveraged_short | 8 | 103 | 1847.0% | 51.5% | 1839.5% |
| MOMENTUM | 15 | equal | leveraged_short | 9 | 102 | 1918.9% | 51.0% | 1910.4% |
| MOMENTUM | 15 | equal | leveraged_short | 10 | 101 | 1371.7% | 52.5% | 1362.2% |
| MOMENTUM | 15 | equal | leveraged_short | 11 | 100 | 1335.6% | 53.0% | 1324.7% |
| MOMENTUM | 15 | equal | leveraged_short | 12 | 99 | 415.4% | 52.5% | 403.3% |
| MOMENTUM | 15 | equal | leveraged_short | 13 | 98 | 709.4% | 54.1% | 696.1% |
| MOMENTUM | 15 | equal | leveraged_short | 14 | 97 | 2245.3% | 52.6% | 2230.9% |
| MOMENTUM | 15 | equal | leveraged_short | 15 | 96 | 1545.2% | 50.0% | 1529.6% |
| MOMENTUM | 15 | equal | leveraged_short | 16 | 95 | 914.6% | 50.5% | 897.5% |
| MOMENTUM | 15 | equal | leveraged_short | 17 | 94 | 984.2% | 48.9% | 965.7% |
| MOMENTUM | 15 | equal | leveraged_short | 18 | 93 | 1052.9% | 50.5% | 1032.8% |
| MOMENTUM | 15 | equal | leveraged_short | 19 | 92 | 1791.5% | 54.3% | 1769.6% |
| MOMENTUM | 15 | equal | leveraged_short | 20 | 91 | 3206.6% | 54.9% | 3183.5% |
| MOMENTUM | 15 | equal | leveraged_short | 21 | 90 | 3746.2% | 56.7% | 3721.8% |
| MOMENTUM | 15 | equal | leveraged_short | 22 | 89 | 3491.4% | 55.1% | 3465.9% |
| MOMENTUM | 15 | equal | leveraged_short | 23 | 88 | 2686.4% | 50.0% | 2660.0% |
| MOMENTUM | 15 | equal | leveraged_short | 24 | 87 | 2073.1% | 52.9% | 2045.4% |
| MOMENTUM | 15 | equal | leveraged_short | 25 | 86 | 730.2% | 57.0% | 701.4% |
| MOMENTUM | 15 | equal | leveraged_short | 26 | 85 | 1125.9% | 54.1% | 1096.2% |
| MOMENTUM | 15 | equal | leveraged_short | 27 | 84 | 2076.4% | 53.6% | 2045.9% |
| MOMENTUM | 15 | equal | leveraged_short | 28 | 83 | 1196.1% | 54.2% | 1164.9% |
| MOMENTUM | 15 | equal | leveraged_short | 29 | 82 | 333.1% | 52.4% | 301.3% |
| MOMENTUM | 15 | equal | leveraged_short | 30 | 81 | 155.6% | 55.6% | 123.0% |
| MOMENTUM | 15 | equal | leveraged_short | 31 | 80 | 215.1% | 47.5% | 181.3% |
| MOMENTUM | 15 | equal | leveraged_short | 32 | 79 | 257.5% | 49.4% | 222.8% |
| MOMENTUM | 15 | equal | leveraged_short | 33 | 78 | 48.7% | 51.3% | 13.3% |
| MOMENTUM | 15 | equal | leveraged_short | 34 | 77 | 42.9% | 50.6% | 6.1% |
| MOMENTUM | 15 | equal | leveraged_short | 35 | 76 | 45.0% | 51.3% | 6.7% |
| MOMENTUM | 15 | equal | leveraged_short | 36 | 75 | 60.9% | 57.3% | 21.2% |
| MOMENTUM | 15 | equal | mixed | 1 | 99 | 38.1% | 53.5% | 37.0% |
| MOMENTUM | 15 | equal | mixed | 2 | 99 | 24.7% | 55.6% | 22.4% |
| MOMENTUM | 15 | equal | mixed | 3 | 99 | 31.7% | 54.5% | 28.2% |
| MOMENTUM | 15 | equal | mixed | 4 | 99 | 38.5% | 49.5% | 33.9% |
| MOMENTUM | 15 | equal | mixed | 5 | 99 | 23.4% | 49.5% | 17.7% |
| MOMENTUM | 15 | equal | mixed | 6 | 99 | 40.7% | 50.5% | 34.4% |
| MOMENTUM | 15 | equal | mixed | 7 | 99 | 13.6% | 49.5% | 6.2% |
| MOMENTUM | 15 | equal | mixed | 8 | 99 | 23.4% | 53.5% | 15.4% |
| MOMENTUM | 15 | equal | mixed | 9 | 99 | 24.0% | 54.5% | 15.2% |
| MOMENTUM | 15 | equal | mixed | 10 | 99 | 35.2% | 53.5% | 25.3% |
| MOMENTUM | 15 | equal | mixed | 11 | 99 | 22.7% | 55.6% | 12.0% |
| MOMENTUM | 15 | equal | mixed | 12 | 99 | 33.9% | 53.5% | 22.6% |
| MOMENTUM | 15 | equal | mixed | 13 | 99 | 17.2% | 49.5% | 5.1% |
| MOMENTUM | 15 | equal | mixed | 14 | 99 | 5.2% | 46.5% | -7.6% |
| MOMENTUM | 15 | equal | mixed | 15 | 99 | 36.2% | 48.5% | 22.6% |
| MOMENTUM | 15 | equal | mixed | 16 | 99 | 42.9% | 45.5% | 28.8% |
| MOMENTUM | 15 | equal | mixed | 17 | 99 | 54.1% | 44.4% | 39.3% |
| MOMENTUM | 15 | equal | mixed | 18 | 99 | 26.8% | 41.4% | 11.4% |
| MOMENTUM | 15 | equal | mixed | 19 | 99 | 16.3% | 39.4% | 0.9% |
| MOMENTUM | 15 | equal | mixed | 20 | 99 | 14.8% | 36.4% | -1.3% |
| MOMENTUM | 15 | equal | mixed | 21 | 99 | 18.1% | 37.4% | 1.3% |
| MOMENTUM | 15 | equal | mixed | 22 | 99 | 19.0% | 42.4% | 1.5% |
| MOMENTUM | 15 | equal | mixed | 23 | 99 | 10.1% | 46.5% | -8.1% |
| MOMENTUM | 15 | equal | mixed | 24 | 99 | 23.2% | 48.5% | 4.3% |
| MOMENTUM | 15 | equal | mixed | 25 | 99 | 11.7% | 49.5% | -8.0% |
| MOMENTUM | 15 | equal | mixed | 26 | 99 | 12.3% | 51.5% | -8.1% |
| MOMENTUM | 15 | equal | mixed | 27 | 99 | 15.8% | 50.5% | -5.6% |
| MOMENTUM | 15 | equal | mixed | 28 | 99 | 32.1% | 51.5% | 9.5% |
| MOMENTUM | 15 | equal | mixed | 29 | 99 | 45.0% | 51.5% | 21.3% |
| MOMENTUM | 15 | equal | mixed | 30 | 99 | 33.3% | 52.5% | 8.5% |
| MOMENTUM | 15 | equal | mixed | 31 | 99 | 33.7% | 50.5% | 7.8% |
| MOMENTUM | 15 | equal | mixed | 32 | 99 | 33.3% | 50.5% | 6.4% |
| MOMENTUM | 15 | equal | mixed | 33 | 99 | 35.2% | 51.5% | 6.8% |
| MOMENTUM | 15 | equal | mixed | 34 | 99 | 37.4% | 54.5% | 8.1% |
| MOMENTUM | 15 | equal | mixed | 35 | 99 | 37.5% | 57.6% | 7.6% |
| MOMENTUM | 15 | equal | mixed | 36 | 99 | 38.0% | 56.6% | 7.2% |
| MOMENTUM | 15 | inverse_vol | bond | 1 | 1 | -0.3% | 0.0% | 2.4% |
| MOMENTUM | 15 | inverse_vol | bond | 2 | 1 | 1.0% | 100.0% | -1.6% |
| MOMENTUM | 15 | inverse_vol | bond | 3 | 1 | -0.0% | 0.0% | -4.5% |
| MOMENTUM | 15 | inverse_vol | bond | 4 | 1 | 1.2% | 100.0% | 2.3% |
| MOMENTUM | 15 | inverse_vol | bond | 5 | 1 | 2.2% | 100.0% | 1.2% |
| MOMENTUM | 15 | inverse_vol | bond | 6 | 1 | 3.0% | 100.0% | -4.5% |
| MOMENTUM | 15 | inverse_vol | bond | 7 | 1 | 2.8% | 100.0% | -4.5% |
| MOMENTUM | 15 | inverse_vol | bond | 8 | 1 | 6.6% | 100.0% | 9.4% |
| MOMENTUM | 15 | inverse_vol | bond | 9 | 1 | 6.3% | 100.0% | 12.6% |
| MOMENTUM | 15 | inverse_vol | bond | 10 | 1 | 5.1% | 100.0% | 2.6% |
| MOMENTUM | 15 | inverse_vol | bond | 11 | 1 | 8.6% | 100.0% | 10.5% |
| MOMENTUM | 15 | inverse_vol | bond | 12 | 1 | 6.7% | 100.0% | -1.0% |
| MOMENTUM | 15 | inverse_vol | bond | 13 | 1 | 6.2% | 100.0% | -5.5% |
| MOMENTUM | 15 | inverse_vol | bond | 14 | 1 | 5.5% | 100.0% | -3.8% |
| MOMENTUM | 15 | inverse_vol | bond | 15 | 1 | 4.7% | 100.0% | -13.1% |
| MOMENTUM | 15 | inverse_vol | bond | 16 | 1 | 2.9% | 100.0% | -16.2% |
| MOMENTUM | 15 | inverse_vol | bond | 17 | 1 | 3.6% | 100.0% | -19.2% |
| MOMENTUM | 15 | inverse_vol | bond | 18 | 1 | 2.4% | 100.0% | -19.3% |
| MOMENTUM | 15 | inverse_vol | bond | 19 | 1 | 2.4% | 100.0% | -25.2% |
| MOMENTUM | 15 | inverse_vol | bond | 20 | 1 | 4.0% | 100.0% | -21.1% |
| MOMENTUM | 15 | inverse_vol | bond | 21 | 1 | 3.5% | 100.0% | -19.4% |
| MOMENTUM | 15 | inverse_vol | bond | 22 | 1 | 4.8% | 100.0% | -15.3% |
| MOMENTUM | 15 | inverse_vol | bond | 23 | 1 | 9.6% | 100.0% | -1.6% |
| MOMENTUM | 15 | inverse_vol | bond | 24 | 1 | 10.1% | 100.0% | 10.4% |
| MOMENTUM | 15 | inverse_vol | bond | 25 | 1 | 8.4% | 100.0% | -2.5% |
| MOMENTUM | 15 | inverse_vol | bond | 26 | 1 | 6.9% | 100.0% | -2.8% |
| MOMENTUM | 15 | inverse_vol | bond | 27 | 1 | 10.5% | 100.0% | 1.9% |
| MOMENTUM | 15 | inverse_vol | bond | 28 | 1 | 13.7% | 100.0% | -0.9% |
| MOMENTUM | 15 | inverse_vol | bond | 29 | 1 | 14.5% | 100.0% | -5.7% |
| MOMENTUM | 15 | inverse_vol | bond | 30 | 1 | 14.9% | 100.0% | -6.6% |
| MOMENTUM | 15 | inverse_vol | bond | 31 | 1 | 14.9% | 100.0% | -5.3% |
| MOMENTUM | 15 | inverse_vol | bond | 32 | 1 | 16.7% | 100.0% | 7.7% |
| MOMENTUM | 15 | inverse_vol | bond | 33 | 1 | 15.3% | 100.0% | 0.8% |
| MOMENTUM | 15 | inverse_vol | bond | 34 | 1 | 17.2% | 100.0% | 1.7% |
| MOMENTUM | 15 | inverse_vol | bond | 35 | 1 | 18.2% | 100.0% | -0.5% |
| MOMENTUM | 15 | inverse_vol | bond | 36 | 1 | 19.1% | 100.0% | -2.8% |
| MOMENTUM | 15 | inverse_vol | commodity | 1 | 4 | 4.2% | 75.0% | 1.2% |
| MOMENTUM | 15 | inverse_vol | commodity | 2 | 4 | 10.7% | 100.0% | 2.0% |
| MOMENTUM | 15 | inverse_vol | commodity | 3 | 4 | 12.4% | 100.0% | 2.5% |
| MOMENTUM | 15 | inverse_vol | commodity | 4 | 4 | 14.9% | 100.0% | 2.0% |
| MOMENTUM | 15 | inverse_vol | commodity | 5 | 4 | 11.6% | 100.0% | 1.5% |
| MOMENTUM | 15 | inverse_vol | commodity | 6 | 4 | 14.3% | 100.0% | 3.2% |
| MOMENTUM | 15 | inverse_vol | commodity | 7 | 4 | 13.7% | 75.0% | 2.0% |
| MOMENTUM | 15 | inverse_vol | commodity | 8 | 4 | 16.1% | 100.0% | 2.4% |
| MOMENTUM | 15 | inverse_vol | commodity | 9 | 4 | 17.4% | 100.0% | 3.5% |
| MOMENTUM | 15 | inverse_vol | commodity | 10 | 4 | 15.5% | 100.0% | 3.6% |
| MOMENTUM | 15 | inverse_vol | commodity | 11 | 4 | 10.3% | 75.0% | 1.4% |
| MOMENTUM | 15 | inverse_vol | commodity | 12 | 4 | 11.6% | 100.0% | 1.1% |
| MOMENTUM | 15 | inverse_vol | commodity | 13 | 4 | 5.8% | 100.0% | -3.3% |
| MOMENTUM | 15 | inverse_vol | commodity | 14 | 4 | 7.4% | 100.0% | -5.4% |
| MOMENTUM | 15 | inverse_vol | commodity | 15 | 4 | 9.3% | 100.0% | -5.1% |
| MOMENTUM | 15 | inverse_vol | commodity | 16 | 4 | 6.4% | 100.0% | -10.3% |
| MOMENTUM | 15 | inverse_vol | commodity | 17 | 4 | 3.6% | 50.0% | -15.8% |
| MOMENTUM | 15 | inverse_vol | commodity | 18 | 4 | 2.6% | 50.0% | -16.9% |
| MOMENTUM | 15 | inverse_vol | commodity | 19 | 4 | -1.1% | 25.0% | -19.1% |
| MOMENTUM | 15 | inverse_vol | commodity | 20 | 4 | -0.4% | 25.0% | -19.9% |
| MOMENTUM | 15 | inverse_vol | commodity | 21 | 4 | -0.4% | 50.0% | -18.3% |
| MOMENTUM | 15 | inverse_vol | commodity | 22 | 4 | -2.5% | 50.0% | -25.5% |
| MOMENTUM | 15 | inverse_vol | commodity | 23 | 4 | -2.0% | 50.0% | -27.9% |
| MOMENTUM | 15 | inverse_vol | commodity | 24 | 4 | -3.3% | 25.0% | -31.1% |
| MOMENTUM | 15 | inverse_vol | commodity | 25 | 4 | -0.6% | 50.0% | -28.6% |
| MOMENTUM | 15 | inverse_vol | commodity | 26 | 4 | -2.1% | 25.0% | -31.0% |
| MOMENTUM | 15 | inverse_vol | commodity | 27 | 4 | 36.4% | 50.0% | 4.0% |
| MOMENTUM | 15 | inverse_vol | commodity | 28 | 4 | 33.2% | 50.0% | -0.6% |
| MOMENTUM | 15 | inverse_vol | commodity | 29 | 4 | 35.0% | 50.0% | -1.8% |
| MOMENTUM | 15 | inverse_vol | commodity | 30 | 4 | 30.4% | 50.0% | -8.6% |
| MOMENTUM | 15 | inverse_vol | commodity | 31 | 4 | 30.9% | 50.0% | -8.8% |
| MOMENTUM | 15 | inverse_vol | commodity | 32 | 4 | 23.5% | 50.0% | -16.7% |
| MOMENTUM | 15 | inverse_vol | commodity | 33 | 4 | 22.0% | 50.0% | -19.1% |
| MOMENTUM | 15 | inverse_vol | commodity | 34 | 4 | 17.2% | 25.0% | -21.5% |
| MOMENTUM | 15 | inverse_vol | commodity | 35 | 4 | 16.7% | 25.0% | -26.2% |
| MOMENTUM | 15 | inverse_vol | commodity | 36 | 4 | 14.6% | 50.0% | -28.4% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 1 | 6 | -1.6% | 50.0% | 1.6% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 2 | 6 | -2.7% | 33.3% | -3.3% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 3 | 6 | -1.3% | 50.0% | -2.7% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 4 | 6 | -1.2% | 50.0% | -2.6% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 5 | 6 | 11.2% | 66.7% | 6.3% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 6 | 6 | -0.9% | 50.0% | -7.6% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 7 | 6 | 1.7% | 66.7% | -7.1% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 8 | 6 | 1.8% | 66.7% | -8.1% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 9 | 6 | 0.3% | 50.0% | -8.8% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 10 | 6 | -0.7% | 66.7% | -9.3% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 11 | 6 | -0.4% | 66.7% | -6.3% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 12 | 6 | -0.2% | 66.7% | -9.9% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 13 | 6 | -0.9% | 66.7% | -10.3% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 14 | 6 | -3.7% | 50.0% | -14.5% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 15 | 6 | 8.2% | 66.7% | -3.9% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 16 | 6 | 9.8% | 66.7% | -5.3% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 17 | 6 | 10.6% | 66.7% | -4.9% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 18 | 6 | -1.8% | 66.7% | -15.4% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 19 | 6 | 0.3% | 66.7% | -18.3% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 20 | 6 | -1.2% | 66.7% | -22.6% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 21 | 6 | 1.3% | 66.7% | -18.3% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 22 | 6 | 4.4% | 66.7% | -18.8% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 23 | 6 | 6.5% | 66.7% | -18.0% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 24 | 6 | 7.6% | 66.7% | -18.4% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 25 | 6 | 9.9% | 66.7% | -18.9% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 26 | 6 | 12.0% | 66.7% | -16.8% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 27 | 6 | 14.7% | 66.7% | -15.8% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 28 | 6 | 17.2% | 66.7% | -14.4% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 29 | 6 | 16.5% | 66.7% | -10.6% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 30 | 6 | 21.3% | 66.7% | -8.7% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 31 | 6 | 24.8% | 66.7% | -5.8% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 32 | 6 | 29.0% | 66.7% | -3.1% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 33 | 6 | 27.5% | 66.7% | -4.1% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 34 | 6 | 29.5% | 66.7% | -2.8% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 35 | 6 | 31.1% | 66.7% | -2.5% |
| MOMENTUM | 15 | inverse_vol | equity_global_sector | 36 | 6 | 33.2% | 66.7% | -0.9% |
| MOMENTUM | 15 | inverse_vol | geographic | 1 | 1 | -0.4% | 0.0% | -3.0% |
| MOMENTUM | 15 | inverse_vol | geographic | 2 | 1 | 1.8% | 100.0% | 2.6% |
| MOMENTUM | 15 | inverse_vol | geographic | 3 | 1 | -4.8% | 0.0% | -5.2% |
| MOMENTUM | 15 | inverse_vol | geographic | 4 | 1 | -1.8% | 0.0% | -3.6% |
| MOMENTUM | 15 | inverse_vol | geographic | 5 | 1 | -6.9% | 0.0% | -6.2% |
| MOMENTUM | 15 | inverse_vol | geographic | 6 | 1 | 0.9% | 100.0% | 2.9% |
| MOMENTUM | 15 | inverse_vol | geographic | 7 | 1 | 12.0% | 100.0% | 8.5% |
| MOMENTUM | 15 | inverse_vol | geographic | 8 | 1 | 16.8% | 100.0% | 14.8% |
| MOMENTUM | 15 | inverse_vol | geographic | 9 | 1 | 15.4% | 100.0% | 10.5% |
| MOMENTUM | 15 | inverse_vol | geographic | 10 | 1 | 18.4% | 100.0% | 13.5% |
| MOMENTUM | 15 | inverse_vol | geographic | 11 | 1 | 13.1% | 100.0% | 11.0% |
| MOMENTUM | 15 | inverse_vol | geographic | 12 | 1 | 17.6% | 100.0% | 14.6% |
| MOMENTUM | 15 | inverse_vol | geographic | 13 | 1 | 6.6% | 100.0% | 10.6% |
| MOMENTUM | 15 | inverse_vol | geographic | 14 | 1 | 1.7% | 100.0% | 9.0% |
| MOMENTUM | 15 | inverse_vol | geographic | 15 | 1 | 10.2% | 100.0% | 10.5% |
| MOMENTUM | 15 | inverse_vol | geographic | 16 | 1 | 13.3% | 100.0% | 14.1% |
| MOMENTUM | 15 | inverse_vol | geographic | 17 | 1 | 5.8% | 100.0% | 8.6% |
| MOMENTUM | 15 | inverse_vol | geographic | 18 | 1 | -11.2% | 0.0% | -3.2% |
| MOMENTUM | 15 | inverse_vol | geographic | 19 | 1 | -16.1% | 0.0% | -6.9% |
| MOMENTUM | 15 | inverse_vol | geographic | 20 | 1 | -12.9% | 0.0% | -10.5% |
| MOMENTUM | 15 | inverse_vol | geographic | 21 | 1 | -9.8% | 0.0% | -8.7% |
| MOMENTUM | 15 | inverse_vol | geographic | 22 | 1 | -10.8% | 0.0% | -10.0% |
| MOMENTUM | 15 | inverse_vol | geographic | 23 | 1 | -20.8% | 0.0% | -19.9% |
| MOMENTUM | 15 | inverse_vol | geographic | 24 | 1 | -16.5% | 0.0% | -19.4% |
| MOMENTUM | 15 | inverse_vol | geographic | 25 | 1 | -15.2% | 0.0% | -18.5% |
| MOMENTUM | 15 | inverse_vol | geographic | 26 | 1 | -17.7% | 0.0% | -21.9% |
| MOMENTUM | 15 | inverse_vol | geographic | 27 | 1 | -13.8% | 0.0% | -16.0% |
| MOMENTUM | 15 | inverse_vol | geographic | 28 | 1 | -15.2% | 0.0% | -18.5% |
| MOMENTUM | 15 | inverse_vol | geographic | 29 | 1 | -3.9% | 0.0% | -9.2% |
| MOMENTUM | 15 | inverse_vol | geographic | 30 | 1 | -6.3% | 0.0% | -14.6% |
| MOMENTUM | 15 | inverse_vol | geographic | 31 | 1 | -4.4% | 0.0% | -15.5% |
| MOMENTUM | 15 | inverse_vol | geographic | 32 | 1 | 3.9% | 100.0% | -8.7% |
| MOMENTUM | 15 | inverse_vol | geographic | 33 | 1 | 5.2% | 100.0% | -9.3% |
| MOMENTUM | 15 | inverse_vol | geographic | 34 | 1 | 7.0% | 100.0% | -9.9% |
| MOMENTUM | 15 | inverse_vol | geographic | 35 | 1 | 4.9% | 100.0% | -12.9% |
| MOMENTUM | 15 | inverse_vol | geographic | 36 | 1 | 9.1% | 100.0% | -12.0% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 1 | 88 | 506.1% | 54.5% | 505.3% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 2 | 87 | 557.6% | 55.2% | 555.7% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 3 | 86 | 919.2% | 54.7% | 916.4% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 4 | 85 | 624.3% | 52.9% | 620.5% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 5 | 85 | 579.7% | 56.5% | 575.5% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 6 | 84 | 368.7% | 54.8% | 363.0% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 7 | 83 | 575.3% | 55.4% | 568.4% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 8 | 82 | 618.8% | 50.0% | 610.8% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 9 | 81 | 675.2% | 46.9% | 666.3% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 10 | 80 | 530.4% | 51.2% | 520.6% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 11 | 79 | 498.6% | 53.2% | 487.5% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 12 | 78 | 220.9% | 52.6% | 209.0% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 13 | 77 | 297.5% | 50.6% | 284.5% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 14 | 76 | 1028.3% | 50.0% | 1014.0% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 15 | 75 | 734.8% | 49.3% | 719.5% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 16 | 74 | 463.0% | 50.0% | 446.1% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 17 | 73 | 526.0% | 50.7% | 507.7% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 18 | 72 | 551.0% | 56.9% | 531.1% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 19 | 71 | 864.5% | 46.5% | 842.8% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 20 | 70 | 1710.7% | 52.9% | 1687.8% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 21 | 69 | 2031.7% | 47.8% | 2007.4% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 22 | 68 | 1967.9% | 51.5% | 1942.3% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 23 | 67 | 1489.5% | 50.7% | 1462.9% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 24 | 66 | 1254.3% | 51.5% | 1226.5% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 25 | 65 | 437.1% | 56.9% | 408.7% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 26 | 64 | 574.9% | 54.7% | 545.1% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 27 | 63 | 1219.0% | 57.1% | 1188.7% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 28 | 62 | 751.6% | 51.6% | 720.7% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 29 | 61 | 235.1% | 45.9% | 203.4% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 30 | 60 | 119.5% | 51.7% | 86.9% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 31 | 59 | 138.6% | 47.5% | 105.1% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 32 | 58 | 201.5% | 50.0% | 167.6% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 33 | 57 | 63.7% | 50.9% | 28.4% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 34 | 56 | 88.6% | 53.6% | 51.9% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 35 | 55 | 143.3% | 56.4% | 105.5% |
| MOMENTUM | 15 | inverse_vol | leveraged_short | 36 | 54 | 158.7% | 53.7% | 119.6% |
| MOMENTUM | 15 | inverse_vol | mixed | 1 | 112 | 28.2% | 50.0% | 26.8% |
| MOMENTUM | 15 | inverse_vol | mixed | 2 | 112 | 6.6% | 47.3% | 4.5% |
| MOMENTUM | 15 | inverse_vol | mixed | 3 | 112 | 19.1% | 45.5% | 15.8% |
| MOMENTUM | 15 | inverse_vol | mixed | 4 | 112 | 19.3% | 47.3% | 15.0% |
| MOMENTUM | 15 | inverse_vol | mixed | 5 | 111 | 6.0% | 48.6% | 0.2% |
| MOMENTUM | 15 | inverse_vol | mixed | 6 | 111 | 6.6% | 50.5% | 0.3% |
| MOMENTUM | 15 | inverse_vol | mixed | 7 | 111 | 6.5% | 47.7% | -0.7% |
| MOMENTUM | 15 | inverse_vol | mixed | 8 | 111 | 7.1% | 46.8% | -0.8% |
| MOMENTUM | 15 | inverse_vol | mixed | 9 | 111 | 7.1% | 52.3% | -2.1% |
| MOMENTUM | 15 | inverse_vol | mixed | 10 | 111 | 18.4% | 54.1% | 8.2% |
| MOMENTUM | 15 | inverse_vol | mixed | 11 | 111 | 21.9% | 51.4% | 10.5% |
| MOMENTUM | 15 | inverse_vol | mixed | 12 | 111 | 34.5% | 52.3% | 22.2% |
| MOMENTUM | 15 | inverse_vol | mixed | 13 | 111 | 20.8% | 52.3% | 7.5% |
| MOMENTUM | 15 | inverse_vol | mixed | 14 | 111 | 7.9% | 55.9% | -6.2% |
| MOMENTUM | 15 | inverse_vol | mixed | 15 | 111 | 27.7% | 55.0% | 12.9% |
| MOMENTUM | 15 | inverse_vol | mixed | 16 | 111 | 27.8% | 55.0% | 12.5% |
| MOMENTUM | 15 | inverse_vol | mixed | 17 | 111 | 26.7% | 48.6% | 10.6% |
| MOMENTUM | 15 | inverse_vol | mixed | 18 | 111 | 8.3% | 50.5% | -8.8% |
| MOMENTUM | 15 | inverse_vol | mixed | 19 | 111 | 11.4% | 51.4% | -6.2% |
| MOMENTUM | 15 | inverse_vol | mixed | 20 | 111 | 13.4% | 48.6% | -4.8% |
| MOMENTUM | 15 | inverse_vol | mixed | 21 | 111 | 15.6% | 49.5% | -3.4% |
| MOMENTUM | 15 | inverse_vol | mixed | 22 | 111 | 16.0% | 54.1% | -3.7% |
| MOMENTUM | 15 | inverse_vol | mixed | 23 | 111 | 17.3% | 54.1% | -3.1% |
| MOMENTUM | 15 | inverse_vol | mixed | 24 | 111 | 40.7% | 56.8% | 19.4% |
| MOMENTUM | 15 | inverse_vol | mixed | 25 | 111 | 17.8% | 55.0% | -4.4% |
| MOMENTUM | 15 | inverse_vol | mixed | 26 | 111 | 18.1% | 52.3% | -4.8% |
| MOMENTUM | 15 | inverse_vol | mixed | 27 | 111 | 18.6% | 57.7% | -5.3% |
| MOMENTUM | 15 | inverse_vol | mixed | 28 | 111 | 41.2% | 63.1% | 16.2% |
| MOMENTUM | 15 | inverse_vol | mixed | 29 | 111 | 28.4% | 58.6% | 2.4% |
| MOMENTUM | 15 | inverse_vol | mixed | 30 | 111 | 29.5% | 57.7% | 2.7% |
| MOMENTUM | 15 | inverse_vol | mixed | 31 | 111 | 29.4% | 61.3% | 1.4% |
| MOMENTUM | 15 | inverse_vol | mixed | 32 | 111 | 43.0% | 60.4% | 13.4% |
| MOMENTUM | 15 | inverse_vol | mixed | 33 | 111 | 31.5% | 64.0% | 1.0% |
| MOMENTUM | 15 | inverse_vol | mixed | 34 | 111 | 57.9% | 66.7% | 26.5% |
| MOMENTUM | 15 | inverse_vol | mixed | 35 | 111 | 58.1% | 64.0% | 25.8% |
| MOMENTUM | 15 | inverse_vol | mixed | 36 | 111 | 59.7% | 64.9% | 26.5% |
| MOMENTUM | 15 | inverse_vol | thematic | 1 | 1 | -1.8% | 0.0% | -4.7% |
| MOMENTUM | 15 | inverse_vol | thematic | 2 | 1 | -0.1% | 0.0% | -7.3% |
| MOMENTUM | 15 | inverse_vol | thematic | 3 | 1 | -2.6% | 0.0% | -11.4% |
| MOMENTUM | 15 | inverse_vol | thematic | 4 | 1 | 3.9% | 100.0% | -6.3% |
| MOMENTUM | 15 | inverse_vol | thematic | 5 | 1 | -1.3% | 0.0% | -12.5% |
| MOMENTUM | 15 | inverse_vol | thematic | 6 | 1 | 0.9% | 100.0% | -12.7% |
| MOMENTUM | 15 | inverse_vol | thematic | 7 | 1 | -2.3% | 0.0% | -11.1% |
| MOMENTUM | 15 | inverse_vol | thematic | 8 | 1 | 2.8% | 100.0% | -11.8% |
| MOMENTUM | 15 | inverse_vol | thematic | 9 | 1 | 6.5% | 100.0% | -5.5% |
| MOMENTUM | 15 | inverse_vol | thematic | 10 | 1 | 3.0% | 100.0% | -13.4% |
| MOMENTUM | 15 | inverse_vol | thematic | 11 | 1 | -6.9% | 0.0% | -18.0% |
| MOMENTUM | 15 | inverse_vol | thematic | 12 | 1 | -7.5% | 0.0% | -15.1% |
| MOMENTUM | 15 | inverse_vol | thematic | 13 | 1 | -8.5% | 0.0% | -18.3% |
| MOMENTUM | 15 | inverse_vol | thematic | 14 | 1 | -16.3% | 0.0% | -17.2% |
| MOMENTUM | 15 | inverse_vol | thematic | 15 | 1 | -17.4% | 0.0% | -18.8% |
| MOMENTUM | 15 | inverse_vol | thematic | 16 | 1 | -22.3% | 0.0% | -15.4% |
| MOMENTUM | 15 | inverse_vol | thematic | 17 | 1 | -15.8% | 0.0% | -15.5% |
| MOMENTUM | 15 | inverse_vol | thematic | 18 | 1 | -18.5% | 0.0% | -13.9% |
| MOMENTUM | 15 | inverse_vol | thematic | 19 | 1 | -25.5% | 0.0% | -11.9% |
| MOMENTUM | 15 | inverse_vol | thematic | 20 | 1 | -27.6% | 0.0% | -19.5% |
| MOMENTUM | 15 | inverse_vol | thematic | 21 | 1 | -25.2% | 0.0% | -24.8% |
| MOMENTUM | 15 | inverse_vol | thematic | 22 | 1 | -29.2% | 0.0% | -24.1% |
| MOMENTUM | 15 | inverse_vol | thematic | 23 | 1 | -21.3% | 0.0% | -23.4% |
| MOMENTUM | 15 | inverse_vol | thematic | 24 | 1 | -22.8% | 0.0% | -21.5% |
| MOMENTUM | 15 | inverse_vol | thematic | 25 | 1 | -19.0% | 0.0% | -21.0% |
| MOMENTUM | 15 | inverse_vol | thematic | 26 | 1 | -19.8% | 0.0% | -23.4% |
| MOMENTUM | 15 | inverse_vol | thematic | 27 | 1 | -18.3% | 0.0% | -20.8% |
| MOMENTUM | 15 | inverse_vol | thematic | 28 | 1 | -15.6% | 0.0% | -24.0% |
| MOMENTUM | 15 | inverse_vol | thematic | 29 | 1 | -12.4% | 0.0% | -24.8% |
| MOMENTUM | 15 | inverse_vol | thematic | 30 | 1 | -17.6% | 0.0% | -26.7% |
| MOMENTUM | 15 | inverse_vol | thematic | 31 | 1 | -21.2% | 0.0% | -25.6% |
| MOMENTUM | 15 | inverse_vol | thematic | 32 | 1 | -25.6% | 0.0% | -27.3% |
| MOMENTUM | 15 | inverse_vol | thematic | 33 | 1 | -20.0% | 0.0% | -30.7% |
| MOMENTUM | 15 | inverse_vol | thematic | 34 | 1 | -16.4% | 0.0% | -32.5% |
| MOMENTUM | 15 | inverse_vol | thematic | 35 | 1 | -14.6% | 0.0% | -31.1% |
| MOMENTUM | 15 | inverse_vol | thematic | 36 | 1 | -9.4% | 0.0% | -31.1% |

## ETF singoli — ranking dei tempi di recupero del 50%
Una osservazione per ETF e data d'ingresso mensile; nessuna duplicazione per strategia, Top-N o peso. Le categorie leveraged/short, commodities, bond e monetary sono tenute separate.
| Gruppo | Episodi recuperati | ETF unici | Min mesi | Max mesi | Media mesi | Mediana mesi | Drawdown medio |
|---|---:|---:|---:|---:|---:|---:|---:|
| bonds | 18598 | 401 | 1.0 | 23.0 | 2.9 | 1.0 | -4.1% |
| commodities | 6383 | 105 | 1.0 | 27.0 | 2.8 | 2.0 | -15.2% |
| commodities_leveraged | 211 | 3 | 1.0 | 12.0 | 2.3 | 2.0 | -38.5% |
| factor | 5887 | 118 | 1.0 | 18.0 | 2.1 | 1.0 | -9.3% |
| geographic_china | 2178 | 40 | 1.0 | 21.0 | 2.8 | 1.0 | -14.9% |
| geographic_emerging_markets | 6744 | 99 | 1.0 | 23.0 | 2.3 | 1.0 | -10.3% |
| geographic_europe | 6205 | 98 | 1.0 | 18.0 | 1.9 | 1.0 | -8.7% |
| geographic_india | 556 | 14 | 1.0 | 9.0 | 3.5 | 3.0 | -13.7% |
| geographic_japan | 4513 | 69 | 1.0 | 24.0 | 1.9 | 1.0 | -7.8% |
| geographic_other | 13829 | 193 | 1.0 | 24.0 | 2.3 | 1.0 | -10.8% |
| geographic_usa | 6627 | 127 | 1.0 | 18.0 | 1.7 | 1.0 | -8.5% |
| global_equity | 42878 | 782 | 1.0 | 35.0 | 2.3 | 1.0 | -8.8% |
| leveraged_long | 376 | 4 | 1.0 | 9.0 | 2.9 | 2.0 | -20.3% |
| leveraged_short | 11147 | 234 | 1.0 | 32.0 | 3.1 | 2.0 | -28.9% |
| monetary | 238 | 7 | 1.0 | 14.0 | 3.5 | 3.0 | -3.6% |
| sector | 3998 | 57 | 1.0 | 17.0 | 2.4 | 1.0 | -12.8% |
| thematic_ai_robotics | 332 | 8 | 1.0 | 12.0 | 1.8 | 1.0 | -12.6% |
| thematic_biotech | 238 | 5 | 1.0 | 6.0 | 2.2 | 2.0 | -13.7% |
| thematic_clean_energy | 456 | 15 | 1.0 | 21.0 | 3.3 | 3.0 | -22.5% |
| thematic_cybersecurity | 410 | 8 | 1.0 | 11.0 | 2.3 | 2.0 | -14.2% |
| thematic_defence_aerospace | 170 | 15 | 1.0 | 4.0 | 1.3 | 1.0 | -8.2% |
| thematic_electric_mobility | 63 | 2 | 1.0 | 6.0 | 3.3 | 3.0 | -24.0% |
| thematic_other | 1140 | 26 | 1.0 | 23.0 | 2.1 | 1.0 | -12.9% |
| thematic_semiconductors | 260 | 8 | 1.0 | 6.0 | 1.5 | 1.0 | -14.9% |

## Tempi di decadimento — sintesi per gruppo
| Gruppo | Episodi decaduti | ETF unici | Min mesi dal minimo | Max mesi dal minimo | Media | Mediana | Media picco-decadimento |
|---|---:|---:|---:|---:|---:|---:|---:|
| bonds | 3570 | 268 | 2.0 | 35.0 | 19.0 | 19.0 | 4.1 |
| commodities | 2124 | 89 | 2.0 | 35.0 | 15.4 | 15.0 | 5.1 |
| commodities_leveraged | 89 | 3 | 4.0 | 34.0 | 14.4 | 12.0 | 3.7 |
| factor | 604 | 59 | 2.0 | 35.0 | 20.3 | 20.0 | 4.7 |
| geographic_china | 715 | 39 | 3.0 | 35.0 | 17.2 | 18.0 | 5.4 |
| geographic_emerging_markets | 1298 | 72 | 2.0 | 35.0 | 20.4 | 21.0 | 6.3 |
| geographic_europe | 598 | 49 | 2.0 | 35.0 | 23.8 | 27.0 | 6.7 |
| geographic_india | 46 | 6 | 2.0 | 30.0 | 23.4 | 29.0 | 8.8 |
| geographic_japan | 804 | 49 | 2.0 | 35.0 | 20.3 | 22.0 | 5.4 |
| geographic_other | 2417 | 143 | 2.0 | 35.0 | 19.7 | 20.0 | 5.4 |
| geographic_usa | 525 | 70 | 2.0 | 35.0 | 22.2 | 23.0 | 4.0 |
| global_equity | 7569 | 508 | 2.0 | 35.0 | 18.7 | 19.0 | 4.4 |
| leveraged_long | 62 | 4 | 4.0 | 35.0 | 22.0 | 23.0 | 5.7 |
| leveraged_short | 4265 | 184 | 2.0 | 35.0 | 15.4 | 15.0 | 3.8 |
| monetary | 46 | 3 | 4.0 | 35.0 | 22.3 | 24.0 | 2.5 |
| sector | 818 | 47 | 2.0 | 35.0 | 18.7 | 18.0 | 4.7 |
| thematic_ai_robotics | 64 | 8 | 3.0 | 28.0 | 15.6 | 15.0 | 3.3 |
| thematic_biotech | 50 | 5 | 4.0 | 34.0 | 15.9 | 11.0 | 4.6 |
| thematic_clean_energy | 246 | 14 | 2.0 | 32.0 | 16.0 | 16.0 | 3.8 |
| thematic_cybersecurity | 33 | 5 | 19.0 | 34.0 | 27.8 | 27.0 | 9.5 |
| thematic_defence_aerospace | 109 | 14 | 2.0 | 34.0 | 5.5 | 4.0 | 1.8 |
| thematic_electric_mobility | 36 | 2 | 18.0 | 18.0 | 18.0 | 18.0 | 5.5 |
| thematic_other | 280 | 20 | 3.0 | 34.0 | 18.0 | 17.0 | 3.7 |
| thematic_semiconductors | 69 | 8 | 7.0 | 34.0 | 17.5 | 15.0 | 4.1 |

Classifiche per singolo ETF: decay_asset_ticker_recovery_ranking.csv (tempi di recupero) e decay_asset_ticker_decay_ranking.csv (tempi di decadimento).

## Dopo il recupero del 50% — probabilità cumulative
Successo = ritorno al prezzo d'ingresso prima di restituire metà del recupero già effettuato. Insuccesso = restituzione di metà del recupero prima del ritorno al prezzo d'ingresso. Gli episodi senza follow-up sufficiente sono censurati.
| Mesi dal recupero 50% | Episodi eleggibili | Ritorno a pari prima | Restituzione 50% prima | Non risolti |
|---:|---:|---:|---:|---:|
| 1 | 129088 | 54.4% | 1.9% | 43.7% |
| 2 | 126828 | 65.2% | 4.2% | 30.6% |
| 3 | 126008 | 72.3% | 5.6% | 22.0% |
| 4 | 125217 | 76.9% | 6.4% | 16.7% |
| 5 | 124584 | 80.5% | 6.9% | 12.5% |
| 6 | 124061 | 83.4% | 7.2% | 9.4% |
| 7 | 123630 | 85.6% | 7.4% | 7.0% |
| 8 | 123332 | 87.3% | 7.5% | 5.2% |
| 9 | 123076 | 88.2% | 7.7% | 4.0% |
| 10 | 122849 | 89.0% | 7.8% | 3.2% |
| 11 | 122686 | 89.8% | 8.1% | 2.2% |
| 12 | 122556 | 90.1% | 8.1% | 1.8% |
| 13 | 122428 | 90.5% | 8.2% | 1.3% |
| 14 | 122315 | 90.8% | 8.2% | 1.0% |
| 15 | 122233 | 90.9% | 8.3% | 0.8% |
| 16 | 122150 | 91.1% | 8.3% | 0.6% |
| 17 | 122072 | 91.3% | 8.3% | 0.4% |
| 18 | 122004 | 91.3% | 8.3% | 0.3% |
| 19 | 121948 | 91.4% | 8.4% | 0.3% |
| 20 | 121885 | 91.4% | 8.4% | 0.2% |
| 21 | 121864 | 91.5% | 8.4% | 0.2% |
| 22 | 121839 | 91.5% | 8.4% | 0.1% |
| 23 | 121816 | 91.5% | 8.4% | 0.1% |
| 24 | 121789 | 91.5% | 8.4% | 0.1% |
| 25 | 121776 | 91.5% | 8.4% | 0.1% |
| 26 | 121761 | 91.5% | 8.4% | 0.1% |
| 27 | 121750 | 91.5% | 8.4% | 0.0% |
| 28 | 121739 | 91.6% | 8.4% | 0.0% |
| 29 | 121735 | 91.6% | 8.4% | 0.0% |
| 30 | 121727 | 91.6% | 8.4% | 0.0% |
| 31 | 121719 | 91.6% | 8.4% | 0.0% |
| 32 | 121716 | 91.6% | 8.4% | 0.0% |
| 33 | 121713 | 91.6% | 8.4% | 0.0% |
| 34 | 121709 | 91.6% | 8.4% | 0.0% |
| 35 | 121706 | 91.6% | 8.4% | 0.0% |
| 36 | 121706 | 91.6% | 8.4% | 0.0% |

## Stato episodi ETF singoli

| Gruppo | Stato | Episodi | ETF unici |
|---|---|---:|---:|
| bonds | decayed_50pct | 3570 | 268 |
| bonds | insufficient_followup | 3 | 3 |
| bonds | no_drawdown | 7190 | 429 |
| bonds | not_recovered_50pct_36m | 3493 | 166 |
| bonds | not_recovered_50pct_censored | 1063 | 198 |
| bonds | recovery_not_decayed_36m | 9023 | 239 |
| bonds | recovery_not_decayed_censored | 6005 | 391 |
| commodities | decayed_50pct | 2124 | 89 |
| commodities | no_drawdown | 1857 | 108 |
| commodities | not_recovered_50pct_36m | 2068 | 50 |
| commodities | not_recovered_50pct_censored | 944 | 107 |
| commodities | recovery_not_decayed_36m | 3460 | 73 |
| commodities | recovery_not_decayed_censored | 799 | 67 |
| commodities_leveraged | decayed_50pct | 89 | 3 |
| commodities_leveraged | no_drawdown | 24 | 3 |
| commodities_leveraged | not_recovered_50pct_36m | 232 | 3 |
| commodities_leveraged | not_recovered_50pct_censored | 56 | 3 |
| commodities_leveraged | recovery_not_decayed_36m | 108 | 3 |
| commodities_leveraged | recovery_not_decayed_censored | 14 | 3 |
| factor | decayed_50pct | 604 | 59 |
| factor | no_drawdown | 2911 | 118 |
| factor | not_recovered_50pct_36m | 146 | 27 |
| factor | not_recovered_50pct_censored | 134 | 51 |
| factor | recovery_not_decayed_36m | 3815 | 71 |
| factor | recovery_not_decayed_censored | 1468 | 117 |
| geographic_china | decayed_50pct | 715 | 39 |
| geographic_china | insufficient_followup | 1 | 1 |
| geographic_china | no_drawdown | 473 | 40 |
| geographic_china | not_recovered_50pct_36m | 264 | 21 |
| geographic_china | not_recovered_50pct_censored | 409 | 38 |
| geographic_china | recovery_not_decayed_36m | 1122 | 37 |
| geographic_china | recovery_not_decayed_censored | 341 | 35 |
| geographic_emerging_markets | decayed_50pct | 1298 | 72 |
| geographic_emerging_markets | no_drawdown | 2214 | 101 |
| geographic_emerging_markets | not_recovered_50pct_36m | 255 | 42 |
| geographic_emerging_markets | not_recovered_50pct_censored | 477 | 86 |
| geographic_emerging_markets | recovery_not_decayed_36m | 4097 | 76 |
| geographic_emerging_markets | recovery_not_decayed_censored | 1349 | 96 |
| geographic_europe | decayed_50pct | 598 | 49 |
| geographic_europe | no_drawdown | 2475 | 99 |
| geographic_europe | not_recovered_50pct_36m | 69 | 26 |
| geographic_europe | not_recovered_50pct_censored | 205 | 73 |
| geographic_europe | recovery_not_decayed_36m | 4169 | 70 |
| geographic_europe | recovery_not_decayed_censored | 1438 | 97 |
| geographic_india | decayed_50pct | 46 | 6 |
| geographic_india | insufficient_followup | 1 | 1 |
| geographic_india | no_drawdown | 122 | 15 |
| geographic_india | not_recovered_50pct_36m | 18 | 4 |
| geographic_india | not_recovered_50pct_censored | 7 | 1 |
| geographic_india | recovery_not_decayed_36m | 209 | 7 |
| geographic_india | recovery_not_decayed_censored | 301 | 14 |
| geographic_japan | decayed_50pct | 804 | 49 |
| geographic_japan | insufficient_followup | 2 | 2 |
| geographic_japan | no_drawdown | 1947 | 69 |
| geographic_japan | not_recovered_50pct_36m | 195 | 16 |
| geographic_japan | not_recovered_50pct_censored | 216 | 62 |
| geographic_japan | recovery_not_decayed_36m | 2699 | 56 |
| geographic_japan | recovery_not_decayed_censored | 1010 | 69 |
| geographic_other | decayed_50pct | 2417 | 143 |
| geographic_other | no_drawdown | 4906 | 197 |
| geographic_other | not_recovered_50pct_36m | 974 | 71 |
| geographic_other | not_recovered_50pct_censored | 662 | 152 |
| geographic_other | recovery_not_decayed_36m | 8541 | 153 |
| geographic_other | recovery_not_decayed_censored | 2871 | 188 |
| geographic_usa | decayed_50pct | 525 | 70 |
| geographic_usa | no_drawdown | 3317 | 129 |
| geographic_usa | not_recovered_50pct_36m | 37 | 8 |
| geographic_usa | not_recovered_50pct_censored | 401 | 116 |
| geographic_usa | recovery_not_decayed_36m | 3926 | 85 |
| geographic_usa | recovery_not_decayed_censored | 2176 | 125 |
| global_equity | decayed_50pct | 7569 | 508 |
| global_equity | insufficient_followup | 2 | 2 |
| global_equity | no_drawdown | 17173 | 807 |
| global_equity | not_recovered_50pct_36m | 4545 | 213 |
| global_equity | not_recovered_50pct_censored | 2793 | 574 |
| global_equity | recovery_not_decayed_36m | 23559 | 520 |
| global_equity | recovery_not_decayed_censored | 11750 | 737 |
| leveraged_long | decayed_50pct | 62 | 4 |
| leveraged_long | no_drawdown | 86 | 4 |
| leveraged_long | not_recovered_50pct_36m | 104 | 4 |
| leveraged_long | not_recovered_50pct_censored | 65 | 4 |
| leveraged_long | recovery_not_decayed_36m | 269 | 4 |
| leveraged_long | recovery_not_decayed_censored | 45 | 3 |
| leveraged_short | decayed_50pct | 4265 | 184 |
| leveraged_short | insufficient_followup | 3 | 3 |
| leveraged_short | no_drawdown | 2526 | 243 |
| leveraged_short | not_recovered_50pct_36m | 8114 | 158 |
| leveraged_short | not_recovered_50pct_censored | 3220 | 224 |
| leveraged_short | recovery_not_decayed_36m | 4832 | 154 |
| leveraged_short | recovery_not_decayed_censored | 2050 | 160 |
| monetary | decayed_50pct | 46 | 3 |
| monetary | no_drawdown | 425 | 14 |
| monetary | not_recovered_50pct_36m | 182 | 3 |
| monetary | recovery_not_decayed_36m | 130 | 4 |
| monetary | recovery_not_decayed_censored | 62 | 5 |
| sector | decayed_50pct | 818 | 47 |
| sector | insufficient_followup | 1 | 1 |
| sector | no_drawdown | 1314 | 57 |
| sector | not_recovered_50pct_36m | 409 | 26 |
| sector | not_recovered_50pct_censored | 208 | 36 |
| sector | recovery_not_decayed_36m | 2188 | 49 |
| sector | recovery_not_decayed_censored | 992 | 52 |
| thematic_ai_robotics | decayed_50pct | 64 | 8 |
| thematic_ai_robotics | no_drawdown | 82 | 8 |
| thematic_ai_robotics | not_recovered_50pct_36m | 5 | 1 |
| thematic_ai_robotics | not_recovered_50pct_censored | 35 | 8 |
| thematic_ai_robotics | recovery_not_decayed_36m | 135 | 4 |
| thematic_ai_robotics | recovery_not_decayed_censored | 133 | 7 |
| thematic_biotech | decayed_50pct | 50 | 5 |
| thematic_biotech | no_drawdown | 59 | 5 |
| thematic_biotech | not_recovered_50pct_36m | 11 | 2 |
| thematic_biotech | not_recovered_50pct_censored | 7 | 3 |
| thematic_biotech | recovery_not_decayed_36m | 75 | 4 |
| thematic_biotech | recovery_not_decayed_censored | 113 | 5 |
| thematic_clean_energy | decayed_50pct | 246 | 14 |
| thematic_clean_energy | insufficient_followup | 1 | 1 |
| thematic_clean_energy | no_drawdown | 203 | 16 |
| thematic_clean_energy | not_recovered_50pct_36m | 182 | 10 |
| thematic_clean_energy | not_recovered_50pct_censored | 167 | 16 |
| thematic_clean_energy | recovery_not_decayed_36m | 167 | 13 |
| thematic_clean_energy | recovery_not_decayed_censored | 43 | 3 |
| thematic_cybersecurity | decayed_50pct | 33 | 5 |
| thematic_cybersecurity | no_drawdown | 130 | 8 |
| thematic_cybersecurity | not_recovered_50pct_censored | 4 | 2 |
| thematic_cybersecurity | recovery_not_decayed_36m | 187 | 7 |
| thematic_cybersecurity | recovery_not_decayed_censored | 190 | 8 |
| thematic_defence_aerospace | decayed_50pct | 109 | 14 |
| thematic_defence_aerospace | no_drawdown | 117 | 15 |
| thematic_defence_aerospace | not_recovered_50pct_censored | 78 | 15 |
| thematic_defence_aerospace | recovery_not_decayed_36m | 12 | 3 |
| thematic_defence_aerospace | recovery_not_decayed_censored | 49 | 8 |
| thematic_electric_mobility | decayed_50pct | 36 | 2 |
| thematic_electric_mobility | no_drawdown | 19 | 2 |
| thematic_electric_mobility | not_recovered_50pct_36m | 29 | 2 |
| thematic_electric_mobility | not_recovered_50pct_censored | 32 | 3 |
| thematic_electric_mobility | recovery_not_decayed_36m | 27 | 2 |
| thematic_other | decayed_50pct | 280 | 20 |
| thematic_other | no_drawdown | 430 | 26 |
| thematic_other | not_recovered_50pct_36m | 17 | 2 |
| thematic_other | not_recovered_50pct_censored | 175 | 22 |
| thematic_other | recovery_not_decayed_36m | 516 | 18 |
| thematic_other | recovery_not_decayed_censored | 344 | 21 |
| thematic_semiconductors | decayed_50pct | 69 | 8 |
| thematic_semiconductors | no_drawdown | 106 | 9 |
| thematic_semiconductors | not_recovered_50pct_36m | 7 | 1 |
| thematic_semiconductors | not_recovered_50pct_censored | 55 | 9 |
| thematic_semiconductors | recovery_not_decayed_36m | 105 | 6 |
| thematic_semiconductors | recovery_not_decayed_censored | 86 | 6 |

Dettaglio ETF: decay_asset_events.csv; ranking per gruppo: decay_asset_recovery_ranking.csv; ranking ETF: decay_asset_ticker_recovery_ranking.csv e decay_asset_ticker_decay_ranking.csv; probabilità per gruppo: decay_post_recovery_probability_by_group.csv; copertura: coverage.csv.
