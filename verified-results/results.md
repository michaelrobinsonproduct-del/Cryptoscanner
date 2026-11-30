# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T17:44:54.628677+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46475759066
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 03d85e232575c125f0e8edf9cbeacf21124b2665 (atomic ledger/results publication)
**Ledger generation:** 2474 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CAP/USD | 0.094897 | 77.858 | 57.172 | +3.98% | +1.14% | 3.60x | 6.0 | 2026-11-30T17:44:45.596495+00:00 | Not calibrated | STRONG 94/100 | HIGH 60/100 | Consider small entry | WATCH |
| 2 | XDG/USD | 0.0582243 | 75.192 | 64.480 | +1.37% | +0.22% | 1.96x | 0.2 | 2026-11-30T17:44:45.596495+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | SKY/USD | 0.04925 | 71.328 | 67.796 | +5.12% | -0.08% | 1.39x | 8.1 | 2026-11-30T17:44:45.596495+00:00 | Not calibrated | MODERATE 56/100 | HIGH 66/100 | Watch | WATCH |
| 4 | ZEC/USD | 773.54 | 67.841 | 74.368 | +3.08% | -0.16% | 0.43x | 4.4 | 2026-11-30T17:44:45.596495+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | 2Z/USD | 0.01752 | 62.938 | 65.180 | +11.73% | -3.45% | 2.60x | 22.9 | 2026-11-30T17:44:45.596495+00:00 | Not calibrated | MODERATE 51/100 | EXTREME 89/100 | Do nothing | WATCH |
| 6 | XNY/USD | 0.004818 | 60.849 | 70.660 | +7.66% | -0.33% | 0.19x | 10.4 | 2026-11-30T17:44:45.596495+00:00 | Not calibrated | WEAK 30/100 | EXTREME 94/100 | Do nothing | WATCH |
| 7 | TRUMP/USD | 0.741 | 56.419 | 55.398 | +4.51% | -1.46% | 1.83x | 22.9 | 2026-11-30T17:44:45.596495+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 8 | DOT/USD | 0.6405 | 55.321 | 42.185 | +1.55% | -0.37% | 10.06x | 3.1 | 2026-11-30T17:44:45.596495+00:00 | Not calibrated | MODERATE 58/100 | HIGH 66/100 | Watch | WATCH |
| 9 | NEAR/USD | 2.983 | 51.068 | 60.003 | +0.98% | +0.02% | 0.10x | 3.7 | 2026-11-30T17:44:45.596495+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | SENT/USD | 0.024654 | 44.968 | 52.145 | +3.35% | -0.55% | 0.56x | 4.1 | 2026-11-30T17:44:45.596495+00:00 | Not calibrated | WEAK 27/100 | EXTREME 88/100 | Do nothing | WATCH |
| 11 | AVAX/USD | 6.417 | 39.294 | 46.446 | +0.49% | -0.08% | 0.32x | 1.6 | 2026-11-30T17:44:45.596495+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | CC/USD | 0.07468 | 37.193 | 37.156 | +0.44% | -0.37% | 1.19x | 1.3 | 2026-11-30T17:44:45.596495+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 74.368 | 773.54 | -0.16% | 0.43x |
| 2 | XNY/USD | 70.660 | 0.004818 | -0.33% | 0.19x |
| 3 | SKY/USD | 67.796 | 0.04925 | -0.08% | 1.39x |
| 4 | 2Z/USD | 65.180 | 0.01752 | -3.45% | 2.60x |
| 5 | XDG/USD | 64.480 | 0.0582243 | +0.22% | 1.96x |
| 6 | NEAR/USD | 60.003 | 2.983 | +0.02% | 0.10x |
| 7 | CAP/USD | 57.172 | 0.094897 | +1.14% | 3.60x |
| 8 | TRUMP/USD | 55.398 | 0.741 | -1.46% | 1.83x |
| 9 | SENT/USD | 52.145 | 0.024654 | -0.55% | 0.56x |
| 10 | AVAX/USD | 46.446 | 6.417 | -0.08% | 0.32x |
| 11 | DOT/USD | 42.185 | 0.6405 | -0.37% | 10.06x |
| 12 | CC/USD | 37.156 | 0.07468 | -0.37% | 1.19x |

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

- Persisted scans: 2474; predictions: 22030; observations: 1499088.
- Matured sampled outcomes across 1/6/24/48h: 57171; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 194 (sampled only; not a success-rate estimate).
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

**Writer:** 46475759066 · **Generation:** 2474 · **Legacy run:** 46475759066
**Main quote time:** 2026-11-30T17:44:54.628677+00:00 · **Legacy report time:** 2026-11-30T17:46:01.405144+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD ⭐ | 0.094897 | 77.86 | +1.14% | 3.60x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | XDG/USD ⭐ | 0.0582243 | 75.19 | +0.22% | 1.96x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 3 | SKY/USD | 0.04925 | 71.33 | -0.08% | 1.39x | MODERATE 56/100 | HIGH 66/100 | Watch |
| 4 | ZEC/USD | 773.54 | 67.84 | -0.16% | 0.43x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 5 | 2Z/USD | 0.01752 | 62.94 | -3.45% | 2.60x | MODERATE 51/100 | EXTREME 89/100 | Do nothing |
| 6 | XNY/USD | 0.004818 | 60.85 | -0.33% | 0.19x | WEAK 30/100 | EXTREME 94/100 | Do nothing |
| 7 | TRUMP/USD | 0.741 | 56.42 | -1.46% | 1.83x | WEAK 38/100 | VERY_HIGH 82/100 | Do nothing |
| 8 | DOT/USD | 0.6405 | 55.32 | -0.37% | 10.06x | MODERATE 58/100 | HIGH 66/100 | Watch |
| 9 | NEAR/USD | 2.983 | 51.07 | +0.02% | 0.10x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 10 | SENT/USD | 0.024654 | 44.97 | -0.55% | 0.56x | WEAK 27/100 | EXTREME 88/100 | Do nothing |
| 11 | AVAX/USD | 6.417 | 39.29 | -0.08% | 0.32x | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | CC/USD | 0.07468 | 37.19 | -0.37% | 1.19x | WEAK 29/100 | VERY_HIGH 73/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD ⭐ | 0.095254 | 80.72 | +0.67% | 2.83x | 6013 | STRONG 95/100 | VERY_HIGH 72/100 | Watch |
| 2 | XDG/USD ⭐ | 0.0581683 | 69.29 | +0.20% | 1.90x | 7427 | STRONG 90/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** CAP/USD, XDG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
