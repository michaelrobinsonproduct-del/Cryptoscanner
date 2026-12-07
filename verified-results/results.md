# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T00:02:15.096562+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47719447516
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 5a81a96f0e5d729ae23cd9531909490967ea2382 (atomic ledger/results publication)
**Ledger generation:** 3314 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SENT/USD | 0.02142 | 78.140 | 71.823 | +8.43% | +0.38% | 1.44x | 8.0 | 2026-12-07T00:02:08.192829+00:00 | Not calibrated | STRONG 84/100 | HIGH 67/100 | Watch | WATCH |
| 2 | PEPE/USD | 3.519e-06 | 71.013 | 54.155 | +0.28% | +0.37% | 5.92x | 5.7 | 2026-12-07T00:02:08.192829+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | AKT/USD | 0.3965 | 62.886 | 59.681 | +4.95% | +0.35% | 1.14x | 12.6 | 2026-12-07T00:02:08.192829+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 4 | KAS/USD | 0.02617 | 55.368 | 34.547 | +0.31% | +1.16% | 2.82x | 15.3 | 2026-12-07T00:02:08.192829+00:00 | Not calibrated | STRONG 78/100 | HIGH 61/100 | Watch | WATCH |
| 5 | BILL/USD | 0.003537 | 43.344 | 29.191 | +0.88% | -0.17% | 3.07x | 16.9 | 2026-12-07T00:02:08.192829+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 6 | PEARL/USD | 1.3907 | 30.825 | 40.299 | +2.43% | -0.27% | 0.19x | 23.8 | 2026-12-07T00:02:08.192829+00:00 | Not calibrated | WEAK 10/100 | EXTREME 93/100 | Do nothing | WATCH |
| 7 | ICNT/USD | 0.2765 | 29.570 | 23.789 | +0.44% | +1.43% | 0.86x | 25.4 | 2026-12-07T00:02:08.192829+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 79/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SENT/USD | 71.823 | 0.02142 | +0.38% | 1.44x |
| 2 | AKT/USD | 59.681 | 0.3965 | +0.35% | 1.14x |
| 3 | PEPE/USD | 54.155 | 3.519e-06 | +0.37% | 5.92x |
| 4 | PEARL/USD | 40.299 | 1.3907 | -0.27% | 0.19x |
| 5 | KAS/USD | 34.547 | 0.02617 | +1.16% | 2.82x |
| 6 | BILL/USD | 29.191 | 0.003537 | -0.17% | 3.07x |
| 7 | ICNT/USD | 23.789 | 0.2765 | +1.43% | 0.86x |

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

- Persisted scans: 3314; predictions: 30724; observations: 2009976.
- Matured sampled outcomes across 1/6/24/48h: 86564; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 591 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 17; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47719447516 · **Generation:** 3314 · **Legacy run:** 47719447516
**Main quote time:** 2026-12-07T00:02:15.096562+00:00 · **Legacy report time:** 2026-12-07T00:02:47.844176+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SENT/USD | 0.02142 | 78.14 | +0.38% | 1.44x | STRONG 84/100 | HIGH 67/100 | Watch |
| 2 | PEPE/USD | 3.519e-06 | 71.01 | +0.37% | 5.92x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 3 | AKT/USD ⭐ | 0.3965 | 62.89 | +0.35% | 1.14x | STRONG 71/100 | VERY_HIGH 80/100 | Watch |
| 4 | KAS/USD | 0.02617 | 55.37 | +1.16% | 2.82x | STRONG 78/100 | HIGH 61/100 | Watch |
| 5 | BILL/USD | 0.003537 | 43.34 | -0.17% | 3.07x | MODERATE 47/100 | VERY_HIGH 79/100 | Watch |
| 6 | PEARL/USD | 1.3907 | 30.82 | -0.27% | 0.19x | WEAK 10/100 | EXTREME 93/100 | Do nothing |
| 7 | ICNT/USD | 0.2765 | 29.57 | +1.43% | 0.86x | WEAK 35/100 | VERY_HIGH 79/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | AKT/USD ⭐ | 0.3965 | 72.43 | +0.35% | 1.14x | 2970 | STRONG 76/100 | VERY_HIGH 80/100 | Watch |

**Same-run overlap:** AKT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
