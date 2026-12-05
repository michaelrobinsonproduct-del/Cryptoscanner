# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T12:10:32.818904+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47517705479
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 92adf25b026943f441d696bd7d68d35b769e8994 (atomic ledger/results publication)
**Ledger generation:** 3123 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SKY/USD | 0.04237 | 87.650 | 70.762 | +5.92% | +0.38% | 2.98x | 11.8 | 2026-12-05T12:10:25.947977+00:00 | Not calibrated | STRONG 94/100 | HIGH 66/100 | Consider small entry | WATCH |
| 2 | ASTER/USD | 0.36772 | 83.409 | 77.986 | +8.01% | +0.01% | 1.54x | 13.9 | 2026-12-05T12:10:25.947977+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 3 | CT/USD | 0.134 | 80.502 | 57.926 | +7.98% | +1.52% | 4.50x | 37.3 | 2026-12-05T12:10:25.947977+00:00 | Not calibrated | STRONG 80/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 4 | VVV/USD | 22.841 | 78.256 | 84.925 | +5.65% | -0.23% | 0.45x | 19.3 | 2026-12-05T12:10:25.947977+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 5 | TON/USD | 0.718 | 77.792 | 64.179 | +4.51% | -0.28% | 4.31x | 13.9 | 2026-12-05T12:10:25.947977+00:00 | Not calibrated | MODERATE 64/100 | HIGH 67/100 | Watch | WATCH |
| 6 | BILL/USD | 0.003471 | 76.286 | 69.083 | +9.15% | +1.22% | 1.11x | 17.2 | 2026-12-05T12:10:25.947977+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | XLM/USD | 0.105786 | 66.148 | 65.624 | +1.97% | +0.03% | 1.04x | 6.3 | 2026-12-05T12:10:25.947977+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 8 | UNI/USD | 3.7323 | 63.414 | 50.181 | +0.37% | -0.22% | 2.44x | 14.8 | 2026-12-05T12:10:25.947977+00:00 | Not calibrated | MODERATE 57/100 | HIGH 67/100 | Watch | WATCH |
| 9 | MON/USD | 0.00773 | 50.731 | 40.089 | +1.05% | +0.78% | 1.67x | 13.0 | 2026-12-05T12:10:25.947977+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 10 | LIGHTER/USD | 2.066 | 50.471 | 34.019 | +0.34% | +0.29% | 12.61x | 24.2 | 2026-12-05T12:10:25.947977+00:00 | Not calibrated | STRONG 70/100 | HIGH 67/100 | Watch | WATCH |
| 11 | JTO/USD | 0.1589 | 46.498 | 28.268 | +0.84% | +0.65% | 5.45x | 17.7 | 2026-12-05T12:10:25.947977+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 12 | SENT/USD | 0.02123 | 35.656 | 34.775 | +1.11% | +0.50% | 0.84x | 8.0 | 2026-12-05T12:10:25.947977+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 74/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 84.925 | 22.841 | -0.23% | 0.45x |
| 2 | ASTER/USD | 77.986 | 0.36772 | +0.01% | 1.54x |
| 3 | SKY/USD | 70.762 | 0.04237 | +0.38% | 2.98x |
| 4 | BILL/USD | 69.083 | 0.003471 | +1.22% | 1.11x |
| 5 | XLM/USD | 65.624 | 0.105786 | +0.03% | 1.04x |
| 6 | TON/USD | 64.179 | 0.718 | -0.28% | 4.31x |
| 7 | CT/USD | 57.926 | 0.134 | +1.52% | 4.50x |
| 8 | UNI/USD | 50.181 | 3.7323 | -0.22% | 2.44x |
| 9 | MON/USD | 40.089 | 0.00773 | +0.78% | 1.67x |
| 10 | SENT/USD | 34.775 | 0.02123 | +0.50% | 0.84x |
| 11 | LIGHTER/USD | 34.019 | 2.066 | +0.29% | 12.61x |
| 12 | JTO/USD | 28.268 | 0.1589 | +0.65% | 5.45x |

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

- Persisted scans: 3123; predictions: 28475; observations: 1894007.
- Matured sampled outcomes across 1/6/24/48h: 78653; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 418 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47517705479 · **Generation:** 3123 · **Legacy run:** 47517705479
**Main quote time:** 2026-12-05T12:10:32.818904+00:00 · **Legacy report time:** 2026-12-05T12:11:07.535405+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SKY/USD ⭐ | 0.04237 | 87.65 | +0.38% | 2.98x | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 2 | ASTER/USD | 0.36772 | 83.41 | +0.01% | 1.54x | STRONG 72/100 | HIGH 61/100 | Watch |
| 3 | CT/USD ⭐ | 0.134 | 80.50 | +1.52% | 4.50x | STRONG 90/100 | VERY_HIGH 79/100 | Watch |
| 4 | VVV/USD | 22.841 | 78.26 | -0.23% | 0.45x | WEAK 39/100 | VERY_HIGH 82/100 | Watch |
| 5 | TON/USD | 0.718 | 77.79 | -0.28% | 4.31x | MODERATE 64/100 | HIGH 67/100 | Watch |
| 6 | BILL/USD ⭐ | 0.003471 | 76.29 | +1.22% | 1.11x | STRONG 78/100 | VERY_HIGH 73/100 | Watch |
| 7 | XLM/USD | 0.105786 | 66.15 | +0.03% | 1.04x | MODERATE 58/100 | HIGH 62/100 | Watch |
| 8 | UNI/USD | 3.7323 | 63.41 | -0.22% | 2.44x | MODERATE 57/100 | HIGH 67/100 | Watch |
| 9 | MON/USD | 0.00773 | 50.73 | +0.78% | 1.67x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 10 | LIGHTER/USD | 2.066 | 50.47 | +0.29% | 12.61x | STRONG 70/100 | HIGH 67/100 | Watch |
| 11 | JTO/USD | 0.1589 | 46.50 | +0.65% | 5.45x | STRONG 73/100 | VERY_HIGH 73/100 | Watch |
| 12 | SENT/USD | 0.02123 | 35.66 | +0.50% | 0.84x | MODERATE 48/100 | VERY_HIGH 74/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SKY/USD ⭐ | 0.04235 | 82.17 | +0.38% | 2.98x | 6170 | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 2 | CT/USD ⭐ | 0.134 | 78.20 | +1.52% | 4.50x | 2005 | STRONG 94/100 | VERY_HIGH 79/100 | Watch |
| 3 | BILL/USD ⭐ | 0.003478 | 75.73 | +1.22% | 1.11x | 3705 | STRONG 78/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** SKY/USD, CT/USD, BILL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
