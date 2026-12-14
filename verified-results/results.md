# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T14:22:33.839282+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49307415717
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c4f879b4f72eed7fcf2681c60ad5e56a5b320d36 (atomic ledger/results publication)
**Ledger generation:** 4119 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 158.6712 | 92.643 | 95.679 | +7.01% | +0.72% | 0.34x | 8.0 | 2026-12-14T14:22:25.587167+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | HYPE/USD | 62.1 | 72.212 | 61.599 | +1.06% | -0.88% | 7.38x | 1.6 | 2026-12-14T14:22:25.587167+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 3 | MON/USD | 0.00741 | 63.933 | 70.779 | +9.62% | -0.41% | 0.52x | 27.0 | 2026-12-14T14:22:25.587167+00:00 | Not calibrated | WEAK 27/100 | EXTREME 88/100 | Do nothing | WATCH |
| 4 | CAP/USD | 0.132465 | 59.221 | 55.547 | +3.44% | +0.48% | 1.13x | 6.1 | 2026-12-14T14:22:25.587167+00:00 | Not calibrated | MODERATE 65/100 | HIGH 67/100 | Watch | WATCH |
| 5 | TRUMP/USD | 0.8012 | 57.084 | 69.594 | +9.35% | -1.63% | 0.56x | 18.8 | 2026-12-14T14:22:25.587167+00:00 | Not calibrated | WEAK 29/100 | EXTREME 91/100 | Do nothing | WATCH |
| 6 | UNI/USD | 3.9949 | 55.696 | 43.397 | +0.99% | -0.54% | 4.93x | 4.8 | 2026-12-14T14:22:25.587167+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 7 | SOL/USD | 57.65 | 55.188 | 56.814 | +0.38% | +0.05% | 0.81x | 1.7 | 2026-12-14T14:22:25.587167+00:00 | Not calibrated | MODERATE 48/100 | HIGH 62/100 | Watch | WATCH |
| 8 | TRX/USD | 0.278231 | 52.929 | 40.189 | +0.74% | +0.13% | 2.21x | 1.0 | 2026-12-14T14:22:25.587167+00:00 | Not calibrated | STRONG 71/100 | HIGH 60/100 | Watch | WATCH |
| 9 | CC/USD | 0.07187 | 51.010 | 48.031 | +2.48% | +0.01% | 1.29x | 5.6 | 2026-12-14T14:22:25.587167+00:00 | Not calibrated | MODERATE 51/100 | HIGH 60/100 | Watch | WATCH |
| 10 | ALGO/USD | 0.09325 | 28.996 | 37.544 | +0.32% | -0.51% | 0.40x | 8.6 | 2026-12-14T14:22:25.587167+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | DOT/USD | 0.5614 | 28.982 | 37.353 | +0.92% | -0.35% | 0.34x | 3.6 | 2026-12-14T14:22:25.587167+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 95.679 | 158.6712 | +0.72% | 0.34x |
| 2 | MON/USD | 70.779 | 0.00741 | -0.41% | 0.52x |
| 3 | TRUMP/USD | 69.594 | 0.8012 | -1.63% | 0.56x |
| 4 | HYPE/USD | 61.599 | 62.1 | -0.88% | 7.38x |
| 5 | SOL/USD | 56.814 | 57.65 | +0.05% | 0.81x |
| 6 | CAP/USD | 55.547 | 0.132465 | +0.48% | 1.13x |
| 7 | CC/USD | 48.031 | 0.07187 | +0.01% | 1.29x |
| 8 | UNI/USD | 43.397 | 3.9949 | -0.54% | 4.93x |
| 9 | TRX/USD | 40.189 | 0.278231 | +0.13% | 2.21x |
| 10 | ALGO/USD | 37.544 | 0.09325 | -0.51% | 0.40x |
| 11 | DOT/USD | 37.353 | 0.5614 | -0.35% | 0.34x |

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

- Persisted scans: 4119; predictions: 39600; observations: 2491994.
- Matured sampled outcomes across 1/6/24/48h: 117523; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49307415717 · **Generation:** 4119 · **Legacy run:** 49307415717
**Main quote time:** 2026-12-14T14:22:33.839282+00:00 · **Legacy report time:** 2026-12-14T14:23:30.682471+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 158.6712 | 92.64 | +0.72% | 0.34x | STRONG 76/100 | VERY_HIGH 70/100 | Watch |
| 2 | HYPE/USD | 62.1 | 72.21 | -0.88% | 7.38x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 3 | MON/USD | 0.00741 | 63.93 | -0.41% | 0.52x | WEAK 27/100 | EXTREME 88/100 | Do nothing |
| 4 | CAP/USD ⭐ | 0.132465 | 59.22 | +0.48% | 1.13x | STRONG 75/100 | HIGH 67/100 | Watch |
| 5 | TRUMP/USD | 0.8012 | 57.08 | -1.63% | 0.56x | WEAK 29/100 | EXTREME 91/100 | Do nothing |
| 6 | UNI/USD | 3.9949 | 55.70 | -0.54% | 4.93x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 7 | SOL/USD | 57.65 | 55.19 | +0.05% | 0.81x | MODERATE 48/100 | HIGH 62/100 | Watch |
| 8 | TRX/USD | 0.278231 | 52.93 | +0.13% | 2.21x | STRONG 71/100 | HIGH 60/100 | Watch |
| 9 | CC/USD | 0.07187 | 51.01 | +0.01% | 1.29x | MODERATE 51/100 | HIGH 60/100 | Watch |
| 10 | ALGO/USD | 0.09325 | 29.00 | -0.51% | 0.40x | WEAK 19/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | DOT/USD | 0.5614 | 28.98 | -0.35% | 0.34x | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MOG/USD | 6.011e-08 | 80.82 | +0.82% | 7.16x | 2499 | STRONG 80/100 | VERY_HIGH 82/100 | Watch |
| 2 | CAP/USD ⭐ | 0.132008 | 63.67 | +0.48% | 1.13x | 6670 | MODERATE 67/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** CAP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
