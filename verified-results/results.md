# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T22:03:55.193203+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46980256182
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** f3761106af61ee5c49415029ef15aa2863a98963 (atomic ledger/results publication)
**Ledger generation:** 2782 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 3.2662 | 78.323 | 79.578 | +3.75% | +0.12% | 0.81x | 3.4 | 2026-12-02T22:03:48.177226+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 2 | XMR/USD | 401.12 | 77.180 | 69.484 | +3.34% | +0.94% | 1.30x | 17.7 | 2026-12-02T22:03:48.177226+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 3 | MON/USD | 0.00915 | 75.848 | 76.690 | +6.15% | +0.11% | 0.86x | 21.9 | 2026-12-02T22:03:48.177226+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | TAO/USD | 184.8874 | 74.700 | 58.718 | +1.79% | +0.20% | 5.08x | 7.5 | 2026-12-02T22:03:48.177226+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 5 | USELESS/USD | 0.10029 | 74.210 | 75.726 | +8.46% | -0.59% | 1.15x | 13.9 | 2026-12-02T22:03:48.177226+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 6 | PONS/USD | 0.1226 | 70.769 | 68.832 | +5.96% | -0.08% | 1.23x | 8.1 | 2026-12-02T22:03:48.177226+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 7 | SUI/USD | 0.6695 | 66.914 | 51.165 | +0.33% | +0.15% | 2.60x | 3.0 | 2026-12-02T22:03:48.177226+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 8 | SPACE/USD | 0.006474 | 65.156 | 67.901 | +5.82% | +0.39% | 0.53x | 9.3 | 2026-12-02T22:03:48.177226+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 9 | RIVER/USD | 0.8315 | 64.643 | 60.914 | +5.25% | +0.10% | 1.32x | 16.8 | 2026-12-02T22:03:48.177226+00:00 | Not calibrated | MODERATE 62/100 | HIGH 66/100 | Watch | WATCH |
| 10 | LINK/USD | 8.93091 | 63.435 | 47.741 | +0.28% | +0.14% | 4.05x | 2.8 | 2026-12-02T22:03:48.177226+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 11 | SENT/USD | 0.026633 | 55.588 | 57.085 | +3.85% | +0.13% | 0.78x | 3.0 | 2026-12-02T22:03:48.177226+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 12 | DOT/USD | 0.6697 | 48.688 | 32.188 | +0.30% | +0.30% | 4.60x | 6.0 | 2026-12-02T22:03:48.177226+00:00 | Not calibrated | STRONG 79/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 79.578 | 3.2662 | +0.12% | 0.81x |
| 2 | MON/USD | 76.690 | 0.00915 | +0.11% | 0.86x |
| 3 | USELESS/USD | 75.726 | 0.10029 | -0.59% | 1.15x |
| 4 | XMR/USD | 69.484 | 401.12 | +0.94% | 1.30x |
| 5 | PONS/USD | 68.832 | 0.1226 | -0.08% | 1.23x |
| 6 | SPACE/USD | 67.901 | 0.006474 | +0.39% | 0.53x |
| 7 | RIVER/USD | 60.914 | 0.8315 | +0.10% | 1.32x |
| 8 | TAO/USD | 58.718 | 184.8874 | +0.20% | 5.08x |
| 9 | SENT/USD | 57.085 | 0.026633 | +0.13% | 0.78x |
| 10 | SUI/USD | 51.165 | 0.6695 | +0.15% | 2.60x |
| 11 | LINK/USD | 47.741 | 8.93091 | +0.14% | 4.05x |
| 12 | DOT/USD | 32.188 | 0.6697 | +0.30% | 4.60x |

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

- Persisted scans: 2782; predictions: 25450; observations: 1687109.
- Matured sampled outcomes across 1/6/24/48h: 70419; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 351 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46980256182 · **Generation:** 2782 · **Legacy run:** 46980256182
**Main quote time:** 2026-12-02T22:03:55.193203+00:00 · **Legacy report time:** 2026-12-02T22:04:44.223408+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 3.2662 | 78.32 | +0.12% | 0.81x | MODERATE 59/100 | HIGH 62/100 | Watch |
| 2 | XMR/USD ⭐ | 401.12 | 77.18 | +0.94% | 1.30x | STRONG 79/100 | HIGH 61/100 | Watch |
| 3 | MON/USD | 0.00915 | 75.85 | +0.11% | 0.86x | MODERATE 48/100 | VERY_HIGH 74/100 | Watch |
| 4 | TAO/USD ⭐ | 184.8874 | 74.70 | +0.20% | 5.08x | STRONG 92/100 | HIGH 55/100 | Watch |
| 5 | USELESS/USD | 0.10029 | 74.21 | -0.59% | 1.15x | WEAK 42/100 | VERY_HIGH 74/100 | Watch |
| 6 | PONS/USD | 0.1226 | 70.77 | -0.08% | 1.23x | MODERATE 45/100 | VERY_HIGH 80/100 | Watch |
| 7 | SUI/USD | 0.6695 | 66.91 | +0.15% | 2.60x | STRONG 78/100 | HIGH 55/100 | Watch |
| 8 | SPACE/USD | 0.006474 | 65.16 | +0.39% | 0.53x | MODERATE 63/100 | VERY_HIGH 75/100 | Watch |
| 9 | RIVER/USD ⭐ | 0.8315 | 64.64 | +0.10% | 1.32x | STRONG 72/100 | HIGH 66/100 | Watch |
| 10 | LINK/USD | 8.93091 | 63.44 | +0.14% | 4.05x | STRONG 77/100 | HIGH 55/100 | Watch |
| 11 | SENT/USD | 0.026633 | 55.59 | +0.13% | 0.78x | MODERATE 48/100 | VERY_HIGH 74/100 | Watch |
| 12 | DOT/USD | 0.6697 | 48.69 | +0.30% | 4.60x | STRONG 79/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 399.98 | 77.53 | +0.94% | 1.30x | 11475 | STRONG 79/100 | HIGH 61/100 | Watch |
| 2 | RIVER/USD ⭐ | 0.8315 | 70.16 | +0.10% | 1.32x | 2285 | STRONG 75/100 | HIGH 66/100 | Watch |
| 3 | TAO/USD ⭐ | 184.8299 | 63.66 | +0.20% | 5.08x | 5248 | STRONG 87/100 | HIGH 55/100 | Watch |

**Same-run overlap:** XMR/USD, TAO/USD, RIVER/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
