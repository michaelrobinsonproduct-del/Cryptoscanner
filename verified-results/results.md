# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T17:22:32.461693+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49346218401
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 29e50cef865991692d6fa5d3a864701458100e69 (atomic ledger/results publication)
**Ledger generation:** 4137 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 62.07 | 76.740 | 61.257 | +1.01% | +0.10% | 3.56x | 1.6 | 2026-12-14T17:22:25.987093+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 2 | MON/USD | 0.00741 | 74.209 | 79.038 | +9.62% | -0.40% | 0.72x | 13.5 | 2026-12-14T17:22:25.987093+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | TRUMP/USD | 0.7702 | 66.736 | 64.940 | +5.12% | -0.40% | 1.38x | 10.4 | 2026-12-14T17:22:25.987093+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 4 | TAO/USD | 152.0367 | 63.431 | 67.617 | +2.54% | -0.78% | 0.97x | 10.3 | 2026-12-14T17:22:25.987093+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 5 | FIGHT/USD | 0.04145 | 61.651 | 65.144 | +9.60% | +0.17% | 0.57x | 26.6 | 2026-12-14T17:22:25.987093+00:00 | Not calibrated | WEAK 41/100 | EXTREME 87/100 | Do nothing | WATCH |
| 6 | ARB/USD | 0.101 | 59.964 | 46.444 | +2.33% | -0.30% | 5.19x | 9.9 | 2026-12-14T17:22:25.987093+00:00 | Not calibrated | MODERATE 60/100 | HIGH 66/100 | Watch | WATCH |
| 7 | SAPIEN/USD | 0.03927 | 55.720 | 69.369 | +9.17% | -1.84% | 0.55x | 15.3 | 2026-12-14T17:22:25.987093+00:00 | Not calibrated | WEAK 28/100 | EXTREME 91/100 | Do nothing | WATCH |
| 8 | TRX/USD | 0.277782 | 55.253 | 40.629 | +0.57% | -0.08% | 3.19x | 1.5 | 2026-12-14T17:22:25.987093+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 9 | XDC/USD | 0.0245 | 47.805 | 40.625 | +2.38% | -0.29% | 1.86x | 16.3 | 2026-12-14T17:22:25.987093+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 10 | STRK/USD | 0.03911 | 37.145 | 44.553 | +1.82% | -0.26% | 0.39x | 12.8 | 2026-12-14T17:22:25.987093+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 11 | MORPHO/USD | 1.33914 | 36.636 | 45.158 | +2.18% | -0.33% | 0.31x | 3.3 | 2026-12-14T17:22:25.987093+00:00 | Not calibrated | WEAK 23/100 | EXTREME 88/100 | Do nothing | WATCH |
| 12 | XPL/USD | 0.02651 | 33.649 | 35.965 | +0.84% | -0.38% | 0.96x | 7.6 | 2026-12-14T17:22:25.987093+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 79.038 | 0.00741 | -0.40% | 0.72x |
| 2 | SAPIEN/USD | 69.369 | 0.03927 | -1.84% | 0.55x |
| 3 | TAO/USD | 67.617 | 152.0367 | -0.78% | 0.97x |
| 4 | FIGHT/USD | 65.144 | 0.04145 | +0.17% | 0.57x |
| 5 | TRUMP/USD | 64.940 | 0.7702 | -0.40% | 1.38x |
| 6 | HYPE/USD | 61.257 | 62.07 | +0.10% | 3.56x |
| 7 | ARB/USD | 46.444 | 0.101 | -0.30% | 5.19x |
| 8 | MORPHO/USD | 45.158 | 1.33914 | -0.33% | 0.31x |
| 9 | STRK/USD | 44.553 | 0.03911 | -0.26% | 0.39x |
| 10 | TRX/USD | 40.629 | 0.277782 | -0.08% | 3.19x |
| 11 | XDC/USD | 40.625 | 0.0245 | -0.29% | 1.86x |
| 12 | XPL/USD | 35.965 | 0.02651 | -0.38% | 0.96x |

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

- Persisted scans: 4137; predictions: 39816; observations: 2502829.
- Matured sampled outcomes across 1/6/24/48h: 118220; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 49346218401 · **Generation:** 4137 · **Legacy run:** 49346218401
**Main quote time:** 2026-12-14T17:22:32.461693+00:00 · **Legacy report time:** 2026-12-14T17:23:00.477212+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 62.07 | 76.74 | +0.10% | 3.56x | STRONG 93/100 | HIGH 55/100 | Watch |
| 2 | MON/USD | 0.00741 | 74.21 | -0.40% | 0.72x | WEAK 37/100 | VERY_HIGH 82/100 | Watch |
| 3 | TRUMP/USD | 0.7702 | 66.74 | -0.40% | 1.38x | MODERATE 48/100 | VERY_HIGH 72/100 | Watch |
| 4 | TAO/USD | 152.0367 | 63.43 | -0.78% | 0.97x | WEAK 32/100 | VERY_HIGH 74/100 | Do nothing |
| 5 | FIGHT/USD | 0.04145 | 61.65 | +0.17% | 0.57x | WEAK 41/100 | EXTREME 87/100 | Do nothing |
| 6 | ARB/USD | 0.101 | 59.96 | -0.30% | 5.19x | MODERATE 60/100 | HIGH 66/100 | Watch |
| 7 | SAPIEN/USD | 0.03927 | 55.72 | -1.84% | 0.55x | WEAK 28/100 | EXTREME 91/100 | Do nothing |
| 8 | TRX/USD | 0.277782 | 55.25 | -0.08% | 3.19x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 9 | XDC/USD | 0.0245 | 47.80 | -0.29% | 1.86x | WEAK 39/100 | VERY_HIGH 72/100 | Watch |
| 10 | STRK/USD | 0.03911 | 37.15 | -0.26% | 0.39x | WEAK 19/100 | VERY_HIGH 82/100 | Do nothing |
| 11 | MORPHO/USD | 1.33914 | 36.64 | -0.33% | 0.31x | WEAK 23/100 | EXTREME 88/100 | Do nothing |
| 12 | XPL/USD | 0.02651 | 33.65 | -0.38% | 0.96x | WEAK 22/100 | VERY_HIGH 73/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 62.04 | 62.15 | +0.10% | 3.56x | 12737 | STRONG 86/100 | HIGH 55/100 | Watch |

**Same-run overlap:** HYPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
