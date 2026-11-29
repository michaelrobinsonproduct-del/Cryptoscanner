# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T13:28:39.542704+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46267300684
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** ec24a07e5a7aaec5c81056e901f19685f2827f58 (atomic ledger/results publication)
**Ledger generation:** 2306 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 10s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 731.93 | 90.902 | 63.879 | +1.77% | +2.40% | 3.18x | 7.0 | 2026-11-29T13:28:29.904955+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | HYPE/USD | 63.89 | 87.924 | 66.493 | +1.87% | +1.29% | 2.70x | 3.1 | 2026-11-29T13:28:29.904955+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | SOL/USD | 71.57 | 87.778 | 65.127 | +1.55% | +1.53% | 6.58x | 1.4 | 2026-11-29T13:28:29.904955+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | LINK/USD | 9.31625 | 87.292 | 65.413 | +3.06% | +1.38% | 3.77x | 4.0 | 2026-11-29T13:28:29.904955+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | XDG/USD | 0.0573874 | 81.028 | 55.474 | +1.20% | +2.11% | 13.00x | 4.9 | 2026-11-29T13:28:29.904955+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | XBT/USD | 59660 | 80.682 | 58.413 | +0.57% | +1.45% | 3.02x | 1.1 | 2026-11-29T13:28:29.904955+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | XRP/USD | 0.94232 | 79.228 | 55.803 | +0.33% | +1.68% | 3.93x | 3.0 | 2026-11-29T13:28:29.904955+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | ETH/USD | 1651.82 | 78.485 | 56.572 | +0.35% | +1.38% | 5.71x | 1.8 | 2026-11-29T13:28:29.904955+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | NIGHT/USD | 0.05385 | 74.888 | 64.313 | +2.26% | +0.54% | 1.79x | 13.0 | 2026-11-29T13:28:29.904955+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Consider small entry | WATCH |
| 10 | NEAR/USD | 2.9761 | 70.205 | 54.361 | +0.32% | +2.20% | 1.48x | 5.7 | 2026-11-29T13:28:29.904955+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 11 | SUI/USD | 0.659 | 69.795 | 47.562 | +0.60% | +1.45% | 5.67x | 3.0 | 2026-11-29T13:28:29.904955+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 12 | MELANIA/USD | 0.049 | 67.323 | 55.454 | +10.36% | +1.46% | 1.46x | 40.8 | 2026-11-29T13:28:29.904955+00:00 | Not calibrated | MODERATE 64/100 | EXTREME 89/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 66.493 | 63.89 | +1.29% | 2.70x |
| 2 | LINK/USD | 65.413 | 9.31625 | +1.38% | 3.77x |
| 3 | SOL/USD | 65.127 | 71.57 | +1.53% | 6.58x |
| 4 | NIGHT/USD | 64.313 | 0.05385 | +0.54% | 1.79x |
| 5 | ZEC/USD | 63.879 | 731.93 | +2.40% | 3.18x |
| 6 | XBT/USD | 58.413 | 59660 | +1.45% | 3.02x |
| 7 | ETH/USD | 56.572 | 1651.82 | +1.38% | 5.71x |
| 8 | XRP/USD | 55.803 | 0.94232 | +1.68% | 3.93x |
| 9 | XDG/USD | 55.474 | 0.0573874 | +2.11% | 13.00x |
| 10 | MELANIA/USD | 55.454 | 0.049 | +1.46% | 1.46x |
| 11 | NEAR/USD | 54.361 | 2.9761 | +2.20% | 1.48x |
| 12 | SUI/USD | 47.562 | 0.659 | +1.45% | 5.67x |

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

- Persisted scans: 2306; predictions: 20085; observations: 1396768.
- Matured sampled outcomes across 1/6/24/48h: 50938; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 159 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46267300684 · **Generation:** 2306 · **Legacy run:** 46267300684
**Main quote time:** 2026-11-29T13:28:39.542704+00:00 · **Legacy report time:** 2026-11-29T13:29:33.620490+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 731.93 | 90.90 | +2.40% | 3.18x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | HYPE/USD ⭐ | 63.89 | 87.92 | +1.29% | 2.70x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | SOL/USD ⭐ | 71.57 | 87.78 | +1.53% | 6.58x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | LINK/USD ⭐ | 9.31625 | 87.29 | +1.38% | 3.77x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | XDG/USD ⭐ | 0.0573874 | 81.03 | +2.11% | 13.00x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | XBT/USD ⭐ | 59660 | 80.68 | +1.45% | 3.02x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | XRP/USD | 0.94232 | 79.23 | +1.68% | 3.93x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 8 | ETH/USD | 1651.82 | 78.49 | +1.38% | 5.71x | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 9 | NIGHT/USD ⭐ | 0.05385 | 74.89 | +0.54% | 1.79x | STRONG 87/100 | HIGH 61/100 | Consider small entry |
| 10 | NEAR/USD | 2.9761 | 70.20 | +2.20% | 1.48x | STRONG 80/100 | HIGH 55/100 | Watch |
| 11 | SUI/USD | 0.659 | 69.80 | +1.45% | 5.67x | STRONG 90/100 | HIGH 55/100 | Watch |
| 12 | MELANIA/USD ⭐ | 0.049 | 67.32 | +1.46% | 1.46x | STRONG 74/100 | EXTREME 89/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LINK/USD ⭐ | 9.30814 | 82.85 | +1.38% | 3.77x | 5899 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SOL/USD ⭐ | 71.55 | 80.01 | +1.53% | 6.58x | 35043 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | HYPE/USD ⭐ | 63.85 | 78.01 | +1.29% | 2.70x | 14404 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XDG/USD ⭐ | 0.057324 | 75.06 | +2.11% | 13.00x | 6256 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | ZEC/USD ⭐ | 731.97 | 74.53 | +2.40% | 3.18x | 17255 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | NIGHT/USD ⭐ | 0.05385 | 72.73 | +0.54% | 1.79x | 21590 | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 7 | XBT/USD ⭐ | 59666.2 | 71.27 | +1.45% | 3.02x | 117672 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | SENT/USD | 0.025781 | 64.64 | +1.57% | 2.11x | 5221 | STRONG 87/100 | HIGH 67/100 | Watch |
| 9 | TAO/USD | 182.6922 | 62.82 | +1.66% | 1.70x | 5870 | STRONG 76/100 | HIGH 55/100 | Watch |
| 10 | MELANIA/USD ⭐ | 0.049 | 62.50 | +1.46% | 1.46x | 933 | STRONG 71/100 | EXTREME 89/100 | Do nothing |

**Same-run overlap:** ZEC/USD, HYPE/USD, SOL/USD, LINK/USD, XDG/USD, XBT/USD, NIGHT/USD, MELANIA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
