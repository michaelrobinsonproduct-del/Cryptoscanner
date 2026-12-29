# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T02:52:33.362446+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52436066970
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 002e0b0afb0c4a1aa121e2ac7858334228aa6849 (atomic ledger/results publication)
**Ledger generation:** 5744 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.04162 | 70.593 | 53.415 | +1.91% | +0.44% | 2.64x | 7.2 | 2026-12-29T02:52:26.887821+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | AKE/USD | 0.00040592 | 66.254 | 57.826 | +9.18% | +0.90% | 1.39x | 37.0 | 2026-12-29T02:52:26.887821+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.11007 | 58.936 | 60.837 | +3.25% | +0.86% | 0.38x | 10.0 | 2026-12-29T02:52:26.887821+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | VVV/USD | 37.072 | 57.347 | 57.191 | +0.97% | -0.13% | 1.08x | 9.2 | 2026-12-29T02:52:26.887821+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 5 | CC/USD | 0.08913 | 54.836 | 46.467 | +0.71% | +0.18% | 1.75x | 2.2 | 2026-12-29T02:52:26.887821+00:00 | Not calibrated | MODERATE 62/100 | HIGH 55/100 | Watch | WATCH |
| 6 | HBAR/USD | 0.04568 | 54.552 | 42.709 | +0.53% | -0.63% | 2.62x | 4.4 | 2026-12-29T02:52:26.887821+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 7 | JTO/USD | 0.17489 | 54.522 | 51.712 | +3.61% | +0.17% | 1.20x | 9.2 | 2026-12-29T02:52:26.887821+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 8 | UNI/USD | 4.6569 | 54.249 | 40.915 | +0.43% | -0.33% | 4.89x | 5.8 | 2026-12-29T02:52:26.887821+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 9 | ADA/USD | 0.12383 | 51.633 | 38.660 | +0.29% | -0.41% | 12.73x | 7.0 | 2026-12-29T02:52:26.887821+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 10 | ZAMA/USD | 0.0292 | 49.932 | 35.461 | +0.90% | +0.07% | 2.41x | 3.4 | 2026-12-29T02:52:26.887821+00:00 | Not calibrated | STRONG 70/100 | HIGH 67/100 | Watch | WATCH |
| 11 | PENGU/USD | 0.003182 | 45.623 | 31.878 | +0.35% | -0.25% | 5.51x | 6.3 | 2026-12-29T02:52:26.887821+00:00 | Not calibrated | MODERATE 53/100 | HIGH 66/100 | Watch | WATCH |
| 12 | PUMP/USD | 0.003518 | 39.063 | 51.581 | +0.69% | -0.65% | 0.07x | 8.5 | 2026-12-29T02:52:26.887821+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 60.837 | 0.11007 | +0.86% | 0.38x |
| 2 | AKE/USD | 57.826 | 0.00040592 | +0.90% | 1.39x |
| 3 | VVV/USD | 57.191 | 37.072 | -0.13% | 1.08x |
| 4 | NIGHT/USD | 53.415 | 0.04162 | +0.44% | 2.64x |
| 5 | JTO/USD | 51.712 | 0.17489 | +0.17% | 1.20x |
| 6 | PUMP/USD | 51.581 | 0.003518 | -0.65% | 0.07x |
| 7 | CC/USD | 46.467 | 0.08913 | +0.18% | 1.75x |
| 8 | HBAR/USD | 42.709 | 0.04568 | -0.63% | 2.62x |
| 9 | UNI/USD | 40.915 | 4.6569 | -0.33% | 4.89x |
| 10 | ADA/USD | 38.660 | 0.12383 | -0.41% | 12.73x |
| 11 | ZAMA/USD | 35.461 | 0.0292 | +0.07% | 2.41x |
| 12 | PENGU/USD | 31.878 | 0.003182 | -0.25% | 5.51x |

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

- Persisted scans: 5744; predictions: 55037; observations: 3468740.
- Matured sampled outcomes across 1/6/24/48h: 167847; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1137 (sampled only; not a success-rate estimate).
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

**Writer:** 52436066970 · **Generation:** 5744 · **Legacy run:** 52436066970
**Main quote time:** 2026-12-29T02:52:33.362446+00:00 · **Legacy report time:** 2026-12-29T02:53:06.598653+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.04162 | 70.59 | +0.44% | 2.64x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | AKE/USD ⭐ | 0.00040592 | 66.25 | +0.90% | 1.39x | STRONG 73/100 | VERY_HIGH 79/100 | Watch |
| 3 | ALGO/USD | 0.11007 | 58.94 | +0.86% | 0.38x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 4 | VVV/USD | 37.072 | 57.35 | -0.13% | 1.08x | WEAK 39/100 | HIGH 68/100 | Watch |
| 5 | CC/USD ⭐ | 0.08913 | 54.84 | +0.18% | 1.75x | STRONG 72/100 | HIGH 55/100 | Watch |
| 6 | HBAR/USD | 0.04568 | 54.55 | -0.63% | 2.62x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 7 | JTO/USD ⭐ | 0.17489 | 54.52 | +0.17% | 1.20x | MODERATE 62/100 | VERY_HIGH 74/100 | Watch |
| 8 | UNI/USD | 4.6569 | 54.25 | -0.33% | 4.89x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 9 | ADA/USD | 0.12383 | 51.63 | -0.41% | 12.73x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 10 | ZAMA/USD | 0.0292 | 49.93 | +0.07% | 2.41x | STRONG 70/100 | HIGH 67/100 | Watch |
| 11 | PENGU/USD | 0.003182 | 45.62 | -0.25% | 5.51x | MODERATE 53/100 | HIGH 66/100 | Watch |
| 12 | PUMP/USD | 0.003518 | 39.06 | -0.65% | 0.07x | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | AKE/USD ⭐ | 0.00040744 | 75.07 | +0.90% | 1.39x | 3673 | STRONG 83/100 | VERY_HIGH 79/100 | Watch |
| 2 | NIGHT/USD ⭐ | 0.04162 | 66.38 | +0.44% | 2.64x | 29045 | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 3 | JTO/USD ⭐ | 0.17489 | 63.09 | +0.17% | 1.20x | 2146 | MODERATE 57/100 | EXTREME 86/100 | Do nothing |
| 4 | CC/USD ⭐ | 0.0892 | 46.38 | +0.18% | 1.75x | 10696 | MODERATE 68/100 | HIGH 55/100 | Watch |

**Same-run overlap:** NIGHT/USD, AKE/USD, CC/USD, JTO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
