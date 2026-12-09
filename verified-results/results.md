# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T08:00:33.934798+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48256223521
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f5fa49b95c3abd5391248aa5961a3c9585a448d9 (atomic ledger/results publication)
**Ledger generation:** 3518 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | USELESS/USD | 0.0886 | 72.839 | 69.100 | +11.84% | +0.34% | 1.20x | 24.8 | 2026-12-09T08:00:27.409685+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 2 | SYRUP/USD | 0.07985 | 70.851 | 67.776 | +6.50% | +0.34% | 1.14x | 17.6 | 2026-12-09T08:00:27.409685+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 3 | HYPE/USD | 60.54 | 66.915 | 68.571 | +2.06% | -0.20% | 0.93x | 1.7 | 2026-12-09T08:00:27.409685+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 4 | XBT/USD | 48200.1 | 60.069 | 68.404 | +1.92% | -0.10% | 0.22x | 0.0 | 2026-12-09T08:00:27.409685+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | APE/USD | 0.04221 | 56.263 | 55.545 | +4.82% | -0.31% | 1.23x | 21.4 | 2026-12-09T08:00:27.409685+00:00 | Not calibrated | WEAK 28/100 | EXTREME 85/100 | Do nothing | WATCH |
| 6 | XRP/USD | 0.79641 | 52.841 | 61.950 | +1.00% | -0.22% | 0.20x | 0.1 | 2026-12-09T08:00:27.409685+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | SOL/USD | 60.2 | 50.495 | 60.269 | +0.87% | -0.13% | 0.09x | 1.7 | 2026-12-09T08:00:27.409685+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | ETH/USD | 1435.92 | 50.220 | 58.660 | +0.53% | -0.11% | 0.21x | 0.1 | 2026-12-09T08:00:27.409685+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | ADA/USD | 0.128274 | 47.391 | 54.622 | +0.59% | -0.08% | 0.32x | 3.2 | 2026-12-09T08:00:27.409685+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | XDG/USD | 0.0486782 | 39.834 | 49.985 | +0.32% | -0.11% | 0.04x | 1.9 | 2026-12-09T08:00:27.409685+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | ONDO/USD | 0.22733 | 37.104 | 40.812 | +1.07% | -0.25% | 0.75x | 5.3 | 2026-12-09T08:00:27.409685+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 12 | INJ/USD | 5.135 | 35.474 | 45.675 | +1.36% | -0.39% | 0.17x | 1.9 | 2026-12-09T08:00:27.409685+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | USELESS/USD | 69.100 | 0.0886 | +0.34% | 1.20x |
| 2 | HYPE/USD | 68.571 | 60.54 | -0.20% | 0.93x |
| 3 | XBT/USD | 68.404 | 48200.1 | -0.10% | 0.22x |
| 4 | SYRUP/USD | 67.776 | 0.07985 | +0.34% | 1.14x |
| 5 | XRP/USD | 61.950 | 0.79641 | -0.22% | 0.20x |
| 6 | SOL/USD | 60.269 | 60.2 | -0.13% | 0.09x |
| 7 | ETH/USD | 58.660 | 1435.92 | -0.11% | 0.21x |
| 8 | APE/USD | 55.545 | 0.04221 | -0.31% | 1.23x |
| 9 | ADA/USD | 54.622 | 0.128274 | -0.08% | 0.32x |
| 10 | XDG/USD | 49.985 | 0.0486782 | -0.11% | 0.04x |
| 11 | INJ/USD | 45.675 | 5.135 | -0.39% | 0.17x |
| 12 | ONDO/USD | 40.812 | 0.22733 | -0.25% | 0.75x |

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

- Persisted scans: 3518; predictions: 32944; observations: 2132410.
- Matured sampled outcomes across 1/6/24/48h: 93087; gap abstentions: 35677. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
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

**Writer:** 48256223521 · **Generation:** 3518 · **Legacy run:** 48256223521
**Main quote time:** 2026-12-09T08:00:33.934798+00:00 · **Legacy report time:** 2026-12-09T08:01:08.886586+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | USELESS/USD ⭐ | 0.0886 | 72.84 | +0.34% | 1.20x | STRONG 71/100 | VERY_HIGH 79/100 | Watch |
| 2 | SYRUP/USD ⭐ | 0.07985 | 70.85 | +0.34% | 1.14x | STRONG 75/100 | VERY_HIGH 80/100 | Watch |
| 3 | HYPE/USD | 60.54 | 66.91 | -0.20% | 0.93x | WEAK 38/100 | HIGH 68/100 | Watch |
| 4 | XBT/USD | 48200.1 | 60.07 | -0.10% | 0.22x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 5 | APE/USD | 0.04221 | 56.26 | -0.31% | 1.23x | WEAK 28/100 | EXTREME 85/100 | Do nothing |
| 6 | XRP/USD | 0.79641 | 52.84 | -0.22% | 0.20x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | SOL/USD | 60.2 | 50.50 | -0.13% | 0.09x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | ETH/USD | 1435.92 | 50.22 | -0.11% | 0.21x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | ADA/USD | 0.128274 | 47.39 | -0.08% | 0.32x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | XDG/USD | 0.0486782 | 39.83 | -0.11% | 0.04x | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | ONDO/USD | 0.22733 | 37.10 | -0.25% | 0.75x | WEAK 24/100 | VERY_HIGH 73/100 | Do nothing |
| 12 | INJ/USD | 5.135 | 35.47 | -0.39% | 0.17x | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | USELESS/USD ⭐ | 0.0886 | 75.75 | +0.34% | 1.20x | 2676 | STRONG 73/100 | VERY_HIGH 79/100 | Watch |
| 2 | SYRUP/USD ⭐ | 0.07985 | 65.99 | +0.34% | 1.14x | 1859 | MODERATE 68/100 | EXTREME 86/100 | Do nothing |

**Same-run overlap:** USELESS/USD, SYRUP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
