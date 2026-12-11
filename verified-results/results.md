# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T09:05:44.264301+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48749838177
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c88db55167a97a8199e8774790b2b7e850de20eb (atomic ledger/results publication)
**Ledger generation:** 3778 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 596; OHLC screened: 23.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | GBP/USD | 1.29659 | 63.990 | 58.154 | +0.48% | +0.05% | 1.56x | 0.4 | 2026-12-11T09:05:37.858115+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 2 | CAP/USD | 0.103735 | 60.550 | 61.612 | +3.42% | -0.79% | 1.29x | 3.2 | 2026-12-11T09:05:37.858115+00:00 | Not calibrated | WEAK 40/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XAUT/USD | 3700.1 | 58.146 | 42.964 | +1.18% | +0.06% | 2.49x | 0.3 | 2026-12-11T09:05:37.858115+00:00 | Not calibrated | STRONG 74/100 | HIGH 60/100 | Watch | WATCH |
| 4 | XLM/USD | 0.118711 | 54.443 | 58.728 | +1.21% | -0.57% | 0.85x | 4.3 | 2026-12-11T09:05:37.858115+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 5 | ALGO/USD | 0.09775 | 53.990 | 58.506 | +1.23% | -0.78% | 0.94x | 10.2 | 2026-12-11T09:05:37.858115+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 6 | LTC/USD | 36.26 | 53.751 | 56.708 | +0.64% | -0.58% | 0.99x | 5.5 | 2026-12-11T09:05:37.858115+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 7 | PAXG/USD | 3698.14 | 51.322 | 46.786 | +1.36% | +0.20% | 1.35x | 1.5 | 2026-12-11T09:05:37.858115+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |
| 8 | AUD/USD | 0.65302 | 50.553 | 40.642 | +0.62% | +0.11% | 1.94x | 2.5 | 2026-12-11T09:05:37.858115+00:00 | Not calibrated | MODERATE 60/100 | HIGH 55/100 | Watch | WATCH |
| 9 | SENT/USD | 0.024205 | 49.833 | 54.136 | +4.29% | +0.06% | 0.54x | 13.6 | 2026-12-11T09:05:37.858115+00:00 | Not calibrated | WEAK 40/100 | EXTREME 88/100 | Do nothing | WATCH |
| 10 | GRASS/USD | 0.3052 | 49.473 | 34.636 | +0.43% | -0.03% | 8.42x | 13.1 | 2026-12-11T09:05:37.858115+00:00 | Not calibrated | MODERATE 50/100 | HIGH 67/100 | Watch | WATCH |
| 11 | TRUST/USD | 0.08019 | 46.775 | 64.048 | +7.16% | -1.70% | 0.12x | 33.6 | 2026-12-11T09:05:37.858115+00:00 | Not calibrated | WEAK 18/100 | EXTREME 97/100 | Do nothing | WATCH |
| 12 | PONS/USD | 0.1074 | 46.474 | 38.966 | +1.70% | -0.46% | 1.98x | 9.3 | 2026-12-11T09:05:37.858115+00:00 | Not calibrated | WEAK 43/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TRUST/USD | 64.048 | 0.08019 | -1.70% | 0.12x |
| 2 | CAP/USD | 61.612 | 0.103735 | -0.79% | 1.29x |
| 3 | XLM/USD | 58.728 | 0.118711 | -0.57% | 0.85x |
| 4 | ALGO/USD | 58.506 | 0.09775 | -0.78% | 0.94x |
| 5 | GBP/USD | 58.154 | 1.29659 | +0.05% | 1.56x |
| 6 | LTC/USD | 56.708 | 36.26 | -0.58% | 0.99x |
| 7 | SENT/USD | 54.136 | 0.024205 | +0.06% | 0.54x |
| 8 | PAXG/USD | 46.786 | 3698.14 | +0.20% | 1.35x |
| 9 | XAUT/USD | 42.964 | 3700.1 | +0.06% | 2.49x |
| 10 | AUD/USD | 40.642 | 0.65302 | +0.11% | 1.94x |
| 11 | PONS/USD | 38.966 | 0.1074 | -0.46% | 1.98x |
| 12 | GRASS/USD | 34.636 | 0.3052 | -0.03% | 8.42x |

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

- Persisted scans: 3778; predictions: 35587; observations: 2287029.
- Matured sampled outcomes across 1/6/24/48h: 101470; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 694 (sampled only; not a success-rate estimate).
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

**Writer:** 48749838177 · **Generation:** 3778 · **Legacy run:** 48749838177
**Main quote time:** 2026-12-11T09:05:44.264301+00:00 · **Legacy report time:** 2026-12-11T09:06:37.195084+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | GBP/USD | 1.29659 | 63.99 | +0.05% | 1.56x | MODERATE 67/100 | HIGH 55/100 | Watch |
| 2 | CAP/USD | 0.103735 | 60.55 | -0.79% | 1.29x | WEAK 40/100 | HIGH 61/100 | Watch |
| 3 | XAUT/USD ⭐ | 3700.1 | 58.15 | +0.06% | 2.49x | STRONG 84/100 | HIGH 60/100 | Watch |
| 4 | XLM/USD | 0.118711 | 54.44 | -0.57% | 0.85x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 5 | ALGO/USD | 0.09775 | 53.99 | -0.78% | 0.94x | WEAK 27/100 | VERY_HIGH 74/100 | Do nothing |
| 6 | LTC/USD | 36.26 | 53.75 | -0.58% | 0.99x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 7 | PAXG/USD ⭐ | 3698.14 | 51.32 | +0.20% | 1.35x | STRONG 81/100 | HIGH 55/100 | Watch |
| 8 | AUD/USD ⭐ | 0.65302 | 50.55 | +0.11% | 1.94x | STRONG 70/100 | HIGH 55/100 | Watch |
| 9 | SENT/USD | 0.024205 | 49.83 | +0.06% | 0.54x | WEAK 40/100 | EXTREME 88/100 | Do nothing |
| 10 | GRASS/USD | 0.3052 | 49.47 | -0.03% | 8.42x | MODERATE 50/100 | HIGH 67/100 | Watch |
| 11 | TRUST/USD | 0.08019 | 46.78 | -1.70% | 0.12x | WEAK 18/100 | EXTREME 97/100 | Do nothing |
| 12 | PONS/USD | 0.1074 | 46.47 | -0.46% | 1.98x | WEAK 43/100 | HIGH 66/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | AKE/USD | 0.00056138 | 74.27 | +0.97% | 1.10x | 3899 | MODERATE 57/100 | EXTREME 86/100 | Do nothing |
| 2 | XAUT/USD ⭐ | 3700.1 | 59.08 | +0.06% | 2.49x | 2694 | STRONG 85/100 | HIGH 60/100 | Watch |
| 3 | PAXG/USD ⭐ | 3698.14 | 55.17 | +0.20% | 1.35x | 2273 | STRONG 83/100 | HIGH 55/100 | Watch |
| 4 | AUD/USD ⭐ | 0.65302 | 48.42 | +0.11% | 1.94x | 3215 | MODERATE 69/100 | HIGH 55/100 | Watch |

**Same-run overlap:** XAUT/USD, PAXG/USD, AUD/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
