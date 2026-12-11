# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T00:42:11.644318+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48682777716
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** cf1767619f422003d041fd2d3f353b9ce1ff06d4 (atomic ledger/results publication)
**Ledger generation:** 3738 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 595; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 36.26 | 71.571 | 56.709 | +0.64% | -0.03% | 3.02x | 5.5 | 2026-12-11T00:42:03.252939+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XMR/USD | 348.21 | 64.729 | 58.024 | +1.38% | +0.60% | 1.37x | 1.7 | 2026-12-11T00:42:03.252939+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.09793 | 64.456 | 59.825 | +1.42% | +1.13% | 0.90x | 10.2 | 2026-12-11T00:42:03.252939+00:00 | Not calibrated | MODERATE 57/100 | HIGH 68/100 | Watch | WATCH |
| 4 | ETH/USD | 1454.55 | 60.630 | 58.016 | +0.44% | +0.44% | 1.04x | 0.1 | 2026-12-11T00:42:03.252939+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 5 | ZEC/USD | 749.88 | 60.450 | 55.204 | +0.28% | +0.68% | 1.18x | 3.5 | 2026-12-11T00:42:03.252939+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 6 | XBT/USD | 47084.3 | 56.522 | 58.085 | +0.44% | +0.47% | 0.61x | 0.0 | 2026-12-11T00:42:03.252939+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | NIGHT/USD | 0.04142 | 55.428 | 47.800 | +0.46% | +0.63% | 1.45x | 9.7 | 2026-12-11T00:42:03.252939+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 8 | SOL/USD | 58.19 | 51.868 | 56.180 | +0.41% | +0.52% | 0.31x | 3.4 | 2026-12-11T00:42:03.252939+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | CC/USD | 0.06873 | 50.097 | 34.951 | +0.29% | +0.03% | 2.51x | 4.4 | 2026-12-11T00:42:03.252939+00:00 | Not calibrated | STRONG 70/100 | HIGH 60/100 | Watch | WATCH |
| 10 | BNB/USD | 442.52 | 46.948 | 41.020 | +0.49% | +0.33% | 1.43x | 2.3 | 2026-12-11T00:42:03.252939+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0470875 | 46.878 | 44.914 | +0.41% | +0.24% | 1.08x | 2.6 | 2026-12-11T00:42:03.252939+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 12 | SUI/USD | 0.5731 | 45.632 | 50.479 | +0.51% | +0.17% | 0.43x | 3.5 | 2026-12-11T00:42:03.252939+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 59.825 | 0.09793 | +1.13% | 0.90x |
| 2 | XBT/USD | 58.085 | 47084.3 | +0.47% | 0.61x |
| 3 | XMR/USD | 58.024 | 348.21 | +0.60% | 1.37x |
| 4 | ETH/USD | 58.016 | 1454.55 | +0.44% | 1.04x |
| 5 | LTC/USD | 56.709 | 36.26 | -0.03% | 3.02x |
| 6 | SOL/USD | 56.180 | 58.19 | +0.52% | 0.31x |
| 7 | ZEC/USD | 55.204 | 749.88 | +0.68% | 1.18x |
| 8 | SUI/USD | 50.479 | 0.5731 | +0.17% | 0.43x |
| 9 | NIGHT/USD | 47.800 | 0.04142 | +0.63% | 1.45x |
| 10 | XDG/USD | 44.914 | 0.0470875 | +0.24% | 1.08x |
| 11 | BNB/USD | 41.020 | 442.52 | +0.33% | 1.43x |
| 12 | CC/USD | 34.951 | 0.06873 | +0.03% | 2.51x |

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

- Persisted scans: 3738; predictions: 35118; observations: 2263221.
- Matured sampled outcomes across 1/6/24/48h: 99864; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 654 (sampled only; not a success-rate estimate).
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

**Writer:** 48682777716 · **Generation:** 3738 · **Legacy run:** 48682777716
**Main quote time:** 2026-12-11T00:42:11.644318+00:00 · **Legacy report time:** 2026-12-11T00:43:03.651298+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD | 36.26 | 71.57 | -0.03% | 3.02x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 2 | XMR/USD ⭐ | 348.21 | 64.73 | +0.60% | 1.37x | STRONG 87/100 | HIGH 55/100 | Watch |
| 3 | ALGO/USD | 0.09793 | 64.46 | +1.13% | 0.90x | MODERATE 57/100 | HIGH 68/100 | Watch |
| 4 | ETH/USD ⭐ | 1454.55 | 60.63 | +0.44% | 1.04x | STRONG 75/100 | HIGH 62/100 | Watch |
| 5 | ZEC/USD ⭐ | 749.88 | 60.45 | +0.68% | 1.18x | STRONG 75/100 | HIGH 62/100 | Watch |
| 6 | XBT/USD | 47084.3 | 56.52 | +0.47% | 0.61x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 7 | NIGHT/USD ⭐ | 0.04142 | 55.43 | +0.63% | 1.45x | STRONG 83/100 | HIGH 55/100 | Watch |
| 8 | SOL/USD | 58.19 | 51.87 | +0.52% | 0.31x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 9 | CC/USD | 0.06873 | 50.10 | +0.03% | 2.51x | STRONG 70/100 | HIGH 60/100 | Watch |
| 10 | BNB/USD ⭐ | 442.52 | 46.95 | +0.33% | 1.43x | STRONG 78/100 | HIGH 55/100 | Watch |
| 11 | XDG/USD ⭐ | 0.0470875 | 46.88 | +0.24% | 1.08x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 12 | SUI/USD | 0.5731 | 45.63 | +0.17% | 0.43x | WEAK 43/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 348.46 | 63.53 | +0.60% | 1.37x | 7300 | STRONG 87/100 | HIGH 55/100 | Watch |
| 2 | ETH/USD ⭐ | 1455.04 | 56.23 | +0.44% | 1.04x | 41769 | STRONG 73/100 | HIGH 62/100 | Watch |
| 3 | NIGHT/USD ⭐ | 0.04142 | 53.01 | +0.63% | 1.45x | 30675 | STRONG 82/100 | HIGH 55/100 | Watch |
| 4 | XDG/USD ⭐ | 0.0471105 | 51.04 | +0.24% | 1.08x | 5733 | STRONG 71/100 | HIGH 62/100 | Watch |
| 5 | ZEC/USD ⭐ | 750.25 | 47.76 | +0.68% | 1.18x | 23672 | MODERATE 69/100 | HIGH 62/100 | Watch |
| 6 | BNB/USD ⭐ | 442.45 | 46.54 | +0.33% | 1.43x | 3711 | STRONG 78/100 | HIGH 55/100 | Watch |

**Same-run overlap:** XMR/USD, ETH/USD, ZEC/USD, NIGHT/USD, BNB/USD, XDG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
