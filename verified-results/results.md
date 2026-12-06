# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T13:46:41.423803+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47656739925
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 684e1d752aed159483e0bd86f2ee43a32185043c (atomic ledger/results publication)
**Ledger generation:** 3252 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XDG/USD | 0.0477329 | 92.517 | 99.990 | +7.29% | -1.28% | 0.89x | 0.0 | 2026-12-06T13:46:33.973327+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 2 | STRK/USD | 0.06889 | 92.346 | 84.758 | +8.44% | +1.17% | 1.18x | 30.5 | 2026-12-06T13:46:33.973327+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 3 | XBT/USD | 45953.7 | 90.921 | 99.989 | +6.80% | -1.29% | 0.74x | 0.0 | 2026-12-06T13:46:33.973327+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 4 | INJ/USD | 5.395 | 90.317 | 98.146 | +10.58% | -0.20% | 0.32x | 3.7 | 2026-12-06T13:46:33.973327+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | TAO/USD | 153.3814 | 90.292 | 94.145 | +6.42% | -0.60% | 0.91x | 11.6 | 2026-12-06T13:46:33.973327+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 6 | SOL/USD | 60.4 | 89.882 | 99.172 | +6.81% | -1.10% | 0.62x | 1.7 | 2026-12-06T13:46:33.973327+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 7 | UNI/USD | 3.9867 | 89.050 | 96.865 | +6.46% | -0.57% | 0.50x | 6.3 | 2026-12-06T13:46:33.973327+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | ETH/USD | 1415.06 | 88.407 | 98.092 | +6.56% | -0.88% | 0.47x | 3.8 | 2026-12-06T13:46:33.973327+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | SUI/USD | 0.59 | 88.023 | 89.490 | +5.17% | -0.66% | 1.18x | 3.4 | 2026-12-06T13:46:33.973327+00:00 | Not calibrated | MODERATE 54/100 | HIGH 68/100 | Watch | WATCH |
| 10 | HYPE/USD | 61.98 | 81.205 | 92.124 | +5.53% | -1.23% | 0.52x | 3.2 | 2026-12-06T13:46:33.973327+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 11 | BCH/USD | 174.58 | 75.731 | 86.830 | +10.59% | -0.78% | 0.28x | 7.5 | 2026-12-06T13:46:33.973327+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | XRP/USD | 0.76852 | 74.190 | 84.338 | +4.27% | -1.01% | 0.49x | 1.0 | 2026-12-06T13:46:33.973327+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 80/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XDG/USD | 99.990 | 0.0477329 | -1.28% | 0.89x |
| 2 | XBT/USD | 99.989 | 45953.7 | -1.29% | 0.74x |
| 3 | SOL/USD | 99.172 | 60.4 | -1.10% | 0.62x |
| 4 | INJ/USD | 98.146 | 5.395 | -0.20% | 0.32x |
| 5 | ETH/USD | 98.092 | 1415.06 | -0.88% | 0.47x |
| 6 | UNI/USD | 96.865 | 3.9867 | -0.57% | 0.50x |
| 7 | TAO/USD | 94.145 | 153.3814 | -0.60% | 0.91x |
| 8 | HYPE/USD | 92.124 | 61.98 | -1.23% | 0.52x |
| 9 | SUI/USD | 89.490 | 0.59 | -0.66% | 1.18x |
| 10 | BCH/USD | 86.830 | 174.58 | -0.78% | 0.28x |
| 11 | STRK/USD | 84.758 | 0.06889 | +1.17% | 1.18x |
| 12 | XRP/USD | 84.338 | 0.76852 | -1.01% | 0.49x |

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

- Persisted scans: 3252; predictions: 29985; observations: 1972310.
- Matured sampled outcomes across 1/6/24/48h: 84114; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 531 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47656739925 · **Generation:** 3252 · **Legacy run:** 47656739925
**Main quote time:** 2026-12-06T13:46:41.423803+00:00 · **Legacy report time:** 2026-12-06T13:47:11.409459+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD | 0.0477329 | 92.52 | -1.28% | 0.89x | MODERATE 51/100 | VERY_HIGH 72/100 | Do nothing |
| 2 | STRK/USD ⭐ | 0.06889 | 92.35 | +1.17% | 1.18x | STRONG 81/100 | VERY_HIGH 74/100 | Watch |
| 3 | XBT/USD | 45953.7 | 90.92 | -1.29% | 0.74x | MODERATE 50/100 | VERY_HIGH 80/100 | Do nothing |
| 4 | INJ/USD | 5.395 | 90.32 | -0.20% | 0.32x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 5 | TAO/USD | 153.3814 | 90.29 | -0.60% | 0.91x | MODERATE 45/100 | VERY_HIGH 74/100 | Watch |
| 6 | SOL/USD | 60.4 | 89.88 | -1.10% | 0.62x | MODERATE 50/100 | VERY_HIGH 80/100 | Watch |
| 7 | UNI/USD | 3.9867 | 89.05 | -0.57% | 0.50x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 8 | ETH/USD | 1415.06 | 88.41 | -0.88% | 0.47x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 9 | SUI/USD | 0.59 | 88.02 | -0.66% | 1.18x | MODERATE 54/100 | HIGH 68/100 | Watch |
| 10 | HYPE/USD | 61.98 | 81.21 | -1.23% | 0.52x | MODERATE 46/100 | VERY_HIGH 80/100 | Do nothing |
| 11 | BCH/USD | 174.58 | 75.73 | -0.78% | 0.28x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 12 | XRP/USD | 0.76852 | 74.19 | -1.01% | 0.49x | WEAK 42/100 | VERY_HIGH 80/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.06934 | 89.20 | +1.17% | 1.18x | 33332 | STRONG 80/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** STRK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
