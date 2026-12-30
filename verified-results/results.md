# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T00:03:40.125725+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52641604541
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** fd371496f47e51ff353ade7352369a25145a49fe (atomic ledger/results publication)
**Ledger generation:** 5869 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 20.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 35.754 | 67.867 | 52.347 | +0.28% | +0.10% | 3.02x | 9.2 | 2026-12-30T00:03:34.463249+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ZEC/USD | 867.14 | 58.039 | 55.767 | +0.27% | +0.21% | 1.12x | 2.2 | 2026-12-30T00:03:34.463249+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.11443 | 52.049 | 55.936 | +0.70% | +0.51% | 0.35x | 7.9 | 2026-12-30T00:03:34.463249+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | HYPE/USD | 64.95 | 50.435 | 55.297 | +0.26% | +0.22% | 0.41x | 3.1 | 2026-12-30T00:03:34.463249+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | NEAR/USD | 2.2874 | 47.904 | 55.678 | +0.35% | -0.21% | 0.33x | 3.5 | 2026-12-30T00:03:34.463249+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | CC/USD | 0.08994 | 47.744 | 49.097 | +0.40% | +0.67% | 0.53x | 4.4 | 2026-12-30T00:03:34.463249+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | STRK/USD | 0.05906 | 44.452 | 39.114 | +0.65% | +0.27% | 1.40x | 22.0 | 2026-12-30T00:03:34.463249+00:00 | Not calibrated | MODERATE 57/100 | HIGH 67/100 | Watch | WATCH |
| 8 | PONS/USD | 0.1211 | 43.176 | 43.604 | +2.98% | +0.58% | 0.67x | 16.5 | 2026-12-30T00:03:34.463249+00:00 | Not calibrated | MODERATE 47/100 | EXTREME 88/100 | Do nothing | WATCH |
| 9 | RIVER/USD | 1.6506 | 42.230 | 31.429 | +0.41% | +0.05% | 2.05x | 9.7 | 2026-12-30T00:03:34.463249+00:00 | Not calibrated | MODERATE 66/100 | HIGH 60/100 | Watch | WATCH |
| 10 | DOT/USD | 0.5203 | 34.153 | 39.162 | +0.39% | +0.00% | 0.50x | 1.9 | 2026-12-30T00:03:34.463249+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | FET/USD | 0.0726 | 23.728 | 20.539 | +0.41% | +0.14% | 1.25x | 27.5 | 2026-12-30T00:03:34.463249+00:00 | Not calibrated | WEAK 27/100 | EXTREME 86/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 55.936 | 0.11443 | +0.51% | 0.35x |
| 2 | ZEC/USD | 55.767 | 867.14 | +0.21% | 1.12x |
| 3 | NEAR/USD | 55.678 | 2.2874 | -0.21% | 0.33x |
| 4 | HYPE/USD | 55.297 | 64.95 | +0.22% | 0.41x |
| 5 | VVV/USD | 52.347 | 35.754 | +0.10% | 3.02x |
| 6 | CC/USD | 49.097 | 0.08994 | +0.67% | 0.53x |
| 7 | PONS/USD | 43.604 | 0.1211 | +0.58% | 0.67x |
| 8 | DOT/USD | 39.162 | 0.5203 | +0.00% | 0.50x |
| 9 | STRK/USD | 39.114 | 0.05906 | +0.27% | 1.40x |
| 10 | RIVER/USD | 31.429 | 1.6506 | +0.05% | 2.05x |
| 11 | FET/USD | 20.539 | 0.0726 | +0.14% | 1.25x |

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

- Persisted scans: 5869; predictions: 56466; observations: 3544337.
- Matured sampled outcomes across 1/6/24/48h: 172067; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1154 (sampled only; not a success-rate estimate).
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

**Writer:** 52641604541 · **Generation:** 5869 · **Legacy run:** 52641604541
**Main quote time:** 2026-12-30T00:03:40.125725+00:00 · **Legacy report time:** 2026-12-30T00:04:17.460715+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 35.754 | 67.87 | +0.10% | 3.02x | STRONG 79/100 | HIGH 55/100 | Watch |
| 2 | ZEC/USD ⭐ | 867.14 | 58.04 | +0.21% | 1.12x | STRONG 74/100 | HIGH 62/100 | Watch |
| 3 | ALGO/USD | 0.11443 | 52.05 | +0.51% | 0.35x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 4 | HYPE/USD | 64.95 | 50.44 | +0.22% | 0.41x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 5 | NEAR/USD | 2.2874 | 47.90 | -0.21% | 0.33x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | CC/USD | 0.08994 | 47.74 | +0.67% | 0.53x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 7 | STRK/USD ⭐ | 0.05906 | 44.45 | +0.27% | 1.40x | MODERATE 67/100 | HIGH 67/100 | Watch |
| 8 | PONS/USD | 0.1211 | 43.18 | +0.58% | 0.67x | MODERATE 47/100 | EXTREME 88/100 | Do nothing |
| 9 | RIVER/USD | 1.6506 | 42.23 | +0.05% | 2.05x | MODERATE 66/100 | HIGH 60/100 | Watch |
| 10 | DOT/USD | 0.5203 | 34.15 | +0.00% | 0.50x | WEAK 37/100 | VERY_HIGH 70/100 | Watch |
| 11 | FET/USD | 0.0726 | 23.73 | +0.14% | 1.25x | WEAK 27/100 | EXTREME 86/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD | 59.41 | 52.76 | +0.05% | 1.44x | 26991 | MODERATE 61/100 | HIGH 55/100 | Watch |
| 2 | STRK/USD ⭐ | 0.0593 | 46.48 | +0.27% | 1.40x | 10080 | MODERATE 68/100 | HIGH 67/100 | Watch |
| 3 | ZEC/USD ⭐ | 869.17 | 44.62 | +0.21% | 1.12x | 47932 | MODERATE 67/100 | HIGH 62/100 | Watch |

**Same-run overlap:** ZEC/USD, STRK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
