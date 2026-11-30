# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T14:34:38.095467+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46439543225
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 87980bff7fc508782a7e1352d32399244b63d4f7 (atomic ledger/results publication)
**Ledger generation:** 2456 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SKY/USD | 0.05076 | 96.053 | 69.153 | +8.35% | +2.38% | 6.39x | 23.7 | 2026-11-30T14:34:31.041690+00:00 | Not calibrated | STRONG 93/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 2 | USELESS/USD | 0.07957 | 81.106 | 68.062 | +10.12% | +1.16% | 1.73x | 25.2 | 2026-11-30T14:34:31.041690+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | ZEC/USD | 767.77 | 77.173 | 66.097 | +2.31% | +1.85% | 1.18x | 10.2 | 2026-11-30T14:34:31.041690+00:00 | Not calibrated | MODERATE 69/100 | HIGH 68/100 | Watch | WATCH |
| 4 | 2Z/USD | 0.01673 | 72.968 | 64.214 | +6.70% | -0.72% | 2.24x | 23.9 | 2026-11-30T14:34:31.041690+00:00 | Not calibrated | MODERATE 56/100 | EXTREME 85/100 | Do nothing | WATCH |
| 5 | XNY/USD | 0.004784 | 72.202 | 66.285 | +6.91% | +0.04% | 1.57x | 18.8 | 2026-11-30T14:34:31.041690+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 6 | SYRUP/USD | 0.07335 | 72.199 | 65.451 | +6.75% | +0.65% | 1.35x | 21.8 | 2026-11-30T14:34:31.041690+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 7 | XLM/USD | 0.122838 | 65.202 | 48.374 | +0.67% | +0.37% | 4.93x | 5.6 | 2026-11-30T14:34:31.041690+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 8 | XDG/USD | 0.0582416 | 57.818 | 62.460 | +1.40% | +0.33% | 0.37x | 0.4 | 2026-11-30T14:34:31.041690+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | RE/USD | 0.21771 | 55.335 | 64.878 | +9.71% | -2.01% | 1.05x | 27.1 | 2026-11-30T14:34:31.041690+00:00 | Not calibrated | WEAK 28/100 | EXTREME 89/100 | Do nothing | WATCH |
| 10 | SHIB/USD | 3.655e-06 | 53.960 | 41.779 | +1.84% | -0.22% | 2.33x | 8.2 | 2026-11-30T14:34:31.041690+00:00 | Not calibrated | MODERATE 57/100 | HIGH 66/100 | Watch | WATCH |
| 11 | WIF/USD | 0.1378 | 52.838 | 34.899 | +0.95% | +0.59% | 3.42x | 7.3 | 2026-11-30T14:34:31.041690+00:00 | Not calibrated | STRONG 81/100 | HIGH 60/100 | Watch | WATCH |
| 12 | DOT/USD | 0.6421 | 47.939 | 44.427 | +1.81% | +0.50% | 1.10x | 1.6 | 2026-11-30T14:34:31.041690+00:00 | Not calibrated | MODERATE 59/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SKY/USD | 69.153 | 0.05076 | +2.38% | 6.39x |
| 2 | USELESS/USD | 68.062 | 0.07957 | +1.16% | 1.73x |
| 3 | XNY/USD | 66.285 | 0.004784 | +0.04% | 1.57x |
| 4 | ZEC/USD | 66.097 | 767.77 | +1.85% | 1.18x |
| 5 | SYRUP/USD | 65.451 | 0.07335 | +0.65% | 1.35x |
| 6 | RE/USD | 64.878 | 0.21771 | -2.01% | 1.05x |
| 7 | 2Z/USD | 64.214 | 0.01673 | -0.72% | 2.24x |
| 8 | XDG/USD | 62.460 | 0.0582416 | +0.33% | 0.37x |
| 9 | XLM/USD | 48.374 | 0.122838 | +0.37% | 4.93x |
| 10 | DOT/USD | 44.427 | 0.6421 | +0.50% | 1.10x |
| 11 | SHIB/USD | 41.779 | 3.655e-06 | -0.22% | 2.33x |
| 12 | WIF/USD | 34.899 | 0.1378 | +0.59% | 3.42x |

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

- Persisted scans: 2456; predictions: 21815; observations: 1488110.
- Matured sampled outcomes across 1/6/24/48h: 56399; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 187 (sampled only; not a success-rate estimate).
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

**Writer:** 46439543225 · **Generation:** 2456 · **Legacy run:** 46439543225
**Main quote time:** 2026-11-30T14:34:38.095467+00:00 · **Legacy report time:** 2026-11-30T14:35:33.958185+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SKY/USD ⭐ | 0.05076 | 96.05 | +2.38% | 6.39x | STRONG 100/100 | VERY_HIGH 72/100 | Watch |
| 2 | USELESS/USD ⭐ | 0.07957 | 81.11 | +1.16% | 1.73x | STRONG 86/100 | VERY_HIGH 72/100 | Watch |
| 3 | ZEC/USD ⭐ | 767.77 | 77.17 | +1.85% | 1.18x | STRONG 79/100 | HIGH 68/100 | Watch |
| 4 | 2Z/USD ⭐ | 0.01673 | 72.97 | -0.72% | 2.24x | MODERATE 66/100 | EXTREME 85/100 | Do nothing |
| 5 | XNY/USD | 0.004784 | 72.20 | +0.04% | 1.57x | MODERATE 66/100 | VERY_HIGH 73/100 | Watch |
| 6 | SYRUP/USD ⭐ | 0.07335 | 72.20 | +0.65% | 1.35x | STRONG 81/100 | VERY_HIGH 79/100 | Watch |
| 7 | XLM/USD ⭐ | 0.122838 | 65.20 | +0.37% | 4.93x | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 8 | XDG/USD | 0.0582416 | 57.82 | +0.33% | 0.37x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 9 | RE/USD | 0.21771 | 55.34 | -2.01% | 1.05x | WEAK 28/100 | EXTREME 89/100 | Do nothing |
| 10 | SHIB/USD | 3.655e-06 | 53.96 | -0.22% | 2.33x | MODERATE 57/100 | HIGH 66/100 | Watch |
| 11 | WIF/USD | 0.1378 | 52.84 | +0.59% | 3.42x | STRONG 81/100 | HIGH 60/100 | Watch |
| 12 | DOT/USD ⭐ | 0.6421 | 47.94 | +0.50% | 1.10x | MODERATE 69/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SKY/USD ⭐ | 0.05054 | 86.09 | +1.50% | 6.99x | 5814 | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 2 | USELESS/USD ⭐ | 0.07957 | 86.07 | +1.84% | 7.95x | 2536 | STRONG 98/100 | VERY_HIGH 72/100 | Watch |
| 3 | ZEC/USD ⭐ | 766.28 | 73.67 | +2.31% | 2.09x | 24499 | STRONG 97/100 | HIGH 61/100 | Consider small entry |
| 4 | SYRUP/USD ⭐ | 0.07335 | 71.00 | +1.61% | 1.14x | 2014 | STRONG 76/100 | VERY_HIGH 80/100 | Watch |
| 5 | 2Z/USD ⭐ | 0.01673 | 69.22 | +0.42% | 2.40x | 1641 | STRONG 90/100 | VERY_HIGH 79/100 | Watch |
| 6 | XLM/USD ⭐ | 0.122668 | 63.47 | +0.78% | 5.19x | 7953 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 7 | DOT/USD ⭐ | 0.6426 | 59.93 | +1.12% | 1.41x | 8072 | STRONG 85/100 | HIGH 60/100 | Watch |
| 8 | ATOM/USD | 1.1891 | 54.05 | +0.94% | 1.08x | 2583 | MODERATE 57/100 | VERY_HIGH 80/100 | Watch |

**Same-run overlap:** SKY/USD, USELESS/USD, ZEC/USD, 2Z/USD, SYRUP/USD, XLM/USD, DOT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
