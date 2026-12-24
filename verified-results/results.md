# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T21:35:16.326378+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51670268845
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 81a7f8da40cfcf978edd379308085296a894ba1a (atomic ledger/results publication)
**Ledger generation:** 5313 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 756.03 | 95.260 | 94.999 | +6.22% | -0.04% | 1.04x | 7.1 | 2026-12-24T21:35:09.306898+00:00 | Not calibrated | MODERATE 58/100 | HIGH 68/100 | Watch | WATCH |
| 2 | HYPE/USD | 69.07 | 79.555 | 63.934 | +1.38% | +0.23% | 2.45x | 1.4 | 2026-12-24T21:35:09.306898+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XBT/USD | 48462 | 76.157 | 76.694 | +3.10% | +0.01% | 0.94x | 0.0 | 2026-12-24T21:35:09.306898+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 4 | XRP/USD | 0.79919 | 75.747 | 77.092 | +3.22% | +0.23% | 0.75x | 0.9 | 2026-12-24T21:35:09.306898+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 5 | PUMP/USD | 0.003008 | 75.516 | 82.204 | +7.74% | -0.23% | 0.45x | 10.0 | 2026-12-24T21:35:09.306898+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | MON/USD | 0.00879 | 70.029 | 65.015 | +5.14% | -0.68% | 1.84x | 11.4 | 2026-12-24T21:35:09.306898+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 7 | VVV/USD | 33.361 | 66.518 | 68.423 | +2.97% | -0.19% | 0.90x | 10.2 | 2026-12-24T21:35:09.306898+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 8 | SOL/USD | 60.26 | 65.353 | 66.356 | +1.86% | +0.20% | 0.80x | 3.3 | 2026-12-24T21:35:09.306898+00:00 | Not calibrated | MODERATE 53/100 | HIGH 62/100 | Watch | WATCH |
| 9 | GBP/USD | 1.27886 | 61.802 | 57.146 | +0.32% | +0.00% | 1.46x | 0.2 | 2026-12-24T21:35:09.306898+00:00 | Not calibrated | MODERATE 66/100 | HIGH 55/100 | Watch | WATCH |
| 10 | TRX/USD | 0.286083 | 59.910 | 44.599 | +0.62% | +0.06% | 2.61x | 1.4 | 2026-12-24T21:35:09.306898+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 11 | ETH/USD | 1545.48 | 58.972 | 64.578 | +1.37% | +0.10% | 0.39x | 0.1 | 2026-12-24T21:35:09.306898+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | CC/USD | 0.08166 | 58.084 | 58.127 | +3.37% | +0.29% | 0.85x | 1.2 | 2026-12-24T21:35:09.306898+00:00 | Not calibrated | MODERATE 59/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 94.999 | 756.03 | -0.04% | 1.04x |
| 2 | PUMP/USD | 82.204 | 0.003008 | -0.23% | 0.45x |
| 3 | XRP/USD | 77.092 | 0.79919 | +0.23% | 0.75x |
| 4 | XBT/USD | 76.694 | 48462 | +0.01% | 0.94x |
| 5 | VVV/USD | 68.423 | 33.361 | -0.19% | 0.90x |
| 6 | SOL/USD | 66.356 | 60.26 | +0.20% | 0.80x |
| 7 | MON/USD | 65.015 | 0.00879 | -0.68% | 1.84x |
| 8 | ETH/USD | 64.578 | 1545.48 | +0.10% | 0.39x |
| 9 | HYPE/USD | 63.934 | 69.07 | +0.23% | 2.45x |
| 10 | CC/USD | 58.127 | 0.08166 | +0.29% | 0.85x |
| 11 | GBP/USD | 57.146 | 1.27886 | +0.00% | 1.46x |
| 12 | TRX/USD | 44.599 | 0.286083 | +0.06% | 2.61x |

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

- Persisted scans: 5313; predictions: 51498; observations: 3208551.
- Matured sampled outcomes across 1/6/24/48h: 152730; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1130 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51670268845 · **Generation:** 5313 · **Legacy run:** 51670268845
**Main quote time:** 2026-12-24T21:35:16.326378+00:00 · **Legacy report time:** 2026-12-24T21:35:36.460904+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 756.03 | 95.26 | -0.04% | 1.04x | MODERATE 58/100 | HIGH 68/100 | Watch |
| 2 | HYPE/USD ⭐ | 69.07 | 79.55 | +0.23% | 2.45x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XBT/USD | 48462 | 76.16 | +0.01% | 0.94x | MODERATE 58/100 | HIGH 62/100 | Watch |
| 4 | XRP/USD | 0.79919 | 75.75 | +0.23% | 0.75x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 5 | PUMP/USD | 0.003008 | 75.52 | -0.23% | 0.45x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 6 | MON/USD | 0.00879 | 70.03 | -0.68% | 1.84x | MODERATE 50/100 | VERY_HIGH 72/100 | Watch |
| 7 | VVV/USD | 33.361 | 66.52 | -0.19% | 0.90x | WEAK 33/100 | VERY_HIGH 74/100 | Do nothing |
| 8 | SOL/USD | 60.26 | 65.35 | +0.20% | 0.80x | MODERATE 53/100 | HIGH 62/100 | Watch |
| 9 | GBP/USD | 1.27886 | 61.80 | +0.00% | 1.46x | MODERATE 66/100 | HIGH 55/100 | Watch |
| 10 | TRX/USD | 0.286083 | 59.91 | +0.06% | 2.61x | STRONG 75/100 | HIGH 55/100 | Watch |
| 11 | ETH/USD | 1545.48 | 58.97 | +0.10% | 0.39x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 12 | CC/USD | 0.08166 | 58.08 | +0.29% | 0.85x | MODERATE 59/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 69.07 | 72.14 | +0.23% | 2.45x | 11893 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** HYPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
