# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T12:18:29.538892+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49537533129
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 03f93531aa3acc357ecc647f581ab2b72648b674 (atomic ledger/results publication)
**Ledger generation:** 4242 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 622; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 604; valid market observations: 587; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.04503 | 98.801 | 75.540 | +6.38% | +1.65% | 6.48x | 24.5 | 2026-12-15T12:18:23.187504+00:00 | Not calibrated | STRONG 94/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | ENA/USD | 0.1047 | 89.842 | 70.011 | +5.23% | +0.97% | 5.48x | 19.1 | 2026-12-15T12:18:23.187504+00:00 | Not calibrated | STRONG 95/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | ALGO/USD | 0.09751 | 87.590 | 90.020 | +7.15% | -0.06% | 0.79x | 9.2 | 2026-12-15T12:18:23.187504+00:00 | Not calibrated | MODERATE 49/100 | HIGH 68/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.03632 | 84.983 | 84.482 | +5.55% | -0.08% | 1.09x | 8.3 | 2026-12-15T12:18:23.187504+00:00 | Not calibrated | MODERATE 52/100 | HIGH 68/100 | Watch | WATCH |
| 5 | SAPIEN/USD | 0.04224 | 81.901 | 67.230 | +9.94% | +0.86% | 2.04x | 18.9 | 2026-12-15T12:18:23.187504+00:00 | Not calibrated | STRONG 91/100 | HIGH 66/100 | Consider small entry | WATCH |
| 6 | TAO/USD | 147.6481 | 81.334 | 66.541 | +2.30% | +1.24% | 1.86x | 9.1 | 2026-12-15T12:18:23.187504+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | CC/USD | 0.07282 | 72.627 | 64.122 | +4.10% | +0.19% | 1.75x | 4.1 | 2026-12-15T12:18:23.187504+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |
| 8 | LINK/USD | 6.92504 | 71.678 | 55.021 | +0.51% | +0.33% | 3.58x | 3.5 | 2026-12-15T12:18:23.187504+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | MON/USD | 0.00765 | 66.189 | 70.934 | +5.23% | -0.13% | 0.59x | 13.1 | 2026-12-15T12:18:23.187504+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 10 | AAVE/USD | 86.79 | 63.344 | 46.024 | +0.27% | +0.46% | 5.68x | 5.8 | 2026-12-15T12:18:23.187504+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 11 | ETH/USD | 1389.73 | 58.740 | 58.086 | +0.45% | +0.33% | 0.90x | 0.1 | 2026-12-15T12:18:23.187504+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 12 | ADA/USD | 0.12047 | 58.740 | 60.608 | +2.35% | +0.55% | 0.54x | 4.8 | 2026-12-15T12:18:23.187504+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 90.020 | 0.09751 | -0.06% | 0.79x |
| 2 | NIGHT/USD | 84.482 | 0.03632 | -0.08% | 1.09x |
| 3 | STRK/USD | 75.540 | 0.04503 | +1.65% | 6.48x |
| 4 | MON/USD | 70.934 | 0.00765 | -0.13% | 0.59x |
| 5 | ENA/USD | 70.011 | 0.1047 | +0.97% | 5.48x |
| 6 | SAPIEN/USD | 67.230 | 0.04224 | +0.86% | 2.04x |
| 7 | TAO/USD | 66.541 | 147.6481 | +1.24% | 1.86x |
| 8 | CC/USD | 64.122 | 0.07282 | +0.19% | 1.75x |
| 9 | ADA/USD | 60.608 | 0.12047 | +0.55% | 0.54x |
| 10 | ETH/USD | 58.086 | 1389.73 | +0.33% | 0.90x |
| 11 | LINK/USD | 55.021 | 6.92504 | +0.33% | 3.58x |
| 12 | AAVE/USD | 46.024 | 86.79 | +0.46% | 5.68x |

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

- Persisted scans: 4242; predictions: 40816; observations: 2565845.
- Matured sampled outcomes across 1/6/24/48h: 121589; gap abstentions: 37171. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49537533129 · **Generation:** 4242 · **Legacy run:** 49537533129
**Main quote time:** 2026-12-15T12:18:29.538892+00:00 · **Legacy report time:** 2026-12-15T12:18:57.804235+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.04503 | 98.80 | +1.65% | 6.48x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | ENA/USD ⭐ | 0.1047 | 89.84 | +0.97% | 5.48x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | ALGO/USD | 0.09751 | 87.59 | -0.06% | 0.79x | MODERATE 49/100 | HIGH 68/100 | Watch |
| 4 | NIGHT/USD | 0.03632 | 84.98 | -0.08% | 1.09x | MODERATE 52/100 | HIGH 68/100 | Watch |
| 5 | SAPIEN/USD ⭐ | 0.04224 | 81.90 | +0.86% | 2.04x | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 6 | TAO/USD ⭐ | 147.6481 | 81.33 | +1.24% | 1.86x | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 7 | CC/USD ⭐ | 0.07282 | 72.63 | +0.19% | 1.75x | STRONG 81/100 | HIGH 55/100 | Watch |
| 8 | LINK/USD | 6.92504 | 71.68 | +0.33% | 3.58x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 9 | MON/USD | 0.00765 | 66.19 | -0.13% | 0.59x | WEAK 33/100 | VERY_HIGH 82/100 | Do nothing |
| 10 | AAVE/USD | 86.79 | 63.34 | +0.46% | 5.68x | STRONG 87/100 | HIGH 55/100 | Watch |
| 11 | ETH/USD | 1389.73 | 58.74 | +0.33% | 0.90x | MODERATE 59/100 | HIGH 62/100 | Watch |
| 12 | ADA/USD | 0.12047 | 58.74 | +0.55% | 0.54x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.04507 | 90.85 | +1.65% | 6.48x | 7573 | STRONG 95/100 | HIGH 67/100 | Consider small entry |
| 2 | CC/USD ⭐ | 0.07282 | 90.33 | +0.19% | 1.75x | 5796 | STRONG 90/100 | HIGH 55/100 | Watch |
| 3 | ENA/USD ⭐ | 0.1045 | 88.21 | +0.97% | 5.48x | 3982 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | SAPIEN/USD ⭐ | 0.04224 | 77.74 | +0.86% | 2.04x | 4511 | STRONG 99/100 | HIGH 66/100 | Consider small entry |
| 5 | TAO/USD ⭐ | 147.6481 | 71.71 | +1.24% | 1.86x | 12176 | STRONG 91/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** STRK/USD, ENA/USD, SAPIEN/USD, TAO/USD, CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
