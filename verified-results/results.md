# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T03:32:59.917396+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47742738456
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 6fc38904b15c93a16f62f9bfdf9edf821033ebbd (atomic ledger/results publication)
**Ledger generation:** 3335 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | QNT/USD | 121.83 | 75.031 | 59.703 | +1.51% | +0.07% | 3.94x | 6.6 | 2026-12-07T03:32:53.697711+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 2 | LTC/USD | 35.1 | 73.517 | 62.053 | +1.21% | -0.71% | 2.74x | 2.8 | 2026-12-07T03:32:53.697711+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 3 | LINK/USD | 7.61021 | 69.953 | 58.452 | +0.86% | -0.04% | 2.17x | 5.2 | 2026-12-07T03:32:53.697711+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 4 | SUI/USD | 0.5903 | 69.679 | 58.567 | +0.63% | -0.22% | 2.22x | 1.7 | 2026-12-07T03:32:53.697711+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XMR/USD | 304.73 | 69.655 | 67.795 | +2.18% | -0.02% | 1.20x | 4.9 | 2026-12-07T03:32:53.697711+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |
| 6 | ETH/USD | 1463.87 | 65.341 | 71.195 | +2.32% | -0.07% | 0.45x | 0.1 | 2026-12-07T03:32:53.697711+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | XRP/USD | 0.77496 | 60.321 | 59.339 | +0.75% | -0.31% | 1.25x | 1.8 | 2026-12-07T03:32:53.697711+00:00 | Not calibrated | WEAK 40/100 | HIGH 61/100 | Watch | WATCH |
| 8 | XBT/USD | 46896.2 | 60.094 | 62.692 | +1.10% | -0.25% | 0.86x | 0.0 | 2026-12-07T03:32:53.697711+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 9 | UNI/USD | 4.0804 | 58.882 | 56.863 | +1.90% | +0.12% | 1.14x | 5.4 | 2026-12-07T03:32:53.697711+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |
| 10 | PEPE/USD | 3.531e-06 | 58.817 | 57.973 | +0.63% | -0.03% | 1.10x | 2.8 | 2026-12-07T03:32:53.697711+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0492553 | 55.703 | 57.758 | +0.53% | -0.43% | 1.01x | 1.8 | 2026-12-07T03:32:53.697711+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 12 | NIGHT/USD | 0.04664 | 50.406 | 60.240 | +2.78% | -0.47% | 0.25x | 8.6 | 2026-12-07T03:32:53.697711+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 71.195 | 1463.87 | -0.07% | 0.45x |
| 2 | XMR/USD | 67.795 | 304.73 | -0.02% | 1.20x |
| 3 | XBT/USD | 62.692 | 46896.2 | -0.25% | 0.86x |
| 4 | LTC/USD | 62.053 | 35.1 | -0.71% | 2.74x |
| 5 | NIGHT/USD | 60.240 | 0.04664 | -0.47% | 0.25x |
| 6 | QNT/USD | 59.703 | 121.83 | +0.07% | 3.94x |
| 7 | XRP/USD | 59.339 | 0.77496 | -0.31% | 1.25x |
| 8 | SUI/USD | 58.567 | 0.5903 | -0.22% | 2.22x |
| 9 | LINK/USD | 58.452 | 7.61021 | -0.04% | 2.17x |
| 10 | PEPE/USD | 57.973 | 3.531e-06 | -0.03% | 1.10x |
| 11 | XDG/USD | 57.758 | 0.0492553 | -0.43% | 1.01x |
| 12 | UNI/USD | 56.863 | 4.0804 | +0.12% | 1.14x |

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

- Persisted scans: 3335; predictions: 30944; observations: 2022744.
- Matured sampled outcomes across 1/6/24/48h: 87358; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 608 (sampled only; not a success-rate estimate).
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

**Writer:** 47742738456 · **Generation:** 3335 · **Legacy run:** 47742738456
**Main quote time:** 2026-12-07T03:32:59.917396+00:00 · **Legacy report time:** 2026-12-07T03:33:38.293430+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | QNT/USD ⭐ | 121.83 | 75.03 | +0.07% | 3.94x | STRONG 93/100 | HIGH 55/100 | Watch |
| 2 | LTC/USD | 35.1 | 73.52 | -0.71% | 2.74x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 3 | LINK/USD | 7.61021 | 69.95 | -0.04% | 2.17x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 4 | SUI/USD | 0.5903 | 69.68 | -0.22% | 2.22x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 5 | XMR/USD | 304.73 | 69.66 | -0.02% | 1.20x | MODERATE 45/100 | HIGH 68/100 | Watch |
| 6 | ETH/USD | 1463.87 | 65.34 | -0.07% | 0.45x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 7 | XRP/USD | 0.77496 | 60.32 | -0.31% | 1.25x | WEAK 40/100 | HIGH 61/100 | Watch |
| 8 | XBT/USD | 46896.2 | 60.09 | -0.25% | 0.86x | WEAK 35/100 | HIGH 68/100 | Watch |
| 9 | UNI/USD ⭐ | 4.0804 | 58.88 | +0.12% | 1.14x | MODERATE 64/100 | HIGH 62/100 | Watch |
| 10 | PEPE/USD | 3.531e-06 | 58.82 | -0.03% | 1.10x | WEAK 39/100 | HIGH 68/100 | Watch |
| 11 | XDG/USD | 0.0492553 | 55.70 | -0.43% | 1.01x | WEAK 38/100 | HIGH 68/100 | Watch |
| 12 | NIGHT/USD | 0.04664 | 50.41 | -0.47% | 0.25x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SHX/USD | 0.003141 | 84.15 | +2.55% | 13.12x | 2378 | STRONG 92/100 | VERY_HIGH 73/100 | Watch |
| 2 | QNT/USD ⭐ | 121.83 | 65.24 | +0.07% | 3.94x | 10300 | STRONG 88/100 | HIGH 55/100 | Watch |
| 3 | UNI/USD ⭐ | 4.0804 | 59.63 | +0.12% | 1.14x | 9610 | MODERATE 65/100 | HIGH 62/100 | Watch |

**Same-run overlap:** QNT/USD, UNI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
