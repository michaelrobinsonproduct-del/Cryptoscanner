# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T13:43:47.394532+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47832957194
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 0967bd1cac959b9bca483f1b24d22d52ddfe37bd (atomic ledger/results publication)
**Ledger generation:** 3395 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEPE/USD | 3.617e-06 | 86.855 | 73.784 | +3.08% | -0.39% | 4.81x | 5.5 | 2026-12-07T13:43:40.641137+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XMR/USD | 314.3 | 84.349 | 88.587 | +5.39% | +0.04% | 0.55x | 8.3 | 2026-12-07T13:43:40.641137+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | XLM/USD | 0.123473 | 74.996 | 71.298 | +3.19% | +0.49% | 1.12x | 3.1 | 2026-12-07T13:43:40.641137+00:00 | Not calibrated | STRONG 72/100 | HIGH 62/100 | Watch | WATCH |
| 4 | XRP/USD | 0.78686 | 69.686 | 70.690 | +2.30% | -0.21% | 1.00x | 0.8 | 2026-12-07T13:43:40.641137+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |
| 5 | HBAR/USD | 0.05008 | 67.714 | 50.199 | +0.40% | +0.50% | 7.95x | 6.0 | 2026-12-07T13:43:40.641137+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 6 | ETH/USD | 1456.97 | 64.215 | 67.819 | +1.84% | -0.26% | 0.77x | 0.1 | 2026-12-07T13:43:40.641137+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 7 | XBT/USD | 46700.1 | 59.289 | 59.732 | +0.68% | -0.08% | 0.99x | 0.0 | 2026-12-07T13:43:40.641137+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 8 | TRX/USD | 0.265484 | 59.125 | 57.913 | +0.63% | +0.04% | 1.10x | 2.2 | 2026-12-07T13:43:40.641137+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 9 | DCR/USD | 9.526 | 54.518 | 37.357 | +1.37% | +0.43% | 3.08x | 6.3 | 2026-12-07T13:43:40.641137+00:00 | Not calibrated | STRONG 82/100 | HIGH 67/100 | Watch | WATCH |
| 10 | ADA/USD | 0.129513 | 51.075 | 55.490 | +0.48% | -0.47% | 0.79x | 5.8 | 2026-12-07T13:43:40.641137+00:00 | Not calibrated | WEAK 31/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | BILL/USD | 0.003669 | 48.745 | 48.350 | +3.41% | +0.80% | 0.64x | 13.6 | 2026-12-07T13:43:40.641137+00:00 | Not calibrated | MODERATE 49/100 | EXTREME 88/100 | Do nothing | WATCH |
| 12 | BCH/USD | 184.04 | 46.974 | 51.233 | +2.02% | -0.58% | 0.86x | 6.0 | 2026-12-07T13:43:40.641137+00:00 | Not calibrated | WEAK 28/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 88.587 | 314.3 | +0.04% | 0.55x |
| 2 | PEPE/USD | 73.784 | 3.617e-06 | -0.39% | 4.81x |
| 3 | XLM/USD | 71.298 | 0.123473 | +0.49% | 1.12x |
| 4 | XRP/USD | 70.690 | 0.78686 | -0.21% | 1.00x |
| 5 | ETH/USD | 67.819 | 1456.97 | -0.26% | 0.77x |
| 6 | XBT/USD | 59.732 | 46700.1 | -0.08% | 0.99x |
| 7 | TRX/USD | 57.913 | 0.265484 | +0.04% | 1.10x |
| 8 | ADA/USD | 55.490 | 0.129513 | -0.47% | 0.79x |
| 9 | BCH/USD | 51.233 | 184.04 | -0.58% | 0.86x |
| 10 | HBAR/USD | 50.199 | 0.05008 | +0.50% | 7.95x |
| 11 | BILL/USD | 48.350 | 0.003669 | +0.80% | 0.64x |
| 12 | DCR/USD | 37.357 | 9.526 | +0.43% | 3.08x |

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

- Persisted scans: 3395; predictions: 31664; observations: 2059224.
- Matured sampled outcomes across 1/6/24/48h: 90063; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 615 (sampled only; not a success-rate estimate).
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

**Writer:** 47832957194 · **Generation:** 3395 · **Legacy run:** 47832957194
**Main quote time:** 2026-12-07T13:43:47.394532+00:00 · **Legacy report time:** 2026-12-07T13:44:29.028556+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD | 3.617e-06 | 86.85 | -0.39% | 4.81x | STRONG 73/100 | HIGH 61/100 | Watch |
| 2 | XMR/USD | 314.3 | 84.35 | +0.04% | 0.55x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 3 | XLM/USD ⭐ | 0.123473 | 75.00 | +0.49% | 1.12x | STRONG 82/100 | HIGH 62/100 | Watch |
| 4 | XRP/USD | 0.78686 | 69.69 | -0.21% | 1.00x | MODERATE 45/100 | HIGH 68/100 | Watch |
| 5 | HBAR/USD | 0.05008 | 67.71 | +0.50% | 7.95x | STRONG 89/100 | HIGH 55/100 | Watch |
| 6 | ETH/USD | 1456.97 | 64.22 | -0.26% | 0.77x | WEAK 37/100 | HIGH 68/100 | Watch |
| 7 | XBT/USD | 46700.1 | 59.29 | -0.08% | 0.99x | WEAK 35/100 | HIGH 68/100 | Watch |
| 8 | TRX/USD | 0.265484 | 59.13 | +0.04% | 1.10x | MODERATE 55/100 | HIGH 62/100 | Watch |
| 9 | DCR/USD | 9.526 | 54.52 | +0.43% | 3.08x | STRONG 82/100 | HIGH 67/100 | Watch |
| 10 | ADA/USD | 0.129513 | 51.07 | -0.47% | 0.79x | WEAK 31/100 | HIGH 68/100 | Do nothing |
| 11 | BILL/USD | 0.003669 | 48.75 | +0.80% | 0.64x | MODERATE 49/100 | EXTREME 88/100 | Do nothing |
| 12 | BCH/USD | 184.04 | 46.97 | -0.58% | 0.86x | WEAK 28/100 | HIGH 68/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SHX/USD | 0.003392 | 80.18 | +0.30% | 13.06x | 2964 | STRONG 90/100 | HIGH 66/100 | Consider small entry |
| 2 | XLM/USD ⭐ | 0.122945 | 70.18 | +0.49% | 1.12x | 9436 | STRONG 80/100 | HIGH 62/100 | Watch |
| 3 | A/USD | 0.05633 | 67.69 | +1.52% | 2.60x | 977 | STRONG 74/100 | EXTREME 89/100 | Do nothing |

**Same-run overlap:** XLM/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
