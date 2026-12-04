# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T00:09:18.657064+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47233089221
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 1f3e329bac134b09d4cd50f489fc764c6abc139c (atomic ledger/results publication)
**Ledger generation:** 2926 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.03491 | 72.341 | 64.211 | +2.14% | -1.37% | 3.66x | 11.5 | 2026-12-04T00:09:10.757649+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 2 | LTC/USD | 40.24 | 62.689 | 55.308 | +0.40% | -0.25% | 1.86x | 5.0 | 2026-12-04T00:09:10.757649+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 3 | INJ/USD | 6.307 | 57.547 | 52.921 | +0.27% | -0.52% | 1.72x | 7.9 | 2026-12-04T00:09:10.757649+00:00 | Not calibrated | MODERATE 49/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XMR/USD | 359.22 | 55.657 | 52.258 | +0.52% | +1.03% | 0.83x | 12.8 | 2026-12-04T00:09:10.757649+00:00 | Not calibrated | MODERATE 53/100 | HIGH 68/100 | Watch | WATCH |
| 5 | SUI/USD | 0.6535 | 52.318 | 57.238 | +0.54% | +0.03% | 0.49x | 3.1 | 2026-12-04T00:09:10.757649+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | PEPE/USD | 3.324e-06 | 51.913 | 53.892 | +0.27% | -0.51% | 1.06x | 6.0 | 2026-12-04T00:09:10.757649+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 7 | TAO/USD | 176.3216 | 51.358 | 55.232 | +0.40% | -0.34% | 0.78x | 5.1 | 2026-12-04T00:09:10.757649+00:00 | Not calibrated | WEAK 31/100 | HIGH 68/100 | Do nothing | WATCH |
| 8 | SOL/USD | 68.87 | 50.795 | 56.211 | +0.28% | -0.41% | 0.66x | 1.5 | 2026-12-04T00:09:10.757649+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | AVAX/USD | 6.249 | 48.432 | 54.733 | +0.30% | -0.29% | 0.51x | 4.8 | 2026-12-04T00:09:10.757649+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | CAP/USD | 0.090322 | 47.854 | 31.851 | +0.31% | +0.20% | 8.46x | 6.1 | 2026-12-04T00:09:10.757649+00:00 | Not calibrated | STRONG 79/100 | HIGH 60/100 | Watch | WATCH |
| 11 | LINK/USD | 8.62043 | 47.180 | 56.065 | +0.40% | -0.13% | 0.18x | 3.5 | 2026-12-04T00:09:10.757649+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | XDG/USD | 0.0565828 | 47.143 | 57.442 | +0.43% | -0.14% | 0.04x | 1.2 | 2026-12-04T00:09:10.757649+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 64.211 | 0.03491 | -1.37% | 3.66x |
| 2 | XDG/USD | 57.442 | 0.0565828 | -0.14% | 0.04x |
| 3 | SUI/USD | 57.238 | 0.6535 | +0.03% | 0.49x |
| 4 | SOL/USD | 56.211 | 68.87 | -0.41% | 0.66x |
| 5 | LINK/USD | 56.065 | 8.62043 | -0.13% | 0.18x |
| 6 | LTC/USD | 55.308 | 40.24 | -0.25% | 1.86x |
| 7 | TAO/USD | 55.232 | 176.3216 | -0.34% | 0.78x |
| 8 | AVAX/USD | 54.733 | 6.249 | -0.29% | 0.51x |
| 9 | PEPE/USD | 53.892 | 3.324e-06 | -0.51% | 1.06x |
| 10 | INJ/USD | 52.921 | 6.307 | -0.52% | 1.72x |
| 11 | XMR/USD | 52.258 | 359.22 | +1.03% | 0.83x |
| 12 | CAP/USD | 31.851 | 0.090322 | +0.20% | 8.46x |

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

- Persisted scans: 2926; predictions: 26793; observations: 1774895.
- Matured sampled outcomes across 1/6/24/48h: 73807; gap abstentions: 28740. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 398 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47233089221 · **Generation:** 2926 · **Legacy run:** 47233089221
**Main quote time:** 2026-12-04T00:09:18.657064+00:00 · **Legacy report time:** 2026-12-04T00:10:19.900491+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.03491 | 72.34 | -1.37% | 3.66x | MODERATE 61/100 | VERY_HIGH 71/100 | Do nothing |
| 2 | LTC/USD ⭐ | 40.24 | 62.69 | -0.25% | 1.86x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 3 | INJ/USD | 6.307 | 57.55 | -0.52% | 1.72x | MODERATE 49/100 | HIGH 61/100 | Watch |
| 4 | XMR/USD | 359.22 | 55.66 | +1.03% | 0.83x | MODERATE 53/100 | HIGH 68/100 | Watch |
| 5 | SUI/USD | 0.6535 | 52.32 | +0.03% | 0.49x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 6 | PEPE/USD | 3.324e-06 | 51.91 | -0.51% | 1.06x | WEAK 36/100 | HIGH 68/100 | Watch |
| 7 | TAO/USD | 176.3216 | 51.36 | -0.34% | 0.78x | WEAK 31/100 | HIGH 68/100 | Do nothing |
| 8 | SOL/USD | 68.87 | 50.79 | -0.41% | 0.66x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | AVAX/USD | 6.249 | 48.43 | -0.29% | 0.51x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | CAP/USD | 0.090322 | 47.85 | +0.20% | 8.46x | STRONG 79/100 | HIGH 60/100 | Watch |
| 11 | LINK/USD | 8.62043 | 47.18 | -0.13% | 0.18x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | XDG/USD | 0.0565828 | 47.14 | -0.14% | 0.04x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 40.22 | 55.41 | +0.10% | 1.97x | 20709 | STRONG 73/100 | HIGH 55/100 | Watch |
| 2 | XAUT/USD | 3713.8 | 52.65 | +0.08% | 1.57x | 6813 | MODERATE 61/100 | HIGH 55/100 | Watch |

**Same-run overlap:** LTC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
