# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T14:51:46.883091+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49313686538
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** fa823a4c3c1740a41f78e2c2442af1889ead8c53 (atomic ledger/results publication)
**Ledger generation:** 4122 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 158.2301 | 96.453 | 96.989 | +6.72% | +0.18% | 0.85x | 6.0 | 2026-12-14T14:51:39.690968+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 2 | MON/USD | 0.00736 | 83.184 | 70.894 | +8.88% | -0.54% | 9.95x | 27.2 | 2026-12-14T14:51:39.690968+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | TRUMP/USD | 0.8139 | 80.323 | 73.580 | +11.08% | +0.69% | 1.33x | 11.1 | 2026-12-14T14:51:39.690968+00:00 | Not calibrated | STRONG 80/100 | HIGH 66/100 | Watch | WATCH |
| 4 | MORPHO/USD | 1.36119 | 76.248 | 57.001 | +3.86% | +0.85% | 5.37x | 2.2 | 2026-12-14T14:51:39.690968+00:00 | Not calibrated | STRONG 93/100 | HIGH 67/100 | Consider small entry | WATCH |
| 5 | HYPE/USD | 62.61 | 63.128 | 65.817 | +1.89% | +0.42% | 0.52x | 4.8 | 2026-12-14T14:51:39.690968+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | UNI/USD | 4.0119 | 60.736 | 46.333 | +1.42% | -0.12% | 3.40x | 5.7 | 2026-12-14T14:51:39.690968+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 7 | CC/USD | 0.072 | 59.066 | 48.195 | +2.67% | +0.38% | 1.90x | 8.3 | 2026-12-14T14:51:39.690968+00:00 | Not calibrated | STRONG 75/100 | HIGH 60/100 | Watch | WATCH |
| 8 | WLD/USD | 0.2087 | 52.760 | 37.760 | +1.02% | +0.00% | 14.28x | 4.8 | 2026-12-14T14:51:39.690968+00:00 | Not calibrated | STRONG 71/100 | HIGH 60/100 | Watch | WATCH |
| 9 | TRX/USD | 0.278453 | 47.463 | 40.969 | +0.82% | +0.18% | 1.56x | 1.4 | 2026-12-14T14:51:39.690968+00:00 | Not calibrated | MODERATE 59/100 | HIGH 60/100 | Watch | WATCH |
| 10 | HBAR/USD | 0.0476 | 43.855 | 36.235 | +0.83% | +0.15% | 1.69x | 4.2 | 2026-12-14T14:51:39.690968+00:00 | Not calibrated | MODERATE 57/100 | HIGH 60/100 | Watch | WATCH |
| 11 | DOT/USD | 0.5636 | 39.416 | 39.252 | +1.31% | +0.27% | 0.88x | 5.3 | 2026-12-14T14:51:39.690968+00:00 | Not calibrated | MODERATE 50/100 | HIGH 67/100 | Watch | WATCH |
| 12 | ALGO/USD | 0.0933 | 38.078 | 37.625 | +0.38% | -0.33% | 1.21x | 8.6 | 2026-12-14T14:51:39.690968+00:00 | Not calibrated | WEAK 29/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 96.989 | 158.2301 | +0.18% | 0.85x |
| 2 | TRUMP/USD | 73.580 | 0.8139 | +0.69% | 1.33x |
| 3 | MON/USD | 70.894 | 0.00736 | -0.54% | 9.95x |
| 4 | HYPE/USD | 65.817 | 62.61 | +0.42% | 0.52x |
| 5 | MORPHO/USD | 57.001 | 1.36119 | +0.85% | 5.37x |
| 6 | CC/USD | 48.195 | 0.072 | +0.38% | 1.90x |
| 7 | UNI/USD | 46.333 | 4.0119 | -0.12% | 3.40x |
| 8 | TRX/USD | 40.969 | 0.278453 | +0.18% | 1.56x |
| 9 | DOT/USD | 39.252 | 0.5636 | +0.27% | 0.88x |
| 10 | WLD/USD | 37.760 | 0.2087 | +0.00% | 14.28x |
| 11 | ALGO/USD | 37.625 | 0.0933 | -0.33% | 1.21x |
| 12 | HBAR/USD | 36.235 | 0.0476 | +0.15% | 1.69x |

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

- Persisted scans: 4122; predictions: 39636; observations: 2493799.
- Matured sampled outcomes across 1/6/24/48h: 117631; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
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

**Writer:** 49313686538 · **Generation:** 4122 · **Legacy run:** 49313686538
**Main quote time:** 2026-12-14T14:51:46.883091+00:00 · **Legacy report time:** 2026-12-14T14:52:28.678623+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 158.2301 | 96.45 | +0.18% | 0.85x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 2 | MON/USD | 0.00736 | 83.18 | -0.54% | 9.95x | MODERATE 62/100 | VERY_HIGH 73/100 | Watch |
| 3 | TRUMP/USD ⭐ | 0.8139 | 80.32 | +0.69% | 1.33x | STRONG 90/100 | HIGH 66/100 | Watch |
| 4 | MORPHO/USD ⭐ | 1.36119 | 76.25 | +0.85% | 5.37x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 5 | HYPE/USD | 62.61 | 63.13 | +0.42% | 0.52x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 6 | UNI/USD | 4.0119 | 60.74 | -0.12% | 3.40x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 7 | CC/USD ⭐ | 0.072 | 59.07 | +0.38% | 1.90x | STRONG 85/100 | HIGH 60/100 | Consider small entry |
| 8 | WLD/USD | 0.2087 | 52.76 | +0.00% | 14.28x | STRONG 71/100 | HIGH 60/100 | Watch |
| 9 | TRX/USD | 0.278453 | 47.46 | +0.18% | 1.56x | MODERATE 59/100 | HIGH 60/100 | Watch |
| 10 | HBAR/USD | 0.0476 | 43.85 | +0.15% | 1.69x | MODERATE 57/100 | HIGH 60/100 | Watch |
| 11 | DOT/USD | 0.5636 | 39.42 | +0.27% | 0.88x | MODERATE 50/100 | HIGH 67/100 | Watch |
| 12 | ALGO/USD | 0.0933 | 38.08 | -0.33% | 1.21x | WEAK 29/100 | HIGH 68/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRUMP/USD ⭐ | 0.8093 | 75.86 | +0.69% | 1.33x | 3064 | STRONG 83/100 | VERY_HIGH 72/100 | Watch |
| 2 | MORPHO/USD ⭐ | 1.36277 | 74.49 | +0.85% | 5.37x | 1697 | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 3 | CC/USD ⭐ | 0.07197 | 60.43 | +0.38% | 1.90x | 3191 | STRONG 85/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** TRUMP/USD, MORPHO/USD, CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
