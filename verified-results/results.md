# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-28T13:57:16.695630+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52309344033
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9ea5fe542000a205e9c84634831b5cf98d6c853f (atomic ledger/results publication)
**Ledger generation:** 5675 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 33.004 | 83.566 | 62.904 | +2.54% | +1.13% | 73.80x | 10.0 | 2026-12-28T13:57:13.384266+00:00 | Not calibrated | STRONG 92/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | ALGO/USD | 0.10438 | 66.783 | 52.151 | +2.12% | +0.93% | 2.00x | 9.6 | 2026-12-28T13:57:13.384266+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 3 | CAP/USD | 0.103726 | 51.624 | 45.030 | +2.44% | +0.26% | 1.53x | 19.3 | 2026-12-28T13:57:13.384266+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 4 | AKE/USD | 0.00037979 | 48.596 | 57.981 | +7.41% | -2.09% | 1.11x | 36.7 | 2026-12-28T13:57:13.384266+00:00 | Not calibrated | WEAK 19/100 | EXTREME 96/100 | Do nothing | WATCH |
| 5 | RIVER/USD | 1.385 | 37.049 | 53.052 | +4.06% | -2.15% | 0.47x | 15.9 | 2026-12-28T13:57:13.384266+00:00 | Not calibrated | WEAK 19/100 | EXTREME 91/100 | Do nothing | WATCH |
| 6 | DGAI/USD | 0.71558 | 29.602 | 28.487 | +0.37% | +0.22% | 1.00x | 34.4 | 2026-12-28T13:57:13.384266+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 74/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 62.904 | 33.004 | +1.13% | 73.80x |
| 2 | AKE/USD | 57.981 | 0.00037979 | -2.09% | 1.11x |
| 3 | RIVER/USD | 53.052 | 1.385 | -2.15% | 0.47x |
| 4 | ALGO/USD | 52.151 | 0.10438 | +0.93% | 2.00x |
| 5 | CAP/USD | 45.030 | 0.103726 | +0.26% | 1.53x |
| 6 | DGAI/USD | 28.487 | 0.71558 | +0.22% | 1.00x |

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

- Persisted scans: 5675; predictions: 54468; observations: 3427010.
- Matured sampled outcomes across 1/6/24/48h: 166221; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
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

**Writer:** 52309344033 · **Generation:** 5675 · **Legacy run:** 52309344033
**Main quote time:** 2026-12-28T13:57:16.695630+00:00 · **Legacy report time:** 2026-12-28T13:57:42.432758+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 33.004 | 83.57 | +1.13% | 73.80x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | ALGO/USD ⭐ | 0.10438 | 66.78 | +0.93% | 2.00x | STRONG 88/100 | HIGH 55/100 | Consider small entry |
| 3 | CAP/USD ⭐ | 0.103726 | 51.62 | +0.26% | 1.53x | STRONG 76/100 | HIGH 61/100 | Consider small entry |
| 4 | AKE/USD | 0.00037979 | 48.60 | -2.09% | 1.11x | WEAK 19/100 | EXTREME 96/100 | Do nothing |
| 5 | RIVER/USD | 1.385 | 37.05 | -2.15% | 0.47x | WEAK 19/100 | EXTREME 91/100 | Do nothing |
| 6 | DGAI/USD ⭐ | 0.71558 | 29.60 | +0.22% | 1.00x | MODERATE 50/100 | VERY_HIGH 74/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 33.004 | 77.59 | +1.13% | 73.80x | 6294 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ALGO/USD ⭐ | 0.10438 | 61.51 | +0.93% | 2.00x | 5331 | STRONG 81/100 | HIGH 61/100 | Consider small entry |
| 3 | CAP/USD ⭐ | 0.103817 | 59.85 | +0.26% | 1.53x | 5947 | STRONG 75/100 | HIGH 67/100 | Consider small entry |
| 4 | DGAI/USD ⭐ | 0.71565 | 35.13 | +0.22% | 1.00x | 42144 | MODERATE 53/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** VVV/USD, ALGO/USD, CAP/USD, DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
