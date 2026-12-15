# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T15:18:34.360193+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49573215206
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4ed7d7c4d6e645ec5ba537500f1253203ca1d84f (atomic ledger/results publication)
**Ledger generation:** 4260 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 593; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09931 | 97.379 | 93.456 | +9.13% | +1.27% | 0.76x | 13.1 | 2026-12-15T15:18:25.958467+00:00 | Not calibrated | STRONG 74/100 | HIGH 68/100 | Watch | WATCH |
| 2 | STRK/USD | 0.04456 | 89.995 | 67.196 | +5.27% | +2.64% | 1.96x | 29.0 | 2026-12-15T15:18:25.958467+00:00 | Not calibrated | STRONG 80/100 | HIGH 67/100 | Consider small entry | WATCH |
| 3 | CC/USD | 0.07274 | 75.871 | 63.634 | +3.99% | -0.55% | 4.21x | 6.9 | 2026-12-15T15:18:25.958467+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 4 | PEARL/USD | 1.5375 | 61.130 | 67.354 | +5.72% | -0.36% | 0.56x | 17.6 | 2026-12-15T15:18:25.958467+00:00 | Not calibrated | WEAK 31/100 | EXTREME 87/100 | Do nothing | WATCH |
| 5 | INJ/USD | 4.725 | 58.696 | 54.524 | +2.21% | -0.98% | 1.91x | 6.3 | 2026-12-15T15:18:25.958467+00:00 | Not calibrated | MODERATE 49/100 | HIGH 61/100 | Watch | WATCH |
| 6 | QNT/USD | 114.75 | 57.179 | 65.862 | +3.20% | -1.41% | 0.84x | 7.8 | 2026-12-15T15:18:25.958467+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 7 | XAUT/USD | 3681.9 | 56.691 | 42.031 | +0.96% | -0.07% | 4.12x | 0.3 | 2026-12-15T15:18:25.958467+00:00 | Not calibrated | MODERATE 58/100 | HIGH 66/100 | Watch | WATCH |
| 8 | VVV/USD | 21.62 | 54.070 | 46.657 | +0.46% | -1.52% | 46.70x | 3.2 | 2026-12-15T15:18:25.958467+00:00 | Not calibrated | MODERATE 57/100 | HIGH 65/100 | Do nothing | WATCH |
| 9 | NIGHT/USD | 0.03472 | 52.775 | 54.309 | +0.90% | -1.78% | 1.74x | 2.9 | 2026-12-15T15:18:25.958467+00:00 | Not calibrated | MODERATE 46/100 | HIGH 65/100 | Do nothing | WATCH |
| 10 | MON/USD | 0.00761 | 51.790 | 60.170 | +4.68% | -0.78% | 0.55x | 26.3 | 2026-12-15T15:18:25.958467+00:00 | Not calibrated | WEAK 21/100 | EXTREME 88/100 | Do nothing | WATCH |
| 11 | UNI/USD | 3.8037 | 51.689 | 41.855 | +0.29% | -1.03% | 2.52x | 7.1 | 2026-12-15T15:18:25.958467+00:00 | Not calibrated | MODERATE 56/100 | HIGH 65/100 | Watch | WATCH |
| 12 | PONS/USD | 0.1403 | 51.492 | 56.325 | +4.62% | -0.64% | 0.84x | 14.3 | 2026-12-15T15:18:25.958467+00:00 | Not calibrated | WEAK 26/100 | EXTREME 86/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 93.456 | 0.09931 | +1.27% | 0.76x |
| 2 | PEARL/USD | 67.354 | 1.5375 | -0.36% | 0.56x |
| 3 | STRK/USD | 67.196 | 0.04456 | +2.64% | 1.96x |
| 4 | QNT/USD | 65.862 | 114.75 | -1.41% | 0.84x |
| 5 | CC/USD | 63.634 | 0.07274 | -0.55% | 4.21x |
| 6 | MON/USD | 60.170 | 0.00761 | -0.78% | 0.55x |
| 7 | PONS/USD | 56.325 | 0.1403 | -0.64% | 0.84x |
| 8 | INJ/USD | 54.524 | 4.725 | -0.98% | 1.91x |
| 9 | NIGHT/USD | 54.309 | 0.03472 | -1.78% | 1.74x |
| 10 | VVV/USD | 46.657 | 21.62 | -1.52% | 46.70x |
| 11 | XAUT/USD | 42.031 | 3681.9 | -0.07% | 4.12x |
| 12 | UNI/USD | 41.855 | 3.8037 | -1.03% | 2.52x |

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

- Persisted scans: 4260; predictions: 41032; observations: 2576461.
- Matured sampled outcomes across 1/6/24/48h: 121805; gap abstentions: 37715. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49573215206 · **Generation:** 4260 · **Legacy run:** 49573215206
**Main quote time:** 2026-12-15T15:18:34.360193+00:00 · **Legacy report time:** 2026-12-15T15:18:58.174741+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.09931 | 97.38 | +1.27% | 0.76x | STRONG 74/100 | HIGH 68/100 | Watch |
| 2 | STRK/USD ⭐ | 0.04456 | 89.99 | +2.64% | 1.96x | STRONG 90/100 | HIGH 67/100 | Consider small entry |
| 3 | CC/USD | 0.07274 | 75.87 | -0.55% | 4.21x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 4 | PEARL/USD | 1.5375 | 61.13 | -0.36% | 0.56x | WEAK 31/100 | EXTREME 87/100 | Do nothing |
| 5 | INJ/USD | 4.725 | 58.70 | -0.98% | 1.91x | MODERATE 49/100 | HIGH 61/100 | Watch |
| 6 | QNT/USD | 114.75 | 57.18 | -1.41% | 0.84x | WEAK 34/100 | VERY_HIGH 72/100 | Do nothing |
| 7 | XAUT/USD | 3681.9 | 56.69 | -0.07% | 4.12x | MODERATE 58/100 | HIGH 66/100 | Watch |
| 8 | VVV/USD | 21.62 | 54.07 | -1.52% | 46.70x | MODERATE 57/100 | HIGH 65/100 | Do nothing |
| 9 | NIGHT/USD | 0.03472 | 52.77 | -1.78% | 1.74x | MODERATE 46/100 | HIGH 65/100 | Do nothing |
| 10 | MON/USD | 0.00761 | 51.79 | -0.78% | 0.55x | WEAK 21/100 | EXTREME 88/100 | Do nothing |
| 11 | UNI/USD | 3.8037 | 51.69 | -1.03% | 2.52x | MODERATE 56/100 | HIGH 65/100 | Watch |
| 12 | PONS/USD | 0.1403 | 51.49 | -0.64% | 0.84x | WEAK 26/100 | EXTREME 86/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.04456 | 90.65 | +2.64% | 1.96x | 9241 | STRONG 90/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** STRK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
