# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T23:42:57.781718+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46771853582
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 7b1f4d72eb79ff4fd3e9d396a2fcffaa2fb1181a (atomic ledger/results publication)
**Ledger generation:** 2653 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TRUMP/USD | 0.8269 | 90.478 | 96.368 | +10.89% | +0.05% | 0.39x | 7.3 | 2026-12-01T23:42:49.941926+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | CAP/USD | 0.094889 | 84.046 | 68.761 | +5.57% | +0.06% | 3.08x | 6.1 | 2026-12-01T23:42:49.941926+00:00 | Not calibrated | STRONG 87/100 | HIGH 60/100 | Watch | WATCH |
| 3 | WLFI/USD | 0.01431 | 73.425 | 78.639 | +9.40% | +0.63% | 0.16x | 7.0 | 2026-12-01T23:42:49.941926+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | SYRUP/USD | 0.07496 | 66.528 | 69.906 | +7.02% | +0.52% | 0.40x | 14.7 | 2026-12-01T23:42:49.941926+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 5 | NEAR/USD | 3.1944 | 61.537 | 66.129 | +1.81% | +0.67% | 0.20x | 3.1 | 2026-12-01T23:42:49.941926+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | PUMP/USD | 0.002889 | 61.532 | 66.069 | +3.07% | +0.31% | 0.39x | 6.9 | 2026-12-01T23:42:49.941926+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | XRP/USD | 0.94656 | 51.612 | 58.418 | +0.50% | +0.01% | 0.32x | 0.1 | 2026-12-01T23:42:49.941926+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | BNB/USD | 564.52 | 42.569 | 49.843 | +1.95% | +0.12% | 0.21x | 1.6 | 2026-12-01T23:42:49.941926+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | OP/USD | 0.07221 | 40.531 | 43.035 | +1.66% | +0.31% | 0.60x | 2.8 | 2026-12-01T23:42:49.941926+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 10 | ASTER/USD | 0.48323 | 38.034 | 41.084 | +1.30% | -0.08% | 0.74x | 3.3 | 2026-12-01T23:42:49.941926+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 11 | DOT/USD | 0.668 | 32.825 | 41.174 | +1.23% | +0.14% | 0.10x | 3.0 | 2026-12-01T23:42:49.941926+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 12 | ONDO/USD | 0.28054 | 31.488 | 36.115 | +0.36% | +0.24% | 0.42x | 0.4 | 2026-12-01T23:42:49.941926+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TRUMP/USD | 96.368 | 0.8269 | +0.05% | 0.39x |
| 2 | WLFI/USD | 78.639 | 0.01431 | +0.63% | 0.16x |
| 3 | SYRUP/USD | 69.906 | 0.07496 | +0.52% | 0.40x |
| 4 | CAP/USD | 68.761 | 0.094889 | +0.06% | 3.08x |
| 5 | NEAR/USD | 66.129 | 3.1944 | +0.67% | 0.20x |
| 6 | PUMP/USD | 66.069 | 0.002889 | +0.31% | 0.39x |
| 7 | XRP/USD | 58.418 | 0.94656 | +0.01% | 0.32x |
| 8 | BNB/USD | 49.843 | 564.52 | +0.12% | 0.21x |
| 9 | OP/USD | 43.035 | 0.07221 | +0.31% | 0.60x |
| 10 | DOT/USD | 41.174 | 0.668 | +0.14% | 0.10x |
| 11 | ASTER/USD | 41.084 | 0.48323 | -0.08% | 0.74x |
| 12 | ONDO/USD | 36.115 | 0.28054 | +0.24% | 0.42x |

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

- Persisted scans: 2653; predictions: 24032; observations: 1608319.
- Matured sampled outcomes across 1/6/24/48h: 64579; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 256 (sampled only; not a success-rate estimate).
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

**Writer:** 46771853582 · **Generation:** 2653 · **Legacy run:** 46771853582
**Main quote time:** 2026-12-01T23:42:57.781718+00:00 · **Legacy report time:** 2026-12-01T23:44:08.709646+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TRUMP/USD | 0.8269 | 90.48 | +0.05% | 0.39x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 2 | CAP/USD ⭐ | 0.094889 | 84.05 | +0.06% | 3.08x | STRONG 97/100 | HIGH 60/100 | Watch |
| 3 | WLFI/USD | 0.01431 | 73.42 | +0.63% | 0.16x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 4 | SYRUP/USD | 0.07496 | 66.53 | +0.52% | 0.40x | MODERATE 58/100 | VERY_HIGH 81/100 | Watch |
| 5 | NEAR/USD | 3.1944 | 61.54 | +0.67% | 0.20x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 6 | PUMP/USD | 0.002889 | 61.53 | +0.31% | 0.39x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 7 | XRP/USD | 0.94656 | 51.61 | +0.01% | 0.32x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 8 | BNB/USD | 564.52 | 42.57 | +0.12% | 0.21x | WEAK 41/100 | VERY_HIGH 70/100 | Watch |
| 9 | OP/USD | 0.07221 | 40.53 | +0.31% | 0.60x | MODERATE 50/100 | VERY_HIGH 75/100 | Watch |
| 10 | ASTER/USD | 0.48323 | 38.03 | -0.08% | 0.74x | WEAK 24/100 | VERY_HIGH 81/100 | Do nothing |
| 11 | DOT/USD | 0.668 | 32.83 | +0.14% | 0.10x | WEAK 36/100 | VERY_HIGH 75/100 | Watch |
| 12 | ONDO/USD | 0.28054 | 31.49 | +0.24% | 0.42x | MODERATE 46/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD ⭐ | 0.094889 | 84.75 | +0.06% | 3.08x | 7803 | STRONG 97/100 | HIGH 60/100 | Watch |

**Same-run overlap:** CAP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
