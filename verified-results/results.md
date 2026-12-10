# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T05:28:50.420434+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48479308105
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 8d0800b38e8c77d33805c14ee7cc77f1280b4df9 (atomic ledger/results publication)
**Ledger generation:** 3636 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 152.5166 | 79.416 | 63.683 | +1.59% | +0.15% | 8.08x | 4.9 | 2026-12-10T05:28:43.792161+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 2 | TRUST/USD | 0.08087 | 76.040 | 65.634 | +5.16% | -0.92% | 3.03x | 27.3 | 2026-12-10T05:28:43.792161+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | LTC/USD | 36.04 | 72.527 | 56.341 | +0.39% | +0.33% | 2.45x | 2.8 | 2026-12-10T05:28:43.792161+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | VVV/USD | 25.419 | 67.400 | 62.809 | +2.27% | +0.69% | 1.12x | 7.9 | 2026-12-10T05:28:43.792161+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 5 | FET/USD | 0.0883 | 58.933 | 51.682 | +1.61% | +0.23% | 1.61x | 11.3 | 2026-12-10T05:28:43.792161+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XPL/USD | 0.02495 | 57.264 | 42.465 | +1.55% | -0.04% | 8.26x | 8.0 | 2026-12-10T05:28:43.792161+00:00 | Not calibrated | MODERATE 59/100 | HIGH 66/100 | Watch | WATCH |
| 7 | XMR/USD | 358.4 | 53.984 | 52.805 | +0.32% | -0.27% | 1.25x | 8.9 | 2026-12-10T05:28:43.792161+00:00 | Not calibrated | WEAK 37/100 | HIGH 61/100 | Watch | WATCH |
| 8 | DOT/USD | 0.5463 | 52.264 | 54.185 | +1.45% | +0.17% | 0.73x | 1.8 | 2026-12-10T05:28:43.792161+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | ZAMA/USD | 0.04188 | 45.622 | 48.359 | +3.03% | +0.57% | 0.44x | 7.2 | 2026-12-10T05:28:43.792161+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 10 | TRUMP/USD | 0.7697 | 30.975 | 29.269 | +0.42% | +0.31% | 1.01x | 15.6 | 2026-12-10T05:28:43.792161+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 11 | CC/USD | 0.07042 | 27.451 | 31.798 | +0.36% | +0.03% | 0.55x | 11.4 | 2026-12-10T05:28:43.792161+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TRUST/USD | 65.634 | 0.08087 | -0.92% | 3.03x |
| 2 | TAO/USD | 63.683 | 152.5166 | +0.15% | 8.08x |
| 3 | VVV/USD | 62.809 | 25.419 | +0.69% | 1.12x |
| 4 | LTC/USD | 56.341 | 36.04 | +0.33% | 2.45x |
| 5 | DOT/USD | 54.185 | 0.5463 | +0.17% | 0.73x |
| 6 | XMR/USD | 52.805 | 358.4 | -0.27% | 1.25x |
| 7 | FET/USD | 51.682 | 0.0883 | +0.23% | 1.61x |
| 8 | ZAMA/USD | 48.359 | 0.04188 | +0.57% | 0.44x |
| 9 | XPL/USD | 42.465 | 0.02495 | -0.04% | 8.26x |
| 10 | CC/USD | 31.798 | 0.07042 | +0.03% | 0.55x |
| 11 | TRUMP/USD | 29.269 | 0.7697 | +0.31% | 1.01x |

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

- Persisted scans: 3636; predictions: 34195; observations: 2202894.
- Matured sampled outcomes across 1/6/24/48h: 96286; gap abstentions: 36549. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 648 (sampled only; not a success-rate estimate).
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

**Writer:** 48479308105 · **Generation:** 3636 · **Legacy run:** 48479308105
**Main quote time:** 2026-12-10T05:28:50.420434+00:00 · **Legacy report time:** 2026-12-10T05:29:19.208986+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 152.5166 | 79.42 | +0.15% | 8.08x | STRONG 95/100 | HIGH 55/100 | Watch |
| 2 | TRUST/USD | 0.08087 | 76.04 | -0.92% | 3.03x | MODERATE 58/100 | VERY_HIGH 73/100 | Watch |
| 3 | LTC/USD ⭐ | 36.04 | 72.53 | +0.33% | 2.45x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | VVV/USD ⭐ | 25.419 | 67.40 | +0.69% | 1.12x | STRONG 79/100 | HIGH 62/100 | Watch |
| 5 | FET/USD ⭐ | 0.0883 | 58.93 | +0.23% | 1.61x | STRONG 79/100 | HIGH 61/100 | Consider small entry |
| 6 | XPL/USD | 0.02495 | 57.26 | -0.04% | 8.26x | MODERATE 59/100 | HIGH 66/100 | Watch |
| 7 | XMR/USD | 358.4 | 53.98 | -0.27% | 1.25x | WEAK 37/100 | HIGH 61/100 | Watch |
| 8 | DOT/USD | 0.5463 | 52.26 | +0.17% | 0.73x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 9 | ZAMA/USD | 0.04188 | 45.62 | +0.57% | 0.44x | MODERATE 53/100 | VERY_HIGH 82/100 | Watch |
| 10 | TRUMP/USD | 0.7697 | 30.97 | +0.31% | 1.01x | MODERATE 45/100 | VERY_HIGH 73/100 | Watch |
| 11 | CC/USD | 0.07042 | 27.45 | +0.03% | 0.55x | WEAK 29/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 152.5166 | 64.71 | +0.15% | 8.08x | 10002 | STRONG 87/100 | HIGH 55/100 | Watch |
| 2 | VVV/USD ⭐ | 25.419 | 64.27 | +0.69% | 1.12x | 10706 | STRONG 77/100 | HIGH 62/100 | Watch |
| 3 | LTC/USD ⭐ | 36.04 | 57.93 | +0.33% | 2.45x | 13989 | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 4 | FET/USD ⭐ | 0.0883 | 54.10 | +0.23% | 1.61x | 8073 | STRONG 77/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** TAO/USD, LTC/USD, VVV/USD, FET/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
