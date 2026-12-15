# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T13:58:21.597449+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49556286306
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 413dbeb8cf695cd9acb1ef7415b9ca0ec4e2eb09 (atomic ledger/results publication)
**Ledger generation:** 4252 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 622; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 604; valid market observations: 590; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09826 | 95.964 | 94.307 | +7.98% | -0.17% | 1.25x | 10.2 | 2026-12-15T13:58:15.684114+00:00 | Not calibrated | MODERATE 53/100 | HIGH 67/100 | Watch | WATCH |
| 2 | CC/USD | 0.07445 | 93.855 | 80.566 | +6.43% | +1.87% | 1.39x | 5.4 | 2026-12-15T13:58:15.684114+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Watch | WATCH |
| 3 | PONS/USD | 0.1469 | 84.941 | 72.581 | +9.55% | +2.57% | 0.95x | 6.8 | 2026-12-15T13:58:15.684114+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.03601 | 83.107 | 80.911 | +4.65% | -0.31% | 1.37x | 2.8 | 2026-12-15T13:58:15.684114+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XRP/USD | 0.75553 | 80.913 | 64.466 | +1.36% | +0.29% | 3.43x | 0.1 | 2026-12-15T13:58:15.684114+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | ADA/USD | 0.122396 | 78.655 | 72.493 | +3.99% | +0.23% | 1.50x | 6.0 | 2026-12-15T13:58:15.684114+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 7 | MON/USD | 0.0076 | 71.823 | 66.037 | +4.54% | -1.17% | 2.16x | 13.2 | 2026-12-15T13:58:15.684114+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 71/100 | Watch | WATCH |
| 8 | PEARL/USD | 1.5385 | 71.614 | 75.254 | +5.79% | +0.32% | 0.47x | 2.6 | 2026-12-15T13:58:15.684114+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 9 | QNT/USD | 115.29 | 67.939 | 69.841 | +3.69% | +0.15% | 0.74x | 5.2 | 2026-12-15T13:58:15.684114+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | INJ/USD | 4.824 | 65.489 | 69.776 | +4.35% | -0.25% | 0.70x | 6.2 | 2026-12-15T13:58:15.684114+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | HYPE/USD | 61.93 | 60.834 | 65.798 | +1.66% | -0.08% | 0.54x | 1.6 | 2026-12-15T13:58:15.684114+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | ETH/USD | 1397.61 | 59.992 | 62.073 | +1.02% | +0.38% | 0.60x | 0.1 | 2026-12-15T13:58:15.684114+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 94.307 | 0.09826 | -0.17% | 1.25x |
| 2 | NIGHT/USD | 80.911 | 0.03601 | -0.31% | 1.37x |
| 3 | CC/USD | 80.566 | 0.07445 | +1.87% | 1.39x |
| 4 | PEARL/USD | 75.254 | 1.5385 | +0.32% | 0.47x |
| 5 | PONS/USD | 72.581 | 0.1469 | +2.57% | 0.95x |
| 6 | ADA/USD | 72.493 | 0.122396 | +0.23% | 1.50x |
| 7 | QNT/USD | 69.841 | 115.29 | +0.15% | 0.74x |
| 8 | INJ/USD | 69.776 | 4.824 | -0.25% | 0.70x |
| 9 | MON/USD | 66.037 | 0.0076 | -1.17% | 2.16x |
| 10 | HYPE/USD | 65.798 | 61.93 | -0.08% | 0.54x |
| 11 | XRP/USD | 64.466 | 0.75553 | +0.29% | 3.43x |
| 12 | ETH/USD | 62.073 | 1397.61 | +0.38% | 0.60x |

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

- Persisted scans: 4252; predictions: 40936; observations: 2571728.
- Matured sampled outcomes across 1/6/24/48h: 121709; gap abstentions: 37482. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49556286306 · **Generation:** 4252 · **Legacy run:** 49556286306
**Main quote time:** 2026-12-15T13:58:21.597449+00:00 · **Legacy report time:** 2026-12-15T13:58:44.230683+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.09826 | 95.96 | -0.17% | 1.25x | MODERATE 53/100 | HIGH 67/100 | Watch |
| 2 | CC/USD ⭐ | 0.07445 | 93.86 | +1.87% | 1.39x | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | PONS/USD | 0.1469 | 84.94 | +2.57% | 0.95x | STRONG 72/100 | VERY_HIGH 74/100 | Watch |
| 4 | NIGHT/USD | 0.03601 | 83.11 | -0.31% | 1.37x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 5 | XRP/USD | 0.75553 | 80.91 | +0.29% | 3.43x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 6 | ADA/USD ⭐ | 0.122396 | 78.65 | +0.23% | 1.50x | STRONG 94/100 | HIGH 55/100 | Watch |
| 7 | MON/USD | 0.0076 | 71.82 | -1.17% | 2.16x | MODERATE 61/100 | VERY_HIGH 71/100 | Watch |
| 8 | PEARL/USD | 1.5385 | 71.61 | +0.32% | 0.47x | MODERATE 66/100 | VERY_HIGH 75/100 | Watch |
| 9 | QNT/USD | 115.29 | 67.94 | +0.15% | 0.74x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 10 | INJ/USD | 4.824 | 65.49 | -0.25% | 0.70x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 11 | HYPE/USD | 61.93 | 60.83 | -0.08% | 0.54x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 12 | ETH/USD | 1397.61 | 59.99 | +0.38% | 0.60x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ADA/USD ⭐ | 0.122396 | 86.82 | +0.23% | 1.50x | 7720 | STRONG 98/100 | HIGH 55/100 | Watch |
| 2 | CC/USD ⭐ | 0.07448 | 82.14 | +1.87% | 1.39x | 6353 | STRONG 96/100 | HIGH 55/100 | Watch |

**Same-run overlap:** CC/USD, ADA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
