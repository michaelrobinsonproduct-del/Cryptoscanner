# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T17:38:26.584892+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49604080740
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6babcfb442951b10b75803fa36e285aa7087005a (atomic ledger/results publication)
**Ledger generation:** 4274 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 594; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09895 | 107.626 | 95.959 | +8.74% | +0.01% | 2.16x | 8.1 | 2026-12-15T17:38:18.392661+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | PEARL/USD | 1.6181 | 85.481 | 74.954 | +11.26% | +0.77% | 1.67x | 13.0 | 2026-12-15T17:38:18.392661+00:00 | Not calibrated | STRONG 83/100 | HIGH 66/100 | Consider small entry | WATCH |
| 3 | LIGHTER/USD | 2.114 | 84.546 | 67.858 | +6.23% | +0.71% | 2.31x | 14.2 | 2026-12-15T17:38:18.392661+00:00 | Not calibrated | STRONG 92/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | CC/USD | 0.0728 | 70.743 | 65.394 | +4.07% | +1.01% | 1.03x | 4.1 | 2026-12-15T17:38:18.392661+00:00 | Not calibrated | STRONG 70/100 | HIGH 62/100 | Watch | WATCH |
| 5 | ZBCN/USD | 0.001381 | 65.787 | 60.880 | +6.23% | +0.15% | 1.42x | 29.0 | 2026-12-15T17:38:18.392661+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 6 | STRK/USD | 0.04374 | 65.203 | 59.282 | +3.33% | +2.33% | 0.43x | 20.6 | 2026-12-15T17:38:18.392661+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 7 | LINK/USD | 6.93471 | 59.116 | 57.996 | +0.65% | +0.04% | 1.09x | 3.1 | 2026-12-15T17:38:18.392661+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 8 | QNT/USD | 113.96 | 56.084 | 62.059 | +2.49% | +0.27% | 0.27x | 6.1 | 2026-12-15T17:38:18.392661+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | ETH/USD | 1387.31 | 55.096 | 56.861 | +0.27% | +0.12% | 0.76x | 0.1 | 2026-12-15T17:38:18.392661+00:00 | Not calibrated | MODERATE 48/100 | HIGH 62/100 | Watch | WATCH |
| 10 | ADA/USD | 0.120268 | 54.479 | 58.289 | +2.18% | +0.10% | 0.57x | 7.0 | 2026-12-15T17:38:18.392661+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | HYPE/USD | 61.37 | 49.914 | 58.544 | +0.74% | -0.07% | 0.17x | 3.3 | 2026-12-15T17:38:18.392661+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | INJ/USD | 4.693 | 45.382 | 49.504 | +1.51% | +0.13% | 0.52x | 4.3 | 2026-12-15T17:38:18.392661+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 95.959 | 0.09895 | +0.01% | 2.16x |
| 2 | PEARL/USD | 74.954 | 1.6181 | +0.77% | 1.67x |
| 3 | LIGHTER/USD | 67.858 | 2.114 | +0.71% | 2.31x |
| 4 | CC/USD | 65.394 | 0.0728 | +1.01% | 1.03x |
| 5 | QNT/USD | 62.059 | 113.96 | +0.27% | 0.27x |
| 6 | ZBCN/USD | 60.880 | 0.001381 | +0.15% | 1.42x |
| 7 | STRK/USD | 59.282 | 0.04374 | +2.33% | 0.43x |
| 8 | HYPE/USD | 58.544 | 61.37 | -0.07% | 0.17x |
| 9 | ADA/USD | 58.289 | 0.120268 | +0.10% | 0.57x |
| 10 | LINK/USD | 57.996 | 6.93471 | +0.04% | 1.09x |
| 11 | ETH/USD | 56.861 | 1387.31 | +0.12% | 0.76x |
| 12 | INJ/USD | 49.504 | 4.693 | +0.13% | 0.52x |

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

- Persisted scans: 4274; predictions: 41200; observations: 2584777.
- Matured sampled outcomes across 1/6/24/48h: 122045; gap abstentions: 38015. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49604080740 · **Generation:** 4274 · **Legacy run:** 49604080740
**Main quote time:** 2026-12-15T17:38:26.584892+00:00 · **Legacy report time:** 2026-12-15T17:38:51.162848+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.09895 | 107.63 | +0.01% | 2.16x | STRONG 95/100 | HIGH 55/100 | Watch |
| 2 | PEARL/USD ⭐ | 1.6181 | 85.48 | +0.77% | 1.67x | STRONG 93/100 | HIGH 66/100 | Consider small entry |
| 3 | LIGHTER/USD ⭐ | 2.114 | 84.55 | +0.71% | 2.31x | STRONG 100/100 | VERY_HIGH 73/100 | Watch |
| 4 | CC/USD ⭐ | 0.0728 | 70.74 | +1.01% | 1.03x | STRONG 80/100 | HIGH 62/100 | Watch |
| 5 | ZBCN/USD ⭐ | 0.001381 | 65.79 | +0.15% | 1.42x | MODERATE 68/100 | VERY_HIGH 72/100 | Watch |
| 6 | STRK/USD | 0.04374 | 65.20 | +2.33% | 0.43x | MODERATE 53/100 | VERY_HIGH 82/100 | Watch |
| 7 | LINK/USD | 6.93471 | 59.12 | +0.04% | 1.09x | MODERATE 55/100 | HIGH 62/100 | Watch |
| 8 | QNT/USD | 113.96 | 56.08 | +0.27% | 0.27x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 9 | ETH/USD | 1387.31 | 55.10 | +0.12% | 0.76x | MODERATE 48/100 | HIGH 62/100 | Watch |
| 10 | ADA/USD | 0.120268 | 54.48 | +0.10% | 0.57x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 11 | HYPE/USD | 61.37 | 49.91 | -0.07% | 0.17x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | INJ/USD | 4.693 | 45.38 | +0.13% | 0.52x | WEAK 43/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.07281 | 85.27 | +1.01% | 1.03x | 7304 | STRONG 88/100 | HIGH 62/100 | Watch |
| 2 | USELESS/USD | 0.08505 | 81.96 | +0.29% | 6.10x | 3337 | STRONG 86/100 | VERY_HIGH 72/100 | Watch |
| 3 | PEARL/USD ⭐ | 1.6205 | 78.86 | +0.77% | 1.67x | 7510 | STRONG 89/100 | HIGH 66/100 | Consider small entry |
| 4 | ZBCN/USD ⭐ | 0.001381 | 73.17 | +0.15% | 1.42x | 4106 | MODERATE 67/100 | VERY_HIGH 72/100 | Watch |
| 5 | LIGHTER/USD ⭐ | 2.114 | 71.50 | +0.71% | 2.31x | 1838 | STRONG 96/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** PEARL/USD, LIGHTER/USD, CC/USD, ZBCN/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
