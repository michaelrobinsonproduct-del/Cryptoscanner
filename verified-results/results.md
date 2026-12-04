# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T03:34:37.579892+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47259573653
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 7853e5cb18c62ab488c10f6e4ae193637dba2685 (atomic ledger/results publication)
**Ledger generation:** 2945 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09737 | 84.811 | 73.649 | +3.62% | +1.97% | 1.13x | 13.4 | 2026-12-04T03:34:30.705366+00:00 | Not calibrated | STRONG 72/100 | HIGH 68/100 | Watch | WATCH |
| 2 | LTC/USD | 40.2 | 73.061 | 55.852 | +0.30% | +0.60% | 2.42x | 2.5 | 2026-12-04T03:34:30.705366+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ADA/USD | 0.141235 | 60.597 | 56.400 | +0.44% | +0.55% | 1.14x | 3.3 | 2026-12-04T03:34:30.705366+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 4 | SUI/USD | 0.6552 | 57.221 | 59.074 | +0.80% | +0.45% | 0.59x | 3.1 | 2026-12-04T03:34:30.705366+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | LINK/USD | 8.63283 | 57.178 | 56.932 | +0.55% | +0.28% | 0.88x | 3.8 | 2026-12-04T03:34:30.705366+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 6 | XRP/USD | 0.8582 | 56.846 | 61.653 | +1.01% | +0.54% | 0.25x | 0.8 | 2026-12-04T03:34:30.705366+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | HBAR/USD | 0.05018 | 53.442 | 52.106 | +0.38% | +0.30% | 0.98x | 4.0 | 2026-12-04T03:34:30.705366+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 8 | PEARL/USD | 1.5676 | 46.959 | 46.566 | +0.74% | +1.12% | 0.48x | 14.1 | 2026-12-04T03:34:30.705366+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | BILL/USD | 0.004452 | 44.884 | 38.157 | +1.16% | +1.28% | 1.03x | 11.2 | 2026-12-04T03:34:30.705366+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 10 | POL/USD | 0.06846 | 44.718 | 34.340 | +0.32% | +0.44% | 1.82x | 5.8 | 2026-12-04T03:34:30.705366+00:00 | Not calibrated | MODERATE 67/100 | HIGH 60/100 | Watch | WATCH |
| 11 | TRUMP/USD | 0.8262 | 41.109 | 44.674 | +0.94% | -0.42% | 0.85x | 7.3 | 2026-12-04T03:34:30.705366+00:00 | Not calibrated | WEAK 26/100 | HIGH 68/100 | Do nothing | WATCH |
| 12 | AIOZ/USD | 0.06266 | 30.760 | 33.153 | +0.71% | +0.14% | 0.69x | 8.0 | 2026-12-04T03:34:30.705366+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 73.649 | 0.09737 | +1.97% | 1.13x |
| 2 | XRP/USD | 61.653 | 0.8582 | +0.54% | 0.25x |
| 3 | SUI/USD | 59.074 | 0.6552 | +0.45% | 0.59x |
| 4 | LINK/USD | 56.932 | 8.63283 | +0.28% | 0.88x |
| 5 | ADA/USD | 56.400 | 0.141235 | +0.55% | 1.14x |
| 6 | LTC/USD | 55.852 | 40.2 | +0.60% | 2.42x |
| 7 | HBAR/USD | 52.106 | 0.05018 | +0.30% | 0.98x |
| 8 | PEARL/USD | 46.566 | 1.5676 | +1.12% | 0.48x |
| 9 | TRUMP/USD | 44.674 | 0.8262 | -0.42% | 0.85x |
| 10 | BILL/USD | 38.157 | 0.004452 | +1.28% | 1.03x |
| 11 | POL/USD | 34.340 | 0.06846 | +0.44% | 1.82x |
| 12 | AIOZ/USD | 33.153 | 0.06266 | +0.14% | 0.69x |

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

- Persisted scans: 2945; predictions: 26977; observations: 1786466.
- Matured sampled outcomes across 1/6/24/48h: 74225; gap abstentions: 29144. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 398 (sampled only; not a success-rate estimate).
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

**Writer:** 47259573653 · **Generation:** 2945 · **Legacy run:** 47259573653
**Main quote time:** 2026-12-04T03:34:37.579892+00:00 · **Legacy report time:** 2026-12-04T03:35:34.487420+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.09737 | 84.81 | +1.97% | 1.13x | STRONG 82/100 | HIGH 68/100 | Watch |
| 2 | LTC/USD ⭐ | 40.2 | 73.06 | +0.60% | 2.42x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ADA/USD ⭐ | 0.141235 | 60.60 | +0.55% | 1.14x | STRONG 75/100 | HIGH 62/100 | Watch |
| 4 | SUI/USD ⭐ | 0.6552 | 57.22 | +0.45% | 0.59x | MODERATE 69/100 | VERY_HIGH 70/100 | Watch |
| 5 | LINK/USD ⭐ | 8.63283 | 57.18 | +0.28% | 0.88x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 6 | XRP/USD | 0.8582 | 56.85 | +0.54% | 0.25x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 7 | HBAR/USD ⭐ | 0.05018 | 53.44 | +0.30% | 0.98x | MODERATE 67/100 | HIGH 62/100 | Watch |
| 8 | PEARL/USD | 1.5676 | 46.96 | +1.12% | 0.48x | MODERATE 48/100 | VERY_HIGH 76/100 | Watch |
| 9 | BILL/USD | 0.004452 | 44.88 | +1.28% | 1.03x | MODERATE 52/100 | VERY_HIGH 73/100 | Watch |
| 10 | POL/USD | 0.06846 | 44.72 | +0.44% | 1.82x | MODERATE 67/100 | HIGH 60/100 | Watch |
| 11 | TRUMP/USD | 0.8262 | 41.11 | -0.42% | 0.85x | WEAK 26/100 | HIGH 68/100 | Do nothing |
| 12 | AIOZ/USD | 0.06266 | 30.76 | +0.14% | 0.69x | WEAK 35/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.0972 | 83.47 | +1.15% | 1.44x | 53025 | STRONG 92/100 | HIGH 61/100 | Watch |
| 2 | SUI/USD ⭐ | 0.6552 | 64.90 | +1.03% | 1.81x | 27720 | STRONG 87/100 | HIGH 55/100 | Consider small entry |
| 3 | LUNA/USD | 4.18e-05 | 64.75 | +0.48% | 5.20x | 3213 | STRONG 72/100 | VERY_HIGH 82/100 | Watch |
| 4 | LTC/USD ⭐ | 40.19 | 61.18 | +0.95% | 5.79x | 21439 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 5 | SOL/USD | 68.81 | 54.70 | +0.86% | 1.19x | 102995 | MODERATE 62/100 | HIGH 62/100 | Watch |
| 6 | ADA/USD ⭐ | 0.141539 | 54.56 | +0.94% | 1.59x | 20082 | STRONG 82/100 | HIGH 55/100 | Consider small entry |
| 7 | LINK/USD ⭐ | 8.62571 | 51.67 | +0.67% | 2.28x | 18407 | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 8 | FET/USD | 0.1193 | 47.50 | +1.10% | 1.39x | 4632 | MODERATE 59/100 | HIGH 67/100 | Watch |
| 9 | HBAR/USD ⭐ | 0.0502 | 47.13 | +0.72% | 1.50x | 18954 | STRONG 79/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ALGO/USD, LTC/USD, ADA/USD, SUI/USD, LINK/USD, HBAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
