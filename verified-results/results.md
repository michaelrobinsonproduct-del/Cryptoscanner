# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-26T15:11:42.251350+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51965389127
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 34c4f12919c3fd28c9043b0fb240bf348979c985 (atomic ledger/results publication)
**Ledger generation:** 5484 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 16.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 178.2866 | 87.147 | 70.230 | +2.62% | +0.38% | 3.43x | 6.3 | 2026-12-26T15:11:37.964442+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | FUN/USD | 0.00915 | 68.684 | 70.299 | +6.40% | -0.22% | 0.95x | 10.9 | 2026-12-26T15:11:37.964442+00:00 | Not calibrated | WEAK 34/100 | EXTREME 86/100 | Do nothing | WATCH |
| 3 | MON/USD | 0.00915 | 60.131 | 36.203 | +0.88% | +1.79% | 2.97x | 10.9 | 2026-12-26T15:11:37.964442+00:00 | Not calibrated | STRONG 80/100 | HIGH 66/100 | Watch | WATCH |
| 4 | VVV/USD | 33.095 | 60.126 | 46.633 | +2.01% | -0.30% | 11.62x | 5.7 | 2026-12-26T15:11:37.964442+00:00 | Not calibrated | MODERATE 60/100 | HIGH 66/100 | Watch | WATCH |
| 5 | CAP/USD | 0.108237 | 59.995 | 62.402 | +3.30% | -0.50% | 1.01x | 0.1 | 2026-12-26T15:11:37.964442+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 6 | DCR/USD | 7.697 | 48.430 | 32.650 | +1.21% | +0.16% | 14.93x | 13.0 | 2026-12-26T15:11:37.964442+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | GWEI/USD | 0.018182 | 47.902 | 21.890 | +1.43% | +2.20% | 4.90x | 42.1 | 2026-12-26T15:11:37.964442+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 8 | CC/USD | 0.09054 | 45.468 | 49.069 | +2.06% | +0.30% | 0.49x | 6.6 | 2026-12-26T15:11:37.964442+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | AI/USD | 0.01208 | 35.606 | 36.375 | +1.34% | -0.42% | 1.13x | 8.3 | 2026-12-26T15:11:37.964442+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 80/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | FUN/USD | 70.299 | 0.00915 | -0.22% | 0.95x |
| 2 | TAO/USD | 70.230 | 178.2866 | +0.38% | 3.43x |
| 3 | CAP/USD | 62.402 | 0.108237 | -0.50% | 1.01x |
| 4 | CC/USD | 49.069 | 0.09054 | +0.30% | 0.49x |
| 5 | VVV/USD | 46.633 | 33.095 | -0.30% | 11.62x |
| 6 | AI/USD | 36.375 | 0.01208 | -0.42% | 1.13x |
| 7 | MON/USD | 36.203 | 0.00915 | +1.79% | 2.97x |
| 8 | DCR/USD | 32.650 | 7.697 | +0.16% | 14.93x |
| 9 | GWEI/USD | 21.890 | 0.018182 | +2.20% | 4.90x |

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

- Persisted scans: 5484; predictions: 53109; observations: 3311660.
- Matured sampled outcomes across 1/6/24/48h: 160014; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1133 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51965389127 · **Generation:** 5484 · **Legacy run:** 51965389127
**Main quote time:** 2026-12-26T15:11:42.251350+00:00 · **Legacy report time:** 2026-12-26T15:12:13.470562+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 178.2866 | 87.15 | +0.38% | 3.43x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | FUN/USD | 0.00915 | 68.68 | -0.22% | 0.95x | WEAK 34/100 | EXTREME 86/100 | Do nothing |
| 3 | MON/USD ⭐ | 0.00915 | 60.13 | +1.79% | 2.97x | STRONG 90/100 | HIGH 66/100 | Consider small entry |
| 4 | VVV/USD | 33.095 | 60.13 | -0.30% | 11.62x | MODERATE 60/100 | HIGH 66/100 | Watch |
| 5 | CAP/USD | 0.108237 | 59.99 | -0.50% | 1.01x | WEAK 40/100 | HIGH 68/100 | Watch |
| 6 | DCR/USD ⭐ | 7.697 | 48.43 | +0.16% | 14.93x | STRONG 74/100 | VERY_HIGH 73/100 | Watch |
| 7 | GWEI/USD ⭐ | 0.018182 | 47.90 | +2.20% | 4.90x | STRONG 74/100 | VERY_HIGH 82/100 | Watch |
| 8 | CC/USD | 0.09054 | 45.47 | +0.30% | 0.49x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 9 | AI/USD | 0.01208 | 35.61 | -0.42% | 1.13x | WEAK 28/100 | VERY_HIGH 80/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 178.2866 | 77.64 | +0.38% | 3.43x | 10929 | STRONG 99/100 | HIGH 61/100 | Consider small entry |
| 2 | MON/USD ⭐ | 0.00915 | 49.12 | +1.79% | 2.97x | 3302 | STRONG 80/100 | VERY_HIGH 72/100 | Watch |
| 3 | GWEI/USD ⭐ | 0.018067 | 44.47 | +2.20% | 4.90x | 2242 | STRONG 77/100 | VERY_HIGH 72/100 | Watch |
| 4 | DCR/USD ⭐ | 7.704 | 40.18 | +0.16% | 14.93x | 1881 | STRONG 70/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** TAO/USD, MON/USD, DCR/USD, GWEI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
