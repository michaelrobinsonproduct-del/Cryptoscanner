# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T17:40:00.728221+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48837784452
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** bdfca40804459fd5dd152d76dd73a2f573aeb08f (atomic ledger/results publication)
**Ledger generation:** 3816 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 600; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 39.29 | 95.133 | 96.182 | +9.05% | -0.64% | 1.21x | 7.6 | 2026-12-11T17:39:53.687257+00:00 | Not calibrated | MODERATE 58/100 | HIGH 68/100 | Watch | WATCH |
| 2 | XLM/USD | 0.122163 | 88.338 | 75.275 | +4.15% | +0.31% | 2.15x | 4.8 | 2026-12-11T17:39:53.687257+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ALGO/USD | 0.10212 | 86.329 | 90.896 | +5.76% | +0.41% | 0.34x | 8.8 | 2026-12-11T17:39:53.687257+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | PIEVERSE/USD | 4.609 | 76.901 | 64.224 | +5.19% | -0.46% | 3.48x | 10.6 | 2026-12-11T17:39:53.687257+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 5 | TRUST/USD | 0.07932 | 75.537 | 67.369 | +6.00% | -1.06% | 2.35x | 25.2 | 2026-12-11T17:39:53.687257+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 77/100 | Watch | WATCH |
| 6 | GRASS/USD | 0.3209 | 72.667 | 72.942 | +5.59% | -0.19% | 1.07x | 12.4 | 2026-12-11T17:39:53.687257+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 7 | PONS/USD | 0.1169 | 64.782 | 67.589 | +10.70% | +0.17% | 0.63x | 17.1 | 2026-12-11T17:39:53.687257+00:00 | Not calibrated | MODERATE 47/100 | EXTREME 88/100 | Do nothing | WATCH |
| 8 | SUI/USD | 0.5768 | 56.778 | 61.368 | +1.16% | +0.28% | 0.40x | 3.5 | 2026-12-11T17:39:53.687257+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | TAO/USD | 146.2432 | 56.525 | 56.405 | +1.09% | +0.53% | 0.75x | 5.2 | 2026-12-11T17:39:53.687257+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | DOT/USD | 0.5524 | 54.203 | 58.685 | +3.62% | +0.07% | 0.52x | 1.8 | 2026-12-11T17:39:53.687257+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 11 | ADA/USD | 0.124997 | 50.612 | 48.663 | +0.58% | -0.03% | 1.21x | 2.8 | 2026-12-11T17:39:53.687257+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 12 | UNI/USD | 3.7562 | 36.519 | 38.543 | +0.72% | -0.20% | 0.90x | 5.1 | 2026-12-11T17:39:53.687257+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LTC/USD | 96.182 | 39.29 | -0.64% | 1.21x |
| 2 | ALGO/USD | 90.896 | 0.10212 | +0.41% | 0.34x |
| 3 | XLM/USD | 75.275 | 0.122163 | +0.31% | 2.15x |
| 4 | GRASS/USD | 72.942 | 0.3209 | -0.19% | 1.07x |
| 5 | PONS/USD | 67.589 | 0.1169 | +0.17% | 0.63x |
| 6 | TRUST/USD | 67.369 | 0.07932 | -1.06% | 2.35x |
| 7 | PIEVERSE/USD | 64.224 | 4.609 | -0.46% | 3.48x |
| 8 | SUI/USD | 61.368 | 0.5768 | +0.28% | 0.40x |
| 9 | DOT/USD | 58.685 | 0.5524 | +0.07% | 0.52x |
| 10 | TAO/USD | 56.405 | 146.2432 | +0.53% | 0.75x |
| 11 | ADA/USD | 48.663 | 0.124997 | -0.03% | 1.21x |
| 12 | UNI/USD | 38.543 | 3.7562 | -0.20% | 0.90x |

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

- Persisted scans: 3816; predictions: 36043; observations: 2309734.
- Matured sampled outcomes across 1/6/24/48h: 103314; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 709 (sampled only; not a success-rate estimate).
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

**Writer:** 48837784452 · **Generation:** 3816 · **Legacy run:** 48837784452
**Main quote time:** 2026-12-11T17:40:00.728221+00:00 · **Legacy report time:** 2026-12-11T17:40:34.030325+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD | 39.29 | 95.13 | -0.64% | 1.21x | MODERATE 58/100 | HIGH 68/100 | Watch |
| 2 | XLM/USD | 0.122163 | 88.34 | +0.31% | 2.15x | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 3 | ALGO/USD | 0.10212 | 86.33 | +0.41% | 0.34x | STRONG 73/100 | VERY_HIGH 70/100 | Watch |
| 4 | PIEVERSE/USD ⭐ | 4.609 | 76.90 | -0.46% | 3.48x | STRONG 73/100 | VERY_HIGH 72/100 | Watch |
| 5 | TRUST/USD | 0.07932 | 75.54 | -1.06% | 2.35x | MODERATE 58/100 | VERY_HIGH 77/100 | Watch |
| 6 | GRASS/USD ⭐ | 0.3209 | 72.67 | -0.19% | 1.07x | MODERATE 51/100 | VERY_HIGH 74/100 | Watch |
| 7 | PONS/USD | 0.1169 | 64.78 | +0.17% | 0.63x | MODERATE 47/100 | EXTREME 88/100 | Do nothing |
| 8 | SUI/USD | 0.5768 | 56.78 | +0.28% | 0.40x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 9 | TAO/USD | 146.2432 | 56.53 | +0.53% | 0.75x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 10 | DOT/USD | 0.5524 | 54.20 | +0.07% | 0.52x | MODERATE 47/100 | VERY_HIGH 75/100 | Watch |
| 11 | ADA/USD | 0.124997 | 50.61 | -0.03% | 1.21x | WEAK 35/100 | HIGH 68/100 | Watch |
| 12 | UNI/USD | 3.7562 | 36.52 | -0.20% | 0.90x | WEAK 23/100 | VERY_HIGH 73/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | GRASS/USD ⭐ | 0.3209 | 80.18 | +1.20% | 1.15x | 3231 | STRONG 80/100 | HIGH 68/100 | Watch |
| 2 | PIEVERSE/USD ⭐ | 4.5896 | 65.96 | +0.17% | 1.44x | 1649 | MODERATE 63/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** PIEVERSE/USD, GRASS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
