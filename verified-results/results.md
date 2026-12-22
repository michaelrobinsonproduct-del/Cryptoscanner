# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T14:42:42.922486+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51084902186
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 20dc1a15db241f8b87acadacb4b886f909648bde (atomic ledger/results publication)
**Ledger generation:** 5030 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 589; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10209 | 83.352 | 91.984 | +5.91% | -0.23% | 0.25x | 8.8 | 2026-12-22T14:42:35.057278+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | ONDO/USD | 0.15253 | 80.711 | 73.065 | +3.28% | +0.10% | 1.72x | 9.8 | 2026-12-22T14:42:35.057278+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 3 | XBT/USD | 45273.8 | 67.337 | 59.282 | +0.61% | +0.12% | 1.75x | 0.0 | 2026-12-22T14:42:35.057278+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 4 | LTC/USD | 42.02 | 57.638 | 52.081 | +0.86% | -0.24% | 1.67x | 4.8 | 2026-12-22T14:42:35.057278+00:00 | Not calibrated | MODERATE 49/100 | HIGH 61/100 | Watch | WATCH |
| 5 | DCR/USD | 7.457 | 49.388 | 41.956 | +2.15% | -0.05% | 1.77x | 8.1 | 2026-12-22T14:42:35.057278+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 6 | DGAI/USD | 0.72545 | 46.526 | 51.422 | +2.98% | -0.64% | 0.83x | 25.3 | 2026-12-22T14:42:35.057278+00:00 | Not calibrated | WEAK 18/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 7 | BNB/USD | 442.97 | 46.018 | 38.224 | +0.45% | +0.06% | 1.75x | 4.3 | 2026-12-22T14:42:35.057278+00:00 | Not calibrated | MODERATE 58/100 | HIGH 55/100 | Watch | WATCH |
| 8 | CC/USD | 0.08147 | 42.727 | 45.452 | +1.51% | -0.14% | 0.79x | 7.4 | 2026-12-22T14:42:35.057278+00:00 | Not calibrated | WEAK 26/100 | HIGH 68/100 | Do nothing | WATCH |
| 9 | CAP/USD | 0.098679 | 41.983 | 53.014 | +3.32% | -4.18% | 1.99x | 6.1 | 2026-12-22T14:42:35.057278+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 70/100 | Do nothing | WATCH |
| 10 | TRX/USD | 0.278772 | 41.493 | 49.825 | +0.48% | +0.05% | 0.14x | 0.5 | 2026-12-22T14:42:35.057278+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | GEN/USD | 0.03157 | 40.625 | 48.282 | +3.24% | -0.41% | 0.44x | 22.3 | 2026-12-22T14:42:35.057278+00:00 | Not calibrated | WEAK 15/100 | EXTREME 88/100 | Do nothing | WATCH |
| 12 | CRV/USD | 0.12986 | 34.174 | 33.999 | +0.57% | -0.15% | 1.09x | 5.4 | 2026-12-22T14:42:35.057278+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 91.984 | 0.10209 | -0.23% | 0.25x |
| 2 | ONDO/USD | 73.065 | 0.15253 | +0.10% | 1.72x |
| 3 | XBT/USD | 59.282 | 45273.8 | +0.12% | 1.75x |
| 4 | CAP/USD | 53.014 | 0.098679 | -4.18% | 1.99x |
| 5 | LTC/USD | 52.081 | 42.02 | -0.24% | 1.67x |
| 6 | DGAI/USD | 51.422 | 0.72545 | -0.64% | 0.83x |
| 7 | TRX/USD | 49.825 | 0.278772 | +0.05% | 0.14x |
| 8 | GEN/USD | 48.282 | 0.03157 | -0.41% | 0.44x |
| 9 | CC/USD | 45.452 | 0.08147 | -0.14% | 0.79x |
| 10 | DCR/USD | 41.956 | 7.457 | -0.05% | 1.77x |
| 11 | BNB/USD | 38.224 | 442.97 | +0.06% | 1.75x |
| 12 | CRV/USD | 33.999 | 0.12986 | -0.15% | 1.09x |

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

- Persisted scans: 5030; predictions: 49005; observations: 3038672.
- Matured sampled outcomes across 1/6/24/48h: 143379; gap abstentions: 48986. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1002 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51084902186 · **Generation:** 5030 · **Legacy run:** 51084902186
**Main quote time:** 2026-12-22T14:42:42.922486+00:00 · **Legacy report time:** 2026-12-22T14:43:20.696064+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10209 | 83.35 | -0.23% | 0.25x | MODERATE 47/100 | VERY_HIGH 76/100 | Watch |
| 2 | ONDO/USD ⭐ | 0.15253 | 80.71 | +0.10% | 1.72x | STRONG 85/100 | HIGH 55/100 | Watch |
| 3 | XBT/USD ⭐ | 45273.8 | 67.34 | +0.12% | 1.75x | STRONG 79/100 | HIGH 55/100 | Watch |
| 4 | LTC/USD | 42.02 | 57.64 | -0.24% | 1.67x | MODERATE 49/100 | HIGH 61/100 | Watch |
| 5 | DCR/USD | 7.457 | 49.39 | -0.05% | 1.77x | MODERATE 45/100 | VERY_HIGH 73/100 | Watch |
| 6 | DGAI/USD | 0.72545 | 46.53 | -0.64% | 0.83x | WEAK 18/100 | VERY_HIGH 80/100 | Do nothing |
| 7 | BNB/USD | 442.97 | 46.02 | +0.06% | 1.75x | MODERATE 58/100 | HIGH 55/100 | Watch |
| 8 | CC/USD | 0.08147 | 42.73 | -0.14% | 0.79x | WEAK 26/100 | HIGH 68/100 | Do nothing |
| 9 | CAP/USD | 0.098679 | 41.98 | -4.18% | 1.99x | WEAK 41/100 | VERY_HIGH 70/100 | Do nothing |
| 10 | TRX/USD | 0.278772 | 41.49 | +0.05% | 0.14x | WEAK 41/100 | VERY_HIGH 70/100 | Watch |
| 11 | GEN/USD | 0.03157 | 40.62 | -0.41% | 0.44x | WEAK 15/100 | EXTREME 88/100 | Do nothing |
| 12 | CRV/USD | 0.12986 | 34.17 | -0.15% | 1.09x | WEAK 27/100 | VERY_HIGH 73/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FIGHT/USD | 0.03142 | 88.83 | +3.30% | 13.74x | 3982 | STRONG 89/100 | VERY_HIGH 82/100 | Watch |
| 2 | ONDO/USD ⭐ | 0.1526 | 80.14 | +0.10% | 1.72x | 27538 | STRONG 85/100 | HIGH 55/100 | Watch |
| 3 | XBT/USD ⭐ | 45286.5 | 62.99 | +0.12% | 1.75x | 156882 | STRONG 76/100 | HIGH 55/100 | Watch |
| 4 | BLESS/USD | 0.009391 | 59.19 | +0.34% | 1.21x | 1054 | MODERATE 50/100 | EXTREME 86/100 | Do nothing |

**Same-run overlap:** ONDO/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
