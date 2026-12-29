# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T04:18:01.465389+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52447165450
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 67aec1eadfb16f219249b0bfc25b5d2b1e33a39d (atomic ledger/results publication)
**Ledger generation:** 5753 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | KMNO/USD | 0.01958 | 72.881 | 68.059 | +11.44% | +2.40% | 0.28x | 15.3 | 2026-12-29T04:17:55.017918+00:00 | Not calibrated | MODERATE 61/100 | EXTREME 88/100 | Do nothing | WATCH |
| 2 | HYPE/USD | 69.18 | 72.165 | 56.296 | +0.39% | +0.17% | 2.69x | 2.9 | 2026-12-29T04:17:55.017918+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 3 | UNI/USD | 4.8025 | 66.438 | 63.958 | +3.57% | -0.29% | 1.39x | 6.5 | 2026-12-29T04:17:55.017918+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 4 | VVV/USD | 37.646 | 65.700 | 65.423 | +2.53% | +0.51% | 0.77x | 14.6 | 2026-12-29T04:17:55.017918+00:00 | Not calibrated | MODERATE 58/100 | HIGH 68/100 | Watch | WATCH |
| 5 | ETH/USD | 1581.31 | 62.838 | 58.626 | +0.52% | -0.03% | 1.44x | 0.1 | 2026-12-29T04:17:55.017918+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 6 | ALGO/USD | 0.11128 | 62.631 | 68.879 | +4.38% | +0.33% | 0.21x | 9.9 | 2026-12-29T04:17:55.017918+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | NEAR/USD | 2.2655 | 62.416 | 69.179 | +2.69% | +0.12% | 0.27x | 9.3 | 2026-12-29T04:17:55.017918+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | XLM/USD | 0.111967 | 61.956 | 46.858 | +0.31% | +0.02% | 4.63x | 1.4 | 2026-12-29T04:17:55.017918+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 9 | TRX/USD | 0.285567 | 60.053 | 42.907 | +0.45% | +0.43% | 3.65x | 2.1 | 2026-12-29T04:17:55.017918+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 10 | XBT/USD | 49220 | 56.513 | 58.586 | +0.51% | +0.18% | 0.70x | 0.0 | 2026-12-29T04:17:55.017918+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | ZEC/USD | 828.14 | 56.455 | 62.525 | +1.36% | +0.16% | 0.32x | 4.0 | 2026-12-29T04:17:55.017918+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | AKE/USD | 0.00039542 | 56.157 | 62.688 | +6.36% | -2.60% | 1.65x | 26.9 | 2026-12-29T04:17:55.017918+00:00 | Not calibrated | WEAK 38/100 | EXTREME 89/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 69.179 | 2.2655 | +0.12% | 0.27x |
| 2 | ALGO/USD | 68.879 | 0.11128 | +0.33% | 0.21x |
| 3 | KMNO/USD | 68.059 | 0.01958 | +2.40% | 0.28x |
| 4 | VVV/USD | 65.423 | 37.646 | +0.51% | 0.77x |
| 5 | UNI/USD | 63.958 | 4.8025 | -0.29% | 1.39x |
| 6 | AKE/USD | 62.688 | 0.00039542 | -2.60% | 1.65x |
| 7 | ZEC/USD | 62.525 | 828.14 | +0.16% | 0.32x |
| 8 | ETH/USD | 58.626 | 1581.31 | -0.03% | 1.44x |
| 9 | XBT/USD | 58.586 | 49220 | +0.18% | 0.70x |
| 10 | HYPE/USD | 56.296 | 69.18 | +0.17% | 2.69x |
| 11 | XLM/USD | 46.858 | 0.111967 | +0.02% | 4.63x |
| 12 | TRX/USD | 42.907 | 0.285567 | +0.43% | 3.65x |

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

- Persisted scans: 5753; predictions: 55145; observations: 3474185.
- Matured sampled outcomes across 1/6/24/48h: 168038; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1138 (sampled only; not a success-rate estimate).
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

**Writer:** 52447165450 · **Generation:** 5753 · **Legacy run:** 52447165450
**Main quote time:** 2026-12-29T04:18:01.465389+00:00 · **Legacy report time:** 2026-12-29T04:18:39.476857+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | KMNO/USD | 0.01958 | 72.88 | +2.40% | 0.28x | MODERATE 61/100 | EXTREME 88/100 | Do nothing |
| 2 | HYPE/USD | 69.18 | 72.17 | +0.17% | 2.69x | STRONG 81/100 | HIGH 55/100 | Watch |
| 3 | UNI/USD | 4.8025 | 66.44 | -0.29% | 1.39x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 4 | VVV/USD | 37.646 | 65.70 | +0.51% | 0.77x | MODERATE 58/100 | HIGH 68/100 | Watch |
| 5 | ETH/USD | 1581.31 | 62.84 | -0.03% | 1.44x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 6 | ALGO/USD | 0.11128 | 62.63 | +0.33% | 0.21x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 7 | NEAR/USD | 2.2655 | 62.42 | +0.12% | 0.27x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 8 | XLM/USD | 0.111967 | 61.96 | +0.02% | 4.63x | STRONG 76/100 | HIGH 55/100 | Watch |
| 9 | TRX/USD | 0.285567 | 60.05 | +0.43% | 3.65x | STRONG 85/100 | HIGH 55/100 | Watch |
| 10 | XBT/USD | 49220 | 56.51 | +0.18% | 0.70x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 11 | ZEC/USD | 828.14 | 56.46 | +0.16% | 0.32x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 12 | AKE/USD | 0.00039542 | 56.16 | -2.60% | 1.65x | WEAK 38/100 | EXTREME 89/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LINK/USD | 7.74292 | 66.17 | +0.32% | 1.88x | 5000 | STRONG 78/100 | HIGH 55/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
