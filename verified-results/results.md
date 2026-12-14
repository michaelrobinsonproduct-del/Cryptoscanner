# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T06:44:02.808361+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49228412457
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c45794f7b1743a46dcf2a61bc339989626898568 (atomic ledger/results publication)
**Ledger generation:** 4079 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TRUMP/USD | 0.7726 | 74.646 | 59.452 | +5.45% | +0.04% | 3.90x | 20.7 | 2026-12-14T06:43:54.686715+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 2 | UNI/USD | 4.0495 | 67.886 | 53.193 | +2.37% | +0.54% | 2.20x | 4.2 | 2026-12-14T06:43:54.686715+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 3 | SOL/USD | 58.08 | 64.363 | 62.062 | +1.13% | -0.15% | 1.31x | 1.7 | 2026-12-14T06:43:54.686715+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 4 | DOT/USD | 0.5699 | 62.343 | 47.958 | +2.44% | -0.12% | 3.18x | 3.5 | 2026-12-14T06:43:54.686715+00:00 | Not calibrated | MODERATE 61/100 | HIGH 66/100 | Watch | WATCH |
| 5 | NEAR/USD | 2.517 | 59.228 | 55.265 | +0.43% | -0.17% | 1.48x | 5.6 | 2026-12-14T06:43:54.686715+00:00 | Not calibrated | MODERATE 50/100 | HIGH 61/100 | Watch | WATCH |
| 6 | ADA/USD | 0.125712 | 58.945 | 49.204 | +1.64% | -0.15% | 2.05x | 3.7 | 2026-12-14T06:43:54.686715+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 7 | ETH/USD | 1484.33 | 57.641 | 62.204 | +1.03% | +0.05% | 0.52x | 0.1 | 2026-12-14T06:43:54.686715+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | NIGHT/USD | 0.03859 | 56.931 | 49.138 | +1.45% | -0.67% | 2.11x | 2.6 | 2026-12-14T06:43:54.686715+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 9 | XDC/USD | 0.02491 | 44.333 | 49.986 | +4.10% | +0.52% | 0.17x | 20.1 | 2026-12-14T06:43:54.686715+00:00 | Not calibrated | WEAK 42/100 | EXTREME 94/100 | Do nothing | WATCH |
| 10 | LINK/USD | 7.33191 | 42.892 | 47.345 | +1.72% | -0.02% | 0.57x | 2.6 | 2026-12-14T06:43:54.686715+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 11 | VVV/USD | 23.799 | 40.789 | 47.564 | +1.35% | +0.17% | 0.24x | 3.4 | 2026-12-14T06:43:54.686715+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | TRX/USD | 0.277411 | 38.971 | 37.238 | +0.44% | +0.02% | 1.17x | 0.6 | 2026-12-14T06:43:54.686715+00:00 | Not calibrated | WEAK 44/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 62.204 | 1484.33 | +0.05% | 0.52x |
| 2 | SOL/USD | 62.062 | 58.08 | -0.15% | 1.31x |
| 3 | TRUMP/USD | 59.452 | 0.7726 | +0.04% | 3.90x |
| 4 | NEAR/USD | 55.265 | 2.517 | -0.17% | 1.48x |
| 5 | UNI/USD | 53.193 | 4.0495 | +0.54% | 2.20x |
| 6 | XDC/USD | 49.986 | 0.02491 | +0.52% | 0.17x |
| 7 | ADA/USD | 49.204 | 0.125712 | -0.15% | 2.05x |
| 8 | NIGHT/USD | 49.138 | 0.03859 | -0.67% | 2.11x |
| 9 | DOT/USD | 47.958 | 0.5699 | -0.12% | 3.18x |
| 10 | VVV/USD | 47.564 | 23.799 | +0.17% | 0.24x |
| 11 | LINK/USD | 47.345 | 7.33191 | -0.02% | 0.57x |
| 12 | TRX/USD | 37.238 | 0.277411 | +0.02% | 1.17x |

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

- Persisted scans: 4079; predictions: 39146; observations: 2467914.
- Matured sampled outcomes across 1/6/24/48h: 115958; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 49228412457 · **Generation:** 4079 · **Legacy run:** 49228412457
**Main quote time:** 2026-12-14T06:44:02.808361+00:00 · **Legacy report time:** 2026-12-14T06:44:45.655271+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TRUMP/USD | 0.7726 | 74.65 | +0.04% | 3.90x | STRONG 72/100 | VERY_HIGH 72/100 | Watch |
| 2 | UNI/USD ⭐ | 4.0495 | 67.89 | +0.54% | 2.20x | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 3 | SOL/USD | 58.08 | 64.36 | -0.15% | 1.31x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 4 | DOT/USD | 0.5699 | 62.34 | -0.12% | 3.18x | MODERATE 61/100 | HIGH 66/100 | Watch |
| 5 | NEAR/USD | 2.517 | 59.23 | -0.17% | 1.48x | MODERATE 50/100 | HIGH 61/100 | Watch |
| 6 | ADA/USD | 0.125712 | 58.95 | -0.15% | 2.05x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 7 | ETH/USD | 1484.33 | 57.64 | +0.05% | 0.52x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 8 | NIGHT/USD | 0.03859 | 56.93 | -0.67% | 2.11x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 9 | XDC/USD | 0.02491 | 44.33 | +0.52% | 0.17x | WEAK 42/100 | EXTREME 94/100 | Do nothing |
| 10 | LINK/USD | 7.33191 | 42.89 | -0.02% | 0.57x | WEAK 26/100 | VERY_HIGH 81/100 | Do nothing |
| 11 | VVV/USD | 23.799 | 40.79 | +0.17% | 0.24x | WEAK 40/100 | VERY_HIGH 70/100 | Watch |
| 12 | TRX/USD | 0.277411 | 38.97 | +0.02% | 1.17x | WEAK 44/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00768 | 80.22 | +1.46% | 1.46x | 3481 | STRONG 75/100 | VERY_HIGH 72/100 | Watch |
| 2 | UNI/USD ⭐ | 4.0492 | 67.10 | +0.54% | 2.20x | 5188 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 3 | HBAR/USD | 0.04831 | 60.02 | +0.17% | 1.79x | 2405 | MODERATE 65/100 | HIGH 60/100 | Watch |

**Same-run overlap:** UNI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
