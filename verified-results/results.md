# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-17T13:47:31.321038+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50066132099
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f3f2bf39b3cf6d747fcf8ccf673149c07152ea44 (atomic ledger/results publication)
**Ledger generation:** 4496 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 594; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.03485 | 110.595 | 96.799 | +7.20% | +0.81% | 1.97x | 2.9 | 2026-12-17T13:47:23.756573+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | PEPE/USD | 3.843e-06 | 108.120 | 92.858 | +5.78% | +0.05% | 5.85x | 5.2 | 2026-12-17T13:47:23.756573+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 3 | SUI/USD | 0.5587 | 102.671 | 95.457 | +6.04% | +0.07% | 1.69x | 3.6 | 2026-12-17T13:47:23.756573+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 4 | SOL/USD | 56.83 | 102.624 | 88.764 | +4.95% | -0.23% | 2.52x | 1.8 | 2026-12-17T13:47:23.756573+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 5 | TAO/USD | 160.334 | 95.151 | 94.128 | +6.03% | +0.25% | 0.98x | 6.2 | 2026-12-17T13:47:23.756573+00:00 | Not calibrated | STRONG 78/100 | HIGH 62/100 | Watch | WATCH |
| 6 | ADA/USD | 0.12818 | 91.314 | 97.102 | +6.42% | -0.29% | 0.56x | 5.6 | 2026-12-17T13:47:23.756573+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | ETH/USD | 1438.47 | 90.230 | 96.003 | +5.86% | -0.09% | 0.47x | 0.1 | 2026-12-17T13:47:23.756573+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | ENA/USD | 0.1133 | 89.620 | 92.164 | +10.75% | +0.53% | 0.48x | 8.8 | 2026-12-17T13:47:23.756573+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | LINK/USD | 7.4602 | 89.206 | 98.243 | +7.25% | +0.08% | 0.05x | 3.5 | 2026-12-17T13:47:23.756573+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XRP/USD | 0.76167 | 86.020 | 82.582 | +3.95% | -0.39% | 1.54x | 0.1 | 2026-12-17T13:47:23.756573+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 11 | XLM/USD | 0.11925 | 82.171 | 88.188 | +5.14% | -0.28% | 0.54x | 4.7 | 2026-12-17T13:47:23.756573+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | VVV/USD | 26.279 | 76.638 | 86.746 | +6.29% | -0.46% | 0.22x | 8.8 | 2026-12-17T13:47:23.756573+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LINK/USD | 98.243 | 7.4602 | +0.08% | 0.05x |
| 2 | ADA/USD | 97.102 | 0.12818 | -0.29% | 0.56x |
| 3 | NIGHT/USD | 96.799 | 0.03485 | +0.81% | 1.97x |
| 4 | ETH/USD | 96.003 | 1438.47 | -0.09% | 0.47x |
| 5 | SUI/USD | 95.457 | 0.5587 | +0.07% | 1.69x |
| 6 | TAO/USD | 94.128 | 160.334 | +0.25% | 0.98x |
| 7 | PEPE/USD | 92.858 | 3.843e-06 | +0.05% | 5.85x |
| 8 | ENA/USD | 92.164 | 0.1133 | +0.53% | 0.48x |
| 9 | SOL/USD | 88.764 | 56.83 | -0.23% | 2.52x |
| 10 | XLM/USD | 88.188 | 0.11925 | -0.28% | 0.54x |
| 11 | VVV/USD | 86.746 | 26.279 | -0.46% | 0.22x |
| 12 | XRP/USD | 82.582 | 0.76167 | -0.39% | 1.54x |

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

- Persisted scans: 4496; predictions: 43824; observations: 2717655.
- Matured sampled outcomes across 1/6/24/48h: 129555; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 983 (sampled only; not a success-rate estimate).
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

**Writer:** 50066132099 · **Generation:** 4496 · **Legacy run:** 50066132099
**Main quote time:** 2026-12-17T13:47:31.321038+00:00 · **Legacy report time:** 2026-12-17T13:48:03.851305+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03485 | 110.59 | +0.81% | 1.97x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PEPE/USD ⭐ | 3.843e-06 | 108.12 | +0.05% | 5.85x | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | SUI/USD ⭐ | 0.5587 | 102.67 | +0.07% | 1.69x | STRONG 95/100 | HIGH 55/100 | Watch |
| 4 | SOL/USD | 56.83 | 102.62 | -0.23% | 2.52x | STRONG 80/100 | HIGH 61/100 | Watch |
| 5 | TAO/USD | 160.334 | 95.15 | +0.25% | 0.98x | STRONG 78/100 | HIGH 62/100 | Watch |
| 6 | ADA/USD | 0.12818 | 91.31 | -0.29% | 0.56x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 7 | ETH/USD | 1438.47 | 90.23 | -0.09% | 0.47x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 8 | ENA/USD | 0.1133 | 89.62 | +0.53% | 0.48x | STRONG 75/100 | VERY_HIGH 70/100 | Watch |
| 9 | LINK/USD | 7.4602 | 89.21 | +0.08% | 0.05x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 10 | XRP/USD | 0.76167 | 86.02 | -0.39% | 1.54x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 11 | XLM/USD | 0.11925 | 82.17 | -0.28% | 0.54x | MODERATE 46/100 | VERY_HIGH 76/100 | Watch |
| 12 | VVV/USD | 26.279 | 76.64 | -0.46% | 0.22x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 3.846e-06 | 97.75 | +0.05% | 5.85x | 7707 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | SUI/USD ⭐ | 0.5587 | 95.80 | +0.07% | 1.69x | 7850 | STRONG 93/100 | HIGH 55/100 | Watch |
| 3 | NIGHT/USD ⭐ | 0.03486 | 90.29 | +0.81% | 1.97x | 22552 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XMR/USD | 359.96 | 85.54 | +0.08% | 1.23x | 10891 | MODERATE 63/100 | HIGH 68/100 | Watch |

**Same-run overlap:** NIGHT/USD, PEPE/USD, SUI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
