# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-26T18:26:39.254713+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51988826296
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 89ade1a5a6ec11c1fcad4b52283fc02bc440c53f (atomic ledger/results publication)
**Ledger generation:** 5498 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 14.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 181.0721 | 96.023 | 79.728 | +4.23% | +0.82% | 2.22x | 9.7 | 2026-12-26T18:26:35.141017+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | CAP/USD | 0.108095 | 72.571 | 57.196 | +3.16% | +0.07% | 2.54x | 3.1 | 2026-12-26T18:26:35.141017+00:00 | Not calibrated | STRONG 81/100 | HIGH 60/100 | Watch | WATCH |
| 3 | VVV/USD | 33.501 | 69.404 | 55.946 | +3.26% | -0.31% | 8.65x | 8.4 | 2026-12-26T18:26:35.141017+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 4 | UNI/USD | 4.4919 | 54.779 | 37.422 | +0.47% | +0.47% | 180.85x | 6.0 | 2026-12-26T18:26:35.141017+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 5 | FUN/USD | 0.00901 | 49.599 | 47.798 | +4.77% | -0.22% | 1.29x | 33.4 | 2026-12-26T18:26:35.141017+00:00 | Not calibrated | WEAK 25/100 | EXTREME 85/100 | Do nothing | WATCH |
| 6 | CC/USD | 0.08912 | 44.610 | 35.962 | +0.46% | -0.37% | 2.05x | 9.0 | 2026-12-26T18:26:35.141017+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 7 | TON/USD | 0.737 | 29.800 | 27.326 | +0.41% | +0.27% | 1.11x | 13.6 | 2026-12-26T18:26:35.141017+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 80/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 79.728 | 181.0721 | +0.82% | 2.22x |
| 2 | CAP/USD | 57.196 | 0.108095 | +0.07% | 2.54x |
| 3 | VVV/USD | 55.946 | 33.501 | -0.31% | 8.65x |
| 4 | FUN/USD | 47.798 | 0.00901 | -0.22% | 1.29x |
| 5 | UNI/USD | 37.422 | 4.4919 | +0.47% | 180.85x |
| 6 | CC/USD | 35.962 | 0.08912 | -0.37% | 2.05x |
| 7 | TON/USD | 27.326 | 0.737 | +0.27% | 1.11x |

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

- Persisted scans: 5498; predictions: 53205; observations: 3320102.
- Matured sampled outcomes across 1/6/24/48h: 160521; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 51988826296 · **Generation:** 5498 · **Legacy run:** 51988826296
**Main quote time:** 2026-12-26T18:26:39.254713+00:00 · **Legacy report time:** 2026-12-26T18:27:09.089539+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 181.0721 | 96.02 | +0.82% | 2.22x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | CAP/USD ⭐ | 0.108095 | 72.57 | +0.07% | 2.54x | STRONG 91/100 | HIGH 60/100 | Watch |
| 3 | VVV/USD | 33.501 | 69.40 | -0.31% | 8.65x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 4 | UNI/USD ⭐ | 4.4919 | 54.78 | +0.47% | 180.85x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 5 | FUN/USD | 0.00901 | 49.60 | -0.22% | 1.29x | WEAK 25/100 | EXTREME 85/100 | Do nothing |
| 6 | CC/USD | 0.08912 | 44.61 | -0.37% | 2.05x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 7 | TON/USD ⭐ | 0.737 | 29.80 | +0.27% | 1.11x | MODERATE 55/100 | VERY_HIGH 80/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 181.3615 | 92.34 | +0.82% | 2.22x | 11809 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | CAP/USD ⭐ | 0.108041 | 69.69 | +0.07% | 2.54x | 5307 | STRONG 80/100 | VERY_HIGH 72/100 | Watch |
| 3 | UNI/USD ⭐ | 4.4919 | 45.20 | +0.47% | 180.85x | 3236 | STRONG 88/100 | HIGH 55/100 | Consider small entry |
| 4 | TON/USD ⭐ | 0.737 | 16.89 | +0.27% | 1.11x | 1196 | MODERATE 48/100 | VERY_HIGH 80/100 | Watch |

**Same-run overlap:** TAO/USD, CAP/USD, UNI/USD, TON/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
