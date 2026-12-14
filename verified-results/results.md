# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T14:42:43.951347+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49311583101
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2a5c9b795870c23a3f78d1c3322819669da5813a (atomic ledger/results publication)
**Ledger generation:** 4121 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 158.37 | 92.991 | 94.143 | +6.81% | +1.15% | 0.31x | 11.7 | 2026-12-14T14:42:37.367975+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | MON/USD | 0.00734 | 83.090 | 70.804 | +8.58% | -0.54% | 6.92x | 27.3 | 2026-12-14T14:42:37.367975+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | TRUMP/USD | 0.8145 | 82.004 | 71.123 | +11.16% | +0.75% | 1.71x | 16.0 | 2026-12-14T14:42:37.367975+00:00 | Not calibrated | STRONG 81/100 | HIGH 66/100 | Consider small entry | WATCH |
| 4 | HYPE/USD | 62.67 | 68.561 | 68.099 | +1.99% | +1.08% | 0.51x | 1.6 | 2026-12-14T14:42:37.367975+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | UNI/USD | 4.0194 | 65.727 | 47.636 | +1.61% | +0.62% | 2.79x | 5.7 | 2026-12-14T14:42:37.367975+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 6 | MORPHO/USD | 1.35522 | 60.144 | 50.818 | +3.41% | +0.18% | 1.84x | 8.2 | 2026-12-14T14:42:37.367975+00:00 | Not calibrated | MODERATE 65/100 | HIGH 67/100 | Watch | WATCH |
| 7 | WLD/USD | 0.2087 | 56.260 | 37.884 | +1.02% | +0.68% | 10.25x | 4.8 | 2026-12-14T14:42:37.367975+00:00 | Not calibrated | STRONG 83/100 | HIGH 60/100 | Watch | WATCH |
| 8 | HBAR/USD | 0.04758 | 49.962 | 35.921 | +0.78% | +0.04% | 2.38x | 4.2 | 2026-12-14T14:42:37.367975+00:00 | Not calibrated | STRONG 70/100 | HIGH 60/100 | Watch | WATCH |
| 9 | TRX/USD | 0.278133 | 46.288 | 39.881 | +0.70% | -0.06% | 1.67x | 1.4 | 2026-12-14T14:42:37.367975+00:00 | Not calibrated | WEAK 43/100 | HIGH 66/100 | Watch | WATCH |
| 10 | CC/USD | 0.07198 | 46.164 | 49.214 | +2.64% | +0.18% | 0.60x | 5.6 | 2026-12-14T14:42:37.367975+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 11 | SUI/USD | 0.5791 | 34.235 | 41.049 | +0.33% | +0.49% | 0.08x | 3.5 | 2026-12-14T14:42:37.367975+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | DOT/USD | 0.5633 | 34.209 | 39.764 | +1.26% | +0.41% | 0.24x | 3.6 | 2026-12-14T14:42:37.367975+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 94.143 | 158.37 | +1.15% | 0.31x |
| 2 | TRUMP/USD | 71.123 | 0.8145 | +0.75% | 1.71x |
| 3 | MON/USD | 70.804 | 0.00734 | -0.54% | 6.92x |
| 4 | HYPE/USD | 68.099 | 62.67 | +1.08% | 0.51x |
| 5 | MORPHO/USD | 50.818 | 1.35522 | +0.18% | 1.84x |
| 6 | CC/USD | 49.214 | 0.07198 | +0.18% | 0.60x |
| 7 | UNI/USD | 47.636 | 4.0194 | +0.62% | 2.79x |
| 8 | SUI/USD | 41.049 | 0.5791 | +0.49% | 0.08x |
| 9 | TRX/USD | 39.881 | 0.278133 | -0.06% | 1.67x |
| 10 | DOT/USD | 39.764 | 0.5633 | +0.41% | 0.24x |
| 11 | WLD/USD | 37.884 | 0.2087 | +0.68% | 10.25x |
| 12 | HBAR/USD | 35.921 | 0.04758 | +0.04% | 2.38x |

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

- Persisted scans: 4121; predictions: 39624; observations: 2493198.
- Matured sampled outcomes across 1/6/24/48h: 117595; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49311583101 · **Generation:** 4121 · **Legacy run:** 49311583101
**Main quote time:** 2026-12-14T14:42:43.951347+00:00 · **Legacy report time:** 2026-12-14T14:43:42.003176+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 158.37 | 92.99 | +1.15% | 0.31x | STRONG 71/100 | VERY_HIGH 76/100 | Watch |
| 2 | MON/USD | 0.00734 | 83.09 | -0.54% | 6.92x | MODERATE 62/100 | VERY_HIGH 73/100 | Watch |
| 3 | TRUMP/USD ⭐ | 0.8145 | 82.00 | +0.75% | 1.71x | STRONG 91/100 | HIGH 66/100 | Consider small entry |
| 4 | HYPE/USD | 62.67 | 68.56 | +1.08% | 0.51x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 5 | UNI/USD | 4.0194 | 65.73 | +0.62% | 2.79x | STRONG 88/100 | HIGH 55/100 | Watch |
| 6 | MORPHO/USD ⭐ | 1.35522 | 60.14 | +0.18% | 1.84x | STRONG 75/100 | HIGH 67/100 | Watch |
| 7 | WLD/USD | 0.2087 | 56.26 | +0.68% | 10.25x | STRONG 83/100 | HIGH 60/100 | Watch |
| 8 | HBAR/USD | 0.04758 | 49.96 | +0.04% | 2.38x | STRONG 70/100 | HIGH 60/100 | Watch |
| 9 | TRX/USD | 0.278133 | 46.29 | -0.06% | 1.67x | WEAK 43/100 | HIGH 66/100 | Watch |
| 10 | CC/USD | 0.07198 | 46.16 | +0.18% | 0.60x | WEAK 43/100 | VERY_HIGH 75/100 | Watch |
| 11 | SUI/USD | 0.5791 | 34.24 | +0.49% | 0.08x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 12 | DOT/USD | 0.5633 | 34.21 | +0.41% | 0.24x | MODERATE 47/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRUMP/USD ⭐ | 0.8124 | 77.57 | +0.75% | 1.71x | 3021 | STRONG 84/100 | VERY_HIGH 72/100 | Watch |
| 2 | MOG/USD | 6.015e-08 | 75.89 | +0.92% | 1.69x | 2499 | MODERATE 68/100 | VERY_HIGH 82/100 | Watch |
| 3 | USELESS/USD | 0.0812 | 64.35 | +0.77% | 6.98x | 1652 | STRONG 82/100 | HIGH 66/100 | Watch |
| 4 | MORPHO/USD ⭐ | 1.35694 | 61.25 | +0.18% | 1.84x | 1708 | STRONG 76/100 | HIGH 67/100 | Watch |

**Same-run overlap:** TRUMP/USD, MORPHO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
