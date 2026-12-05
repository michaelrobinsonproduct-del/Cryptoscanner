# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T08:15:08.571853+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47497646760
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 861f6f6965db96a3a30a99443aaeecdb7a1f52ec (atomic ledger/results publication)
**Ledger generation:** 3102 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CRV/USD | 0.13471 | 95.869 | 73.602 | +4.50% | +1.45% | 12.45x | 11.9 | 2026-12-05T08:15:00.920293+00:00 | Not calibrated | STRONG 98/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | UNI/USD | 3.8392 | 90.759 | 74.558 | +3.24% | +0.24% | 3.82x | 6.2 | 2026-12-05T08:15:00.920293+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | BNB/USD | 443.4 | 79.006 | 76.061 | +3.19% | +0.07% | 1.26x | 2.5 | 2026-12-05T08:15:00.920293+00:00 | Not calibrated | MODERATE 65/100 | HIGH 55/100 | Watch | WATCH |
| 4 | CC/USD | 0.06914 | 78.966 | 85.141 | +7.11% | -0.29% | 0.53x | 4.3 | 2026-12-05T08:15:00.920293+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | XLM/USD | 0.10669 | 77.303 | 72.739 | +2.84% | +0.65% | 1.13x | 4.3 | 2026-12-05T08:15:00.920293+00:00 | Not calibrated | STRONG 74/100 | HIGH 62/100 | Watch | WATCH |
| 6 | LTC/USD | 34.14 | 76.243 | 63.940 | +1.49% | +0.47% | 1.99x | 2.9 | 2026-12-05T08:15:00.920293+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | SUI/USD | 0.5666 | 74.831 | 68.123 | +2.13% | +0.44% | 1.45x | 3.5 | 2026-12-05T08:15:00.920293+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 8 | ENA/USD | 0.0884 | 74.100 | 77.344 | +4.00% | +0.23% | 0.56x | 11.3 | 2026-12-05T08:15:00.920293+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | AVAX/USD | 5.487 | 73.260 | 59.225 | +0.99% | +0.18% | 2.31x | 5.5 | 2026-12-05T08:15:00.920293+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 10 | TRUMP/USD | 0.7374 | 73.098 | 75.337 | +6.99% | -0.01% | 0.78x | 16.2 | 2026-12-05T08:15:00.920293+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 11 | XRP/USD | 0.75003 | 70.928 | 68.660 | +2.00% | +0.52% | 0.97x | 0.7 | 2026-12-05T08:15:00.920293+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 12 | BILL/USD | 0.003458 | 69.960 | 68.970 | +8.74% | +0.41% | 0.90x | 17.4 | 2026-12-05T08:15:00.920293+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 73/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 85.141 | 0.06914 | -0.29% | 0.53x |
| 2 | ENA/USD | 77.344 | 0.0884 | +0.23% | 0.56x |
| 3 | BNB/USD | 76.061 | 443.4 | +0.07% | 1.26x |
| 4 | TRUMP/USD | 75.337 | 0.7374 | -0.01% | 0.78x |
| 5 | UNI/USD | 74.558 | 3.8392 | +0.24% | 3.82x |
| 6 | CRV/USD | 73.602 | 0.13471 | +1.45% | 12.45x |
| 7 | XLM/USD | 72.739 | 0.10669 | +0.65% | 1.13x |
| 8 | BILL/USD | 68.970 | 0.003458 | +0.41% | 0.90x |
| 9 | XRP/USD | 68.660 | 0.75003 | +0.52% | 0.97x |
| 10 | SUI/USD | 68.123 | 0.5666 | +0.44% | 1.45x |
| 11 | LTC/USD | 63.940 | 34.14 | +0.47% | 1.99x |
| 12 | AVAX/USD | 59.225 | 5.487 | +0.18% | 2.31x |

The baseline ordering is over this same confirmed WATCH pool, not an independent full-market baseline scan.
The separate legacy-inspired scanner publishes its own WATCH signals in a later, read-only GitHub artifact linked by this paper run ID.

**30%+ in 48h probability:** NOT CALIBRATED. The separate signal-confidence index (0–100) expresses current setup strength, NOT odds of a gain. Risk varies by spread, momentum and volume; every candidate remains speculative. The action is a research consideration, not an executed or authorized trade. A more substantial entry requires independently qualified held-out calibration.

## Learning and coverage

| Forward horizon | Evidence status | Verified matured / hits |
|---|---|---|
| 1h | PER HORIZON NOT INDEPENDENTLY VERIFIED | NOT VERIFIED |
| 6h | PER HORIZON NOT INDEPENDENTLY VERIFIED | NOT VERIFIED |
| 24h | PER HORIZON NOT INDEPENDENTLY VERIFIED | NOT VERIFIED |
| 48h | PER HORIZON NOT INDEPENDENTLY VERIFIED | NOT VERIFIED |

- Persisted scans: 3102; predictions: 28223; observations: 1881260.
- Matured sampled outcomes across 1/6/24/48h: 77940; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 414 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47497646760 · **Generation:** 3102 · **Legacy run:** 47497646760
**Main quote time:** 2026-12-05T08:15:08.571853+00:00 · **Legacy report time:** 2026-12-05T08:15:36.080074+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CRV/USD ⭐ | 0.13471 | 95.87 | +1.45% | 12.45x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | UNI/USD ⭐ | 3.8392 | 90.76 | +0.24% | 3.82x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | BNB/USD ⭐ | 443.4 | 79.01 | +0.07% | 1.26x | STRONG 75/100 | HIGH 55/100 | Watch |
| 4 | CC/USD | 0.06914 | 78.97 | -0.29% | 0.53x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 5 | XLM/USD ⭐ | 0.10669 | 77.30 | +0.65% | 1.13x | STRONG 84/100 | HIGH 62/100 | Watch |
| 6 | LTC/USD | 34.14 | 76.24 | +0.47% | 1.99x | STRONG 83/100 | HIGH 55/100 | Consider small entry |
| 7 | SUI/USD | 0.5666 | 74.83 | +0.44% | 1.45x | STRONG 82/100 | HIGH 55/100 | Watch |
| 8 | ENA/USD ⭐ | 0.0884 | 74.10 | +0.23% | 0.56x | STRONG 72/100 | VERY_HIGH 76/100 | Watch |
| 9 | AVAX/USD | 5.487 | 73.26 | +0.18% | 2.31x | STRONG 82/100 | HIGH 55/100 | Watch |
| 10 | TRUMP/USD | 0.7374 | 73.10 | -0.01% | 0.78x | WEAK 37/100 | VERY_HIGH 74/100 | Watch |
| 11 | XRP/USD | 0.75003 | 70.93 | +0.52% | 0.97x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 12 | BILL/USD | 0.003458 | 69.96 | +0.41% | 0.90x | MODERATE 60/100 | VERY_HIGH 73/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CRV/USD ⭐ | 0.13471 | 93.19 | +1.45% | 12.45x | 12676 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | UNI/USD ⭐ | 3.8423 | 90.19 | +0.24% | 3.82x | 26637 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ENA/USD ⭐ | 0.0884 | 86.76 | +0.57% | 1.01x | 10345 | STRONG 83/100 | HIGH 68/100 | Watch |
| 4 | BNB/USD ⭐ | 443.39 | 86.49 | +0.07% | 1.26x | 19521 | STRONG 78/100 | HIGH 55/100 | Watch |
| 5 | BAT/USD | 0.06116 | 82.05 | +0.21% | 4.96x | 3739 | STRONG 96/100 | HIGH 60/100 | Consider small entry |
| 6 | XLM/USD ⭐ | 0.10669 | 82.03 | +0.65% | 1.13x | 32468 | STRONG 86/100 | HIGH 62/100 | Watch |
| 7 | TON/USD | 0.728 | 79.43 | +0.83% | 1.23x | 6909 | MODERATE 65/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** CRV/USD, UNI/USD, BNB/USD, XLM/USD, ENA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
