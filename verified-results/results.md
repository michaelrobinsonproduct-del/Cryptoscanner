# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T02:41:16.580098+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50210472597
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ee9a476c0ae8074606c9534ceb2a0bf5807364cd (atomic ledger/results publication)
**Ledger generation:** 4548 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 599; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SUI/USD | 0.5616 | 73.359 | 58.626 | +0.65% | -0.05% | 3.17x | 1.8 | 2026-12-18T02:41:08.839057+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 2 | LINK/USD | 7.49804 | 73.281 | 57.043 | +0.66% | +0.25% | 3.13x | 5.1 | 2026-12-18T02:41:08.839057+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ADA/USD | 0.128127 | 67.532 | 58.633 | +0.92% | -0.16% | 1.97x | 5.6 | 2026-12-18T02:41:08.839057+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ENA/USD | 0.1163 | 66.243 | 51.243 | +0.69% | +0.00% | 9.95x | 17.2 | 2026-12-18T02:41:08.839057+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 5 | DOT/USD | 0.5773 | 63.930 | 48.584 | +1.35% | +0.07% | 15.84x | 1.7 | 2026-12-18T02:41:08.839057+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 6 | WLD/USD | 0.2275 | 63.541 | 58.557 | +2.80% | +0.09% | 1.45x | 8.8 | 2026-12-18T02:41:08.839057+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 7 | STRK/USD | 0.04181 | 54.184 | 48.451 | +2.63% | +0.84% | 1.15x | 14.3 | 2026-12-18T02:41:08.839057+00:00 | Not calibrated | MODERATE 57/100 | HIGH 68/100 | Watch | WATCH |
| 8 | TRX/USD | 0.278945 | 53.913 | 41.154 | +0.26% | +0.07% | 2.24x | 1.3 | 2026-12-18T02:41:08.839057+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 9 | CAP/USD | 0.093318 | 51.385 | 58.699 | +1.68% | -0.85% | 0.69x | 5.4 | 2026-12-18T02:41:08.839057+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | NIGHT/USD | 0.03538 | 47.807 | 50.223 | +1.09% | +0.43% | 0.55x | 8.5 | 2026-12-18T02:41:08.839057+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | MON/USD | 0.00799 | 31.164 | 38.039 | +0.25% | -0.13% | 0.38x | 25.1 | 2026-12-18T02:41:08.839057+00:00 | Not calibrated | WEAK 11/100 | EXTREME 88/100 | Do nothing | WATCH |
| 12 | PROS/USD | 0.6855 | 30.514 | 32.223 | +0.35% | +0.48% | 0.59x | 2.9 | 2026-12-18T02:41:08.839057+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 82/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CAP/USD | 58.699 | 0.093318 | -0.85% | 0.69x |
| 2 | ADA/USD | 58.633 | 0.128127 | -0.16% | 1.97x |
| 3 | SUI/USD | 58.626 | 0.5616 | -0.05% | 3.17x |
| 4 | WLD/USD | 58.557 | 0.2275 | +0.09% | 1.45x |
| 5 | LINK/USD | 57.043 | 7.49804 | +0.25% | 3.13x |
| 6 | ENA/USD | 51.243 | 0.1163 | +0.00% | 9.95x |
| 7 | NIGHT/USD | 50.223 | 0.03538 | +0.43% | 0.55x |
| 8 | DOT/USD | 48.584 | 0.5773 | +0.07% | 15.84x |
| 9 | STRK/USD | 48.451 | 0.04181 | +0.84% | 1.15x |
| 10 | TRX/USD | 41.154 | 0.278945 | +0.07% | 2.24x |
| 11 | MON/USD | 38.039 | 0.00799 | -0.13% | 0.38x |
| 12 | PROS/USD | 32.223 | 0.6855 | +0.48% | 0.59x |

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

- Persisted scans: 4548; predictions: 44448; observations: 2748751.
- Matured sampled outcomes across 1/6/24/48h: 132407; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50210472597 · **Generation:** 4548 · **Legacy run:** 50210472597
**Main quote time:** 2026-12-18T02:41:16.580098+00:00 · **Legacy report time:** 2026-12-18T02:41:49.708822+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SUI/USD | 0.5616 | 73.36 | -0.05% | 3.17x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 2 | LINK/USD ⭐ | 7.49804 | 73.28 | +0.25% | 3.13x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ADA/USD | 0.128127 | 67.53 | -0.16% | 1.97x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 4 | ENA/USD | 0.1163 | 66.24 | +0.00% | 9.95x | STRONG 73/100 | HIGH 61/100 | Watch |
| 5 | DOT/USD ⭐ | 0.5773 | 63.93 | +0.07% | 15.84x | STRONG 87/100 | HIGH 55/100 | Watch |
| 6 | WLD/USD ⭐ | 0.2275 | 63.54 | +0.09% | 1.45x | STRONG 77/100 | HIGH 55/100 | Watch |
| 7 | STRK/USD ⭐ | 0.04181 | 54.18 | +0.84% | 1.15x | MODERATE 67/100 | HIGH 68/100 | Watch |
| 8 | TRX/USD | 0.278945 | 53.91 | +0.07% | 2.24x | STRONG 72/100 | HIGH 55/100 | Watch |
| 9 | CAP/USD | 0.093318 | 51.39 | -0.85% | 0.69x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | NIGHT/USD | 0.03538 | 47.81 | +0.43% | 0.55x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 11 | MON/USD | 0.00799 | 31.16 | -0.13% | 0.38x | WEAK 11/100 | EXTREME 88/100 | Do nothing |
| 12 | PROS/USD | 0.6855 | 30.51 | +0.48% | 0.59x | MODERATE 45/100 | VERY_HIGH 82/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | WLD/USD ⭐ | 0.2275 | 65.71 | +0.09% | 1.45x | 10850 | STRONG 73/100 | HIGH 61/100 | Watch |
| 2 | STRK/USD ⭐ | 0.04182 | 61.29 | +0.84% | 1.15x | 4643 | STRONG 71/100 | HIGH 68/100 | Watch |
| 3 | DOT/USD ⭐ | 0.5773 | 53.55 | +0.07% | 15.84x | 12435 | STRONG 82/100 | HIGH 55/100 | Watch |
| 4 | LINK/USD ⭐ | 7.48584 | 53.46 | +0.25% | 3.13x | 9762 | STRONG 92/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** LINK/USD, DOT/USD, WLD/USD, STRK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
