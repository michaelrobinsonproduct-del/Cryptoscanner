# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T02:02:51.144326+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47732550790
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 1ccc116e80329db38befd592c25778876d875e47 (atomic ledger/results publication)
**Ledger generation:** 3326 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1460.86 | 72.768 | 67.462 | +2.11% | +1.14% | 0.96x | 4.6 | 2026-12-07T02:02:44.644352+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 2 | SOL/USD | 61.75 | 68.527 | 60.249 | +0.98% | +0.89% | 1.38x | 3.2 | 2026-12-07T02:02:44.644352+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 3 | LTC/USD | 35.39 | 68.157 | 66.505 | +2.05% | +0.46% | 0.94x | 5.7 | 2026-12-07T02:02:44.644352+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 4 | BNB/USD | 464.05 | 66.219 | 47.394 | +1.29% | +0.77% | 31.45x | 6.9 | 2026-12-07T02:02:44.644352+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 5 | PEPE/USD | 3.585e-06 | 65.820 | 65.975 | +2.17% | +0.63% | 0.67x | 8.4 | 2026-12-07T02:02:44.644352+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | XBT/USD | 47117.8 | 64.729 | 64.254 | +1.58% | +0.92% | 0.59x | 3.6 | 2026-12-07T02:02:44.644352+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | XRP/USD | 0.77981 | 62.148 | 61.062 | +1.38% | +0.90% | 0.66x | 7.2 | 2026-12-07T02:02:44.644352+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | XMR/USD | 300.27 | 59.041 | 56.293 | +0.68% | -0.07% | 1.31x | 7.0 | 2026-12-07T02:02:44.644352+00:00 | Not calibrated | MODERATE 50/100 | HIGH 61/100 | Watch | WATCH |
| 9 | LINK/USD | 7.64594 | 56.642 | 60.221 | +1.34% | +0.33% | 0.47x | 8.3 | 2026-12-07T02:02:44.644352+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0496082 | 56.335 | 59.399 | +1.25% | +0.56% | 0.41x | 8.6 | 2026-12-07T02:02:44.644352+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | SUI/USD | 0.5927 | 56.243 | 59.748 | +1.04% | +0.57% | 0.37x | 5.1 | 2026-12-07T02:02:44.644352+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XLM/USD | 0.119977 | 55.614 | 52.773 | +0.27% | +0.40% | 1.09x | 8.2 | 2026-12-07T02:02:44.644352+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 67.462 | 1460.86 | +1.14% | 0.96x |
| 2 | LTC/USD | 66.505 | 35.39 | +0.46% | 0.94x |
| 3 | PEPE/USD | 65.975 | 3.585e-06 | +0.63% | 0.67x |
| 4 | XBT/USD | 64.254 | 47117.8 | +0.92% | 0.59x |
| 5 | XRP/USD | 61.062 | 0.77981 | +0.90% | 0.66x |
| 6 | SOL/USD | 60.249 | 61.75 | +0.89% | 1.38x |
| 7 | LINK/USD | 60.221 | 7.64594 | +0.33% | 0.47x |
| 8 | SUI/USD | 59.748 | 0.5927 | +0.57% | 0.37x |
| 9 | XDG/USD | 59.399 | 0.0496082 | +0.56% | 0.41x |
| 10 | XMR/USD | 56.293 | 300.27 | -0.07% | 1.31x |
| 11 | XLM/USD | 52.773 | 0.119977 | +0.40% | 1.09x |
| 12 | BNB/USD | 47.394 | 464.05 | +0.77% | 31.45x |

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

- Persisted scans: 3326; predictions: 30836; observations: 2017272.
- Matured sampled outcomes across 1/6/24/48h: 87032; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 599 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47732550790 · **Generation:** 3326 · **Legacy run:** 47732550790
**Main quote time:** 2026-12-07T02:02:51.144326+00:00 · **Legacy report time:** 2026-12-07T02:03:31.649425+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD | 1460.86 | 72.77 | +1.14% | 0.96x | MODERATE 66/100 | HIGH 62/100 | Watch |
| 2 | SOL/USD ⭐ | 61.75 | 68.53 | +0.89% | 1.38x | STRONG 89/100 | HIGH 55/100 | Watch |
| 3 | LTC/USD | 35.39 | 68.16 | +0.46% | 0.94x | MODERATE 64/100 | HIGH 62/100 | Watch |
| 4 | BNB/USD | 464.05 | 66.22 | +0.77% | 31.45x | STRONG 88/100 | HIGH 55/100 | Watch |
| 5 | PEPE/USD | 3.585e-06 | 65.82 | +0.63% | 0.67x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 6 | XBT/USD | 47117.8 | 64.73 | +0.92% | 0.59x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 7 | XRP/USD | 0.77981 | 62.15 | +0.90% | 0.66x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 8 | XMR/USD | 300.27 | 59.04 | -0.07% | 1.31x | MODERATE 50/100 | HIGH 61/100 | Watch |
| 9 | LINK/USD | 7.64594 | 56.64 | +0.33% | 0.47x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 10 | XDG/USD | 0.0496082 | 56.34 | +0.56% | 0.41x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 11 | SUI/USD | 0.5927 | 56.24 | +0.57% | 0.37x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 12 | XLM/USD | 0.119977 | 55.61 | +0.40% | 1.09x | MODERATE 63/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD ⭐ | 61.44 | 58.64 | +0.89% | 1.38x | 54959 | STRONG 84/100 | HIGH 55/100 | Watch |
| 2 | TAO/USD | 155.8863 | 52.39 | +0.22% | 1.14x | 11195 | MODERATE 61/100 | HIGH 62/100 | Watch |

**Same-run overlap:** SOL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
