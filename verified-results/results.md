# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T17:01:04.331309+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52796497409
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** dc827809a8082cb52c5df4da7531e90ca3a7c4f9 (atomic ledger/results publication)
**Ledger generation:** 5964 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.436 | 104.525 | 97.126 | +6.87% | +0.03% | 1.72x | 5.7 | 2026-12-30T17:00:56.053992+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 2 | CC/USD | 0.09554 | 102.352 | 98.918 | +6.65% | +1.05% | 0.82x | 1.0 | 2026-12-30T17:00:56.053992+00:00 | Not calibrated | STRONG 80/100 | HIGH 62/100 | Watch | WATCH |
| 3 | ZEC/USD | 941.64 | 90.162 | 96.867 | +8.88% | -0.04% | 0.35x | 6.3 | 2026-12-30T17:00:56.053992+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | PENGU/USD | 0.00351 | 85.261 | 89.044 | +7.11% | +0.23% | 0.51x | 5.7 | 2026-12-30T17:00:56.053992+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | ENA/USD | 0.1228 | 84.794 | 71.010 | +5.14% | -0.24% | 3.16x | 8.2 | 2026-12-30T17:00:56.053992+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 6 | UNI/USD | 4.7655 | 80.130 | 90.474 | +5.59% | -0.32% | 0.13x | 7.3 | 2026-12-30T17:00:56.053992+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | ALGO/USD | 0.11846 | 77.875 | 81.316 | +4.24% | +0.38% | 0.47x | 6.7 | 2026-12-30T17:00:56.053992+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | LIGHTER/USD | 2.314 | 71.351 | 77.996 | +5.23% | -2.07% | 1.37x | 8.7 | 2026-12-30T17:00:56.053992+00:00 | Not calibrated | MODERATE 56/100 | HIGH 65/100 | Do nothing | WATCH |
| 9 | XBT/USD | 48590.4 | 70.714 | 63.260 | +1.18% | -0.12% | 1.81x | 0.0 | 2026-12-30T17:00:56.053992+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 10 | XPL/USD | 0.02507 | 69.002 | 69.197 | +5.96% | -0.20% | 1.08x | 8.0 | 2026-12-30T17:00:56.053992+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 11 | ETH/USD | 1566.8 | 66.773 | 68.916 | +1.99% | -0.15% | 0.86x | 0.1 | 2026-12-30T17:00:56.053992+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 12 | NIGHT/USD | 0.04201 | 64.942 | 74.394 | +2.94% | -0.10% | 0.10x | 2.4 | 2026-12-30T17:00:56.053992+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 98.918 | 0.09554 | +1.05% | 0.82x |
| 2 | NEAR/USD | 97.126 | 2.436 | +0.03% | 1.72x |
| 3 | ZEC/USD | 96.867 | 941.64 | -0.04% | 0.35x |
| 4 | UNI/USD | 90.474 | 4.7655 | -0.32% | 0.13x |
| 5 | PENGU/USD | 89.044 | 0.00351 | +0.23% | 0.51x |
| 6 | ALGO/USD | 81.316 | 0.11846 | +0.38% | 0.47x |
| 7 | LIGHTER/USD | 77.996 | 2.314 | -2.07% | 1.37x |
| 8 | NIGHT/USD | 74.394 | 0.04201 | -0.10% | 0.10x |
| 9 | ENA/USD | 71.010 | 0.1228 | -0.24% | 3.16x |
| 10 | XPL/USD | 69.197 | 0.02507 | -0.20% | 1.08x |
| 11 | ETH/USD | 68.916 | 1566.8 | -0.15% | 0.86x |
| 12 | XBT/USD | 63.260 | 48590.4 | -0.12% | 1.81x |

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

- Persisted scans: 5964; predictions: 57598; observations: 3601747.
- Matured sampled outcomes across 1/6/24/48h: 175759; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1171 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52796497409 · **Generation:** 5964 · **Legacy run:** 52796497409
**Main quote time:** 2026-12-30T17:01:04.331309+00:00 · **Legacy report time:** 2026-12-30T17:01:47.501535+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 2.436 | 104.52 | +0.03% | 1.72x | STRONG 85/100 | HIGH 55/100 | Watch |
| 2 | CC/USD | 0.09554 | 102.35 | +1.05% | 0.82x | STRONG 80/100 | HIGH 62/100 | Watch |
| 3 | ZEC/USD | 941.64 | 90.16 | -0.04% | 0.35x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 4 | PENGU/USD | 0.00351 | 85.26 | +0.23% | 0.51x | STRONG 73/100 | VERY_HIGH 70/100 | Watch |
| 5 | ENA/USD | 0.1228 | 84.79 | -0.24% | 3.16x | STRONG 72/100 | HIGH 61/100 | Watch |
| 6 | UNI/USD | 4.7655 | 80.13 | -0.32% | 0.13x | MODERATE 45/100 | VERY_HIGH 76/100 | Watch |
| 7 | ALGO/USD | 0.11846 | 77.88 | +0.38% | 0.47x | MODERATE 69/100 | VERY_HIGH 70/100 | Watch |
| 8 | LIGHTER/USD | 2.314 | 71.35 | -2.07% | 1.37x | MODERATE 56/100 | HIGH 65/100 | Do nothing |
| 9 | XBT/USD | 48590.4 | 70.71 | -0.12% | 1.81x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 10 | XPL/USD | 0.02507 | 69.00 | -0.20% | 1.08x | MODERATE 45/100 | VERY_HIGH 80/100 | Watch |
| 11 | ETH/USD | 1566.8 | 66.77 | -0.15% | 0.86x | WEAK 38/100 | HIGH 68/100 | Watch |
| 12 | NIGHT/USD | 0.04201 | 64.94 | -0.10% | 0.10x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
