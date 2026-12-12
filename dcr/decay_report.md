# DCR — recupero e decadimento assoluto degli ETF

Prezzi fino al 2026-11-30; universo ETF sorgente 2751 strumenti.
ETF con prezzi disponibili 2665; simboli in batch falliti/vuoti 0. Copertura per simbolo in coverage.csv.
## Metodo: solo prezzo adjusted del singolo ETF; nessun benchmark
ACWI è escluso dall'universo, dai download, dai filtri, dai confronti e dalle statistiche. Ogni episodio dipende soltanto dal percorso di prezzo dell'ETF osservato.
Il riferimento è il prezzo adjusted all'ingresso (wealth=1). Il recupero parte dal minimo successivo.
La conferma del recupero del 50% della perdita è il livello a metà tra ingresso e minimo: esempio 100 -> 40 -> 70. Il recupero parte da 40, 70 è solo la conferma.
Dopo il minimo si misura il massimo raggiunto. Il decadimento scatta quando restituisce il 50% del guadagno tra minimo e massimo: minimo 40, massimo 120, soglia 80.
Sono misurati separatamente minimo-conferma, minimo-massimo, massimo-decadimento e ingresso-decadimento. Stati senza conferma o senza decadimento sono censurati, non forzati.
Prezzi Yahoo auto_adjust=True: il TER non viene sottratto una seconda volta perché è già incorporato nel valore/prezzo dell'ETF. Dati mensili a fine mese.
Le coorti mensili dello stesso ETF si sovrappongono e non sono indipendenti. L'universo corrente comporta survivorship/selection bias; verificare coverage.csv.
## Universo per prodotto e categoria

| Prodotto | Categoria | Strumenti |
|---|---|---:|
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

## Tempi di recupero del 50% — singoli ETF
| Gruppo | Episodi recuperati | ETF unici | Min mesi | Max mesi | Media mesi | Mediana mesi | Drawdown medio |
|---|---:|---:|---:|---:|---:|---:|---:|
| bonds | 18599 | 401 | 1.0 | 23.0 | 2.9 | 1.0 | -4.1% |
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
| global_equity | 42807 | 781 | 1.0 | 35.0 | 2.3 | 1.0 | -8.8% |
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
| global_equity | 7542 | 507 | 2.0 | 35.0 | 18.7 | 19.0 | 4.4 |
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
| 1 | 129018 | 54.4% | 1.9% | 43.7% |
| 2 | 126758 | 65.2% | 4.2% | 30.6% |
| 3 | 125938 | 72.3% | 5.6% | 22.0% |
| 4 | 125147 | 76.9% | 6.4% | 16.7% |
| 5 | 124514 | 80.6% | 6.9% | 12.5% |
| 6 | 123990 | 83.4% | 7.2% | 9.4% |
| 7 | 123559 | 85.7% | 7.4% | 7.0% |
| 8 | 123263 | 87.3% | 7.5% | 5.2% |
| 9 | 123008 | 88.2% | 7.7% | 4.0% |
| 10 | 122782 | 89.0% | 7.8% | 3.2% |
| 11 | 122619 | 89.8% | 8.1% | 2.2% |
| 12 | 122489 | 90.1% | 8.1% | 1.8% |
| 13 | 122361 | 90.5% | 8.2% | 1.3% |
| 14 | 122248 | 90.8% | 8.2% | 1.0% |
| 15 | 122166 | 91.0% | 8.3% | 0.8% |
| 16 | 122083 | 91.1% | 8.3% | 0.6% |
| 17 | 122005 | 91.3% | 8.3% | 0.4% |
| 18 | 121937 | 91.3% | 8.3% | 0.3% |
| 19 | 121881 | 91.4% | 8.3% | 0.3% |
| 20 | 121818 | 91.4% | 8.4% | 0.2% |
| 21 | 121797 | 91.5% | 8.4% | 0.2% |
| 22 | 121772 | 91.5% | 8.4% | 0.1% |
| 23 | 121749 | 91.5% | 8.4% | 0.1% |
| 24 | 121722 | 91.5% | 8.4% | 0.1% |
| 25 | 121709 | 91.5% | 8.4% | 0.1% |
| 26 | 121694 | 91.6% | 8.4% | 0.1% |
| 27 | 121683 | 91.6% | 8.4% | 0.0% |
| 28 | 121672 | 91.6% | 8.4% | 0.0% |
| 29 | 121668 | 91.6% | 8.4% | 0.0% |
| 30 | 121660 | 91.6% | 8.4% | 0.0% |
| 31 | 121652 | 91.6% | 8.4% | 0.0% |
| 32 | 121649 | 91.6% | 8.4% | 0.0% |
| 33 | 121646 | 91.6% | 8.4% | 0.0% |
| 34 | 121642 | 91.6% | 8.4% | 0.0% |
| 35 | 121639 | 91.6% | 8.4% | 0.0% |
| 36 | 121639 | 91.6% | 8.4% | 0.0% |

## Stato episodi ETF singoli

| Gruppo | Stato | Episodi | ETF unici |
|---|---|---:|---:|
| bonds | decayed_50pct | 3570 | 268 |
| bonds | insufficient_followup | 3 | 3 |
| bonds | no_drawdown | 7190 | 429 |
| bonds | not_recovered_50pct_36m | 3492 | 166 |
| bonds | not_recovered_50pct_censored | 1063 | 198 |
| bonds | recovery_not_decayed_36m | 9024 | 239 |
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
| global_equity | decayed_50pct | 7542 | 507 |
| global_equity | insufficient_followup | 2 | 2 |
| global_equity | no_drawdown | 17154 | 806 |
| global_equity | not_recovered_50pct_36m | 4537 | 212 |
| global_equity | not_recovered_50pct_censored | 2793 | 574 |
| global_equity | recovery_not_decayed_36m | 23537 | 519 |
| global_equity | recovery_not_decayed_censored | 11728 | 736 |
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
