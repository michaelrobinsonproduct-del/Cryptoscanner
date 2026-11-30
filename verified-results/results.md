# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T22:21:44.784068+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46525923449
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 71dc2fe3584861d6bff402f660dd1db84068bba0 (atomic ledger/results publication)
**Ledger generation:** 2501 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 824.84 | 112.543 | 94.537 | +9.92% | +3.69% | 0.95x | 10.9 | 2026-11-30T22:21:37.953755+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 2 | NEAR/USD | 3.064 | 103.531 | 78.918 | +3.72% | +1.92% | 13.79x | 4.2 | 2026-11-30T22:21:37.953755+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XDG/USD | 0.0589416 | 91.794 | 72.392 | +2.62% | +0.88% | 10.99x | 0.3 | 2026-11-30T22:21:37.953755+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | AAVE/USD | 95.33 | 86.154 | 65.478 | +4.06% | +1.14% | 12.05x | 1.1 | 2026-11-30T22:21:37.953755+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | RE/USD | 0.22169 | 84.166 | 69.526 | +11.71% | -0.07% | 2.53x | 19.8 | 2026-11-30T22:21:37.953755+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 6 | HYPE/USD | 66.84 | 84.012 | 63.703 | +1.46% | +1.06% | 7.27x | 3.0 | 2026-11-30T22:21:37.953755+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | SUI/USD | 0.6636 | 80.752 | 62.033 | +1.22% | +0.74% | 3.28x | 3.0 | 2026-11-30T22:21:37.953755+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | DOT/USD | 0.6539 | 79.469 | 58.901 | +3.68% | +1.11% | 4.95x | 1.5 | 2026-11-30T22:21:37.953755+00:00 | Not calibrated | STRONG 95/100 | HIGH 60/100 | Consider small entry | WATCH |
| 9 | SOL/USD | 71.99 | 75.813 | 60.881 | +0.94% | +0.64% | 2.17x | 1.4 | 2026-11-30T22:21:37.953755+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 10 | XLM/USD | 0.123679 | 75.575 | 59.813 | +1.36% | +0.61% | 2.27x | 3.1 | 2026-11-30T22:21:37.953755+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 11 | XRP/USD | 0.94152 | 74.306 | 57.177 | +0.40% | +0.65% | 2.39x | 1.3 | 2026-11-30T22:21:37.953755+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 12 | ONDO/USD | 0.27855 | 41.189 | 35.417 | +0.43% | +0.65% | 1.25x | 3.2 | 2026-11-30T22:21:37.953755+00:00 | Not calibrated | MODERATE 56/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 94.537 | 824.84 | +3.69% | 0.95x |
| 2 | NEAR/USD | 78.918 | 3.064 | +1.92% | 13.79x |
| 3 | XDG/USD | 72.392 | 0.0589416 | +0.88% | 10.99x |
| 4 | RE/USD | 69.526 | 0.22169 | -0.07% | 2.53x |
| 5 | AAVE/USD | 65.478 | 95.33 | +1.14% | 12.05x |
| 6 | HYPE/USD | 63.703 | 66.84 | +1.06% | 7.27x |
| 7 | SUI/USD | 62.033 | 0.6636 | +0.74% | 3.28x |
| 8 | SOL/USD | 60.881 | 71.99 | +0.64% | 2.17x |
| 9 | XLM/USD | 59.813 | 0.123679 | +0.61% | 2.27x |
| 10 | DOT/USD | 58.901 | 0.6539 | +1.11% | 4.95x |
| 11 | XRP/USD | 57.177 | 0.94152 | +0.65% | 2.39x |
| 12 | ONDO/USD | 35.417 | 0.27855 | +0.65% | 1.25x |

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

- Persisted scans: 2501; predictions: 22308; observations: 1515558.
- Matured sampled outcomes across 1/6/24/48h: 58268; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 194 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46525923449 · **Generation:** 2501 · **Legacy run:** 46525923449
**Main quote time:** 2026-11-30T22:21:44.784068+00:00 · **Legacy report time:** 2026-11-30T22:22:52.589268+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 824.84 | 112.54 | +3.69% | 0.95x | STRONG 75/100 | VERY_HIGH 78/100 | Watch |
| 2 | NEAR/USD ⭐ | 3.064 | 103.53 | +1.92% | 13.79x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XDG/USD ⭐ | 0.0589416 | 91.79 | +0.88% | 10.99x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | AAVE/USD ⭐ | 95.33 | 86.15 | +1.14% | 12.05x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | RE/USD | 0.22169 | 84.17 | -0.07% | 2.53x | MODERATE 67/100 | VERY_HIGH 72/100 | Watch |
| 6 | HYPE/USD | 66.84 | 84.01 | +1.06% | 7.27x | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 7 | SUI/USD | 0.6636 | 80.75 | +0.74% | 3.28x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 8 | DOT/USD ⭐ | 0.6539 | 79.47 | +1.11% | 4.95x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 9 | SOL/USD | 71.99 | 75.81 | +0.64% | 2.17x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 10 | XLM/USD | 0.123679 | 75.58 | +0.61% | 2.27x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 11 | XRP/USD | 0.94152 | 74.31 | +0.65% | 2.39x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 12 | ONDO/USD | 0.27855 | 41.19 | +0.65% | 1.25x | MODERATE 56/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 3.0552 | 100.00 | +1.92% | 13.79x | 12815 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | DOT/USD ⭐ | 0.6529 | 86.80 | +1.11% | 4.95x | 9085 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 3 | AAVE/USD ⭐ | 94.97 | 84.31 | +1.14% | 12.05x | 3615 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XDG/USD ⭐ | 0.0587425 | 80.72 | +0.88% | 10.99x | 7171 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | SPACE/USD | 0.006138 | 80.19 | +3.74% | 1.25x | 4332 | STRONG 75/100 | VERY_HIGH 77/100 | Watch |
| 6 | USELESS/USD | 0.08124 | 78.54 | +0.81% | 2.29x | 2342 | STRONG 89/100 | HIGH 66/100 | Consider small entry |
| 7 | DRV/USD | 0.38438 | 69.57 | +0.46% | 1.13x | 5391 | MODERATE 55/100 | EXTREME 89/100 | Do nothing |

**Same-run overlap:** NEAR/USD, XDG/USD, AAVE/USD, DOT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
