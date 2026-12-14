# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T03:40:48.084859+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49206268762
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a6b4f5bcef6b9bbc68c4b95b6dc0b1981a00ba43 (atomic ledger/results publication)
**Ledger generation:** 4067 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.03882 | 68.977 | 53.001 | +2.05% | +0.83% | 2.18x | 2.6 | 2026-12-14T03:40:41.519029+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 2 | XPL/USD | 0.0271 | 68.151 | 50.598 | +3.08% | +0.63% | 2.44x | 7.4 | 2026-12-14T03:40:41.519029+00:00 | Not calibrated | STRONG 89/100 | HIGH 60/100 | Watch | WATCH |
| 3 | UNI/USD | 3.9936 | 61.119 | 47.006 | +0.96% | -0.18% | 4.40x | 4.5 | 2026-12-14T03:40:41.519029+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 4 | NEAR/USD | 2.5144 | 55.605 | 55.926 | +0.33% | -0.11% | 1.02x | 2.8 | 2026-12-14T03:40:41.519029+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 5 | PEPE/USD | 3.631e-06 | 53.186 | 39.011 | +0.33% | -0.17% | 10.50x | 2.8 | 2026-12-14T03:40:41.519029+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 6 | STRK/USD | 0.03949 | 52.411 | 49.588 | +2.81% | -1.69% | 2.13x | 10.2 | 2026-12-14T03:40:41.519029+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | ADA/USD | 0.124934 | 52.311 | 44.625 | +1.01% | -0.23% | 1.89x | 4.0 | 2026-12-14T03:40:41.519029+00:00 | Not calibrated | MODERATE 46/100 | HIGH 61/100 | Watch | WATCH |
| 8 | CC/USD | 0.07178 | 49.878 | 46.684 | +2.35% | +0.36% | 1.14x | 7.0 | 2026-12-14T03:40:41.519029+00:00 | Not calibrated | MODERATE 60/100 | HIGH 67/100 | Watch | WATCH |
| 9 | TRUMP/USD | 0.7568 | 46.505 | 48.677 | +3.29% | -0.26% | 0.91x | 11.9 | 2026-12-14T03:40:41.519029+00:00 | Not calibrated | WEAK 23/100 | EXTREME 86/100 | Do nothing | WATCH |
| 10 | TIA/USD | 0.2425 | 39.809 | 48.355 | +3.06% | +0.12% | 0.08x | 8.2 | 2026-12-14T03:40:41.519029+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 11 | ALGO/USD | 0.09424 | 37.353 | 47.703 | +1.39% | -0.26% | 0.10x | 9.5 | 2026-12-14T03:40:41.519029+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | XDG/USD | 0.0480044 | 32.252 | 40.811 | +0.29% | -0.19% | 0.24x | 0.7 | 2026-12-14T03:40:41.519029+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 55.926 | 2.5144 | -0.11% | 1.02x |
| 2 | NIGHT/USD | 53.001 | 0.03882 | +0.83% | 2.18x |
| 3 | XPL/USD | 50.598 | 0.0271 | +0.63% | 2.44x |
| 4 | STRK/USD | 49.588 | 0.03949 | -1.69% | 2.13x |
| 5 | TRUMP/USD | 48.677 | 0.7568 | -0.26% | 0.91x |
| 6 | TIA/USD | 48.355 | 0.2425 | +0.12% | 0.08x |
| 7 | ALGO/USD | 47.703 | 0.09424 | -0.26% | 0.10x |
| 8 | UNI/USD | 47.006 | 3.9936 | -0.18% | 4.40x |
| 9 | CC/USD | 46.684 | 0.07178 | +0.36% | 1.14x |
| 10 | ADA/USD | 44.625 | 0.124934 | -0.23% | 1.89x |
| 11 | XDG/USD | 40.811 | 0.0480044 | -0.19% | 0.24x |
| 12 | PEPE/USD | 39.011 | 3.631e-06 | -0.17% | 10.50x |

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

- Persisted scans: 4067; predictions: 39002; observations: 2460690.
- Matured sampled outcomes across 1/6/24/48h: 115376; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49206268762 · **Generation:** 4067 · **Legacy run:** 49206268762
**Main quote time:** 2026-12-14T03:40:48.084859+00:00 · **Legacy report time:** 2026-12-14T03:41:34.051585+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03882 | 68.98 | +0.83% | 2.18x | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 2 | XPL/USD ⭐ | 0.0271 | 68.15 | +0.63% | 2.44x | STRONG 99/100 | HIGH 60/100 | Consider small entry |
| 3 | UNI/USD | 3.9936 | 61.12 | -0.18% | 4.40x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 4 | NEAR/USD | 2.5144 | 55.60 | -0.11% | 1.02x | WEAK 38/100 | HIGH 68/100 | Watch |
| 5 | PEPE/USD | 3.631e-06 | 53.19 | -0.17% | 10.50x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 6 | STRK/USD | 0.03949 | 52.41 | -1.69% | 2.13x | MODERATE 51/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | ADA/USD | 0.124934 | 52.31 | -0.23% | 1.89x | MODERATE 46/100 | HIGH 61/100 | Watch |
| 8 | CC/USD ⭐ | 0.07178 | 49.88 | +0.36% | 1.14x | STRONG 70/100 | HIGH 67/100 | Watch |
| 9 | TRUMP/USD | 0.7568 | 46.50 | -0.26% | 0.91x | WEAK 23/100 | EXTREME 86/100 | Do nothing |
| 10 | TIA/USD | 0.2425 | 39.81 | +0.12% | 0.08x | WEAK 40/100 | VERY_HIGH 82/100 | Watch |
| 11 | ALGO/USD | 0.09424 | 37.35 | -0.26% | 0.10x | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | XDG/USD | 0.0480044 | 32.25 | -0.19% | 0.24x | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XPL/USD ⭐ | 0.0271 | 68.27 | +0.63% | 2.44x | 4216 | STRONG 94/100 | HIGH 66/100 | Consider small entry |
| 2 | NIGHT/USD ⭐ | 0.03879 | 63.54 | +0.83% | 2.18x | 14546 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 3 | SOL/USD | 57.61 | 55.89 | +0.07% | 1.85x | 26087 | MODERATE 63/100 | HIGH 55/100 | Watch |
| 4 | CC/USD ⭐ | 0.07178 | 54.09 | +0.36% | 1.14x | 3777 | STRONG 72/100 | HIGH 67/100 | Watch |

**Same-run overlap:** NIGHT/USD, XPL/USD, CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
