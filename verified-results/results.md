# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T23:49:18.166343+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51200714235
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a9509bebe46b5d80fefc83e6eccd301a8284dc5b (atomic ledger/results publication)
**Ledger generation:** 5083 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 47971.8 | 95.816 | 99.990 | +6.61% | -0.58% | 0.87x | 0.0 | 2026-12-22T23:49:10.139059+00:00 | Not calibrated | MODERATE 53/100 | HIGH 68/100 | Watch | WATCH |
| 2 | XDG/USD | 0.0509177 | 92.463 | 99.990 | +6.76% | +0.03% | 0.23x | 0.0 | 2026-12-22T23:49:10.139059+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | ONDO/USD | 0.15689 | 88.671 | 92.416 | +6.24% | -0.58% | 0.92x | 10.8 | 2026-12-22T23:49:10.139059+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | HYPE/USD | 68.44 | 84.031 | 88.664 | +5.02% | -0.64% | 0.86x | 2.9 | 2026-12-22T23:49:10.139059+00:00 | Not calibrated | MODERATE 47/100 | HIGH 68/100 | Watch | WATCH |
| 5 | SOL/USD | 60.42 | 78.267 | 82.929 | +4.23% | -0.54% | 0.81x | 3.3 | 2026-12-22T23:49:10.139059+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 6 | ETH/USD | 1547.07 | 76.850 | 83.622 | +4.13% | -0.27% | 0.46x | 0.5 | 2026-12-22T23:49:10.139059+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | LTC/USD | 42.94 | 75.148 | 75.344 | +3.07% | -0.35% | 1.15x | 2.3 | 2026-12-22T23:49:10.139059+00:00 | Not calibrated | MODERATE 48/100 | HIGH 68/100 | Watch | WATCH |
| 8 | XRP/USD | 0.77889 | 73.992 | 78.077 | +3.35% | -0.19% | 0.69x | 0.8 | 2026-12-22T23:49:10.139059+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | QNT/USD | 124 | 73.681 | 80.009 | +7.20% | +0.28% | 0.23x | 9.7 | 2026-12-22T23:49:10.139059+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | SUI/USD | 0.5761 | 73.447 | 74.420 | +3.02% | -0.42% | 1.11x | 3.5 | 2026-12-22T23:49:10.139059+00:00 | Not calibrated | MODERATE 47/100 | HIGH 68/100 | Watch | WATCH |
| 11 | AVAX/USD | 5.815 | 66.363 | 54.103 | +1.52% | -0.55% | 8.32x | 3.4 | 2026-12-22T23:49:10.139059+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 12 | BNB/USD | 460.51 | 62.890 | 73.255 | +4.43% | -0.14% | 0.03x | 3.3 | 2026-12-22T23:49:10.139059+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XDG/USD | 99.990 | 0.0509177 | +0.03% | 0.23x |
| 2 | XBT/USD | 99.990 | 47971.8 | -0.58% | 0.87x |
| 3 | ONDO/USD | 92.416 | 0.15689 | -0.58% | 0.92x |
| 4 | HYPE/USD | 88.664 | 68.44 | -0.64% | 0.86x |
| 5 | ETH/USD | 83.622 | 1547.07 | -0.27% | 0.46x |
| 6 | SOL/USD | 82.929 | 60.42 | -0.54% | 0.81x |
| 7 | QNT/USD | 80.009 | 124 | +0.28% | 0.23x |
| 8 | XRP/USD | 78.077 | 0.77889 | -0.19% | 0.69x |
| 9 | LTC/USD | 75.344 | 42.94 | -0.35% | 1.15x |
| 10 | SUI/USD | 74.420 | 0.5761 | -0.42% | 1.11x |
| 11 | BNB/USD | 73.255 | 460.51 | -0.14% | 0.03x |
| 12 | AVAX/USD | 54.103 | 5.815 | -0.55% | 8.32x |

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

- Persisted scans: 5083; predictions: 49621; observations: 3070175.
- Matured sampled outcomes across 1/6/24/48h: 144886; gap abstentions: 49373. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1011 (sampled only; not a success-rate estimate).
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

**Writer:** 51200714235 · **Generation:** 5083 · **Legacy run:** 51200714235
**Main quote time:** 2026-12-22T23:49:18.166343+00:00 · **Legacy report time:** 2026-12-22T23:50:11.843425+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD | 47971.8 | 95.82 | -0.58% | 0.87x | MODERATE 53/100 | HIGH 68/100 | Watch |
| 2 | XDG/USD | 0.0509177 | 92.46 | +0.03% | 0.23x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 3 | ONDO/USD | 0.15689 | 88.67 | -0.58% | 0.92x | WEAK 44/100 | VERY_HIGH 74/100 | Watch |
| 4 | HYPE/USD | 68.44 | 84.03 | -0.64% | 0.86x | MODERATE 47/100 | HIGH 68/100 | Watch |
| 5 | SOL/USD | 60.42 | 78.27 | -0.54% | 0.81x | WEAK 44/100 | HIGH 68/100 | Watch |
| 6 | ETH/USD | 1547.07 | 76.85 | -0.27% | 0.46x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 7 | LTC/USD | 42.94 | 75.15 | -0.35% | 1.15x | MODERATE 48/100 | HIGH 68/100 | Watch |
| 8 | XRP/USD | 0.77889 | 73.99 | -0.19% | 0.69x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 9 | QNT/USD | 124 | 73.68 | +0.28% | 0.23x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 10 | SUI/USD | 0.5761 | 73.45 | -0.42% | 1.11x | MODERATE 47/100 | HIGH 68/100 | Watch |
| 11 | AVAX/USD | 5.815 | 66.36 | -0.55% | 8.32x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 12 | BNB/USD | 460.51 | 62.89 | -0.14% | 0.03x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |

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
