# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T05:18:11.658208+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49469392036
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 8982416e0d535e7b218b4ce9e44344a146188e7e (atomic ledger/results publication)
**Ledger generation:** 4209 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | QNT/USD | 114.81 | 80.434 | 64.174 | +3.26% | +0.25% | 2.53x | 5.2 | 2026-12-15T05:18:02.665001+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | MON/USD | 0.00771 | 71.554 | 77.843 | +6.05% | -0.90% | 0.82x | 13.0 | 2026-12-15T05:18:02.665001+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 3 | SAPIEN/USD | 0.04155 | 67.966 | 70.061 | +8.15% | +1.11% | 0.23x | 14.4 | 2026-12-15T05:18:02.665001+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 4 | ZEC/USD | 635.4 | 67.683 | 56.030 | +0.43% | +0.02% | 2.16x | 3.9 | 2026-12-15T05:18:02.665001+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 5 | TAO/USD | 145.4749 | 59.371 | 56.520 | +0.79% | +0.06% | 1.25x | 8.0 | 2026-12-15T05:18:02.665001+00:00 | Not calibrated | MODERATE 55/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XMR/USD | 356.68 | 59.188 | 55.268 | +0.98% | -0.23% | 1.51x | 13.2 | 2026-12-15T05:18:02.665001+00:00 | Not calibrated | MODERATE 45/100 | HIGH 67/100 | Watch | WATCH |
| 7 | NIGHT/USD | 0.03495 | 55.341 | 56.934 | +1.57% | +0.69% | 0.50x | 2.9 | 2026-12-15T05:18:02.665001+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | NEAR/USD | 2.3088 | 52.924 | 56.857 | +0.57% | +0.18% | 0.52x | 4.3 | 2026-12-15T05:18:02.665001+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | CAP/USD | 0.129295 | 45.852 | 39.544 | +0.67% | +0.29% | 1.49x | 5.9 | 2026-12-15T05:18:02.665001+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |
| 10 | ALGO/USD | 0.09207 | 45.824 | 47.665 | +1.18% | -1.07% | 1.35x | 7.6 | 2026-12-15T05:18:02.665001+00:00 | Not calibrated | WEAK 43/100 | HIGH 65/100 | Watch | WATCH |
| 11 | ARB/USD | 0.0977 | 43.135 | 33.595 | +0.83% | +0.00% | 1.95x | 20.5 | 2026-12-15T05:18:02.665001+00:00 | Not calibrated | MODERATE 47/100 | HIGH 67/100 | Watch | WATCH |
| 12 | TIA/USD | 0.2304 | 39.712 | 42.814 | +2.13% | -0.39% | 0.88x | 8.7 | 2026-12-15T05:18:02.665001+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 77.843 | 0.00771 | -0.90% | 0.82x |
| 2 | SAPIEN/USD | 70.061 | 0.04155 | +1.11% | 0.23x |
| 3 | QNT/USD | 64.174 | 114.81 | +0.25% | 2.53x |
| 4 | NIGHT/USD | 56.934 | 0.03495 | +0.69% | 0.50x |
| 5 | NEAR/USD | 56.857 | 2.3088 | +0.18% | 0.52x |
| 6 | TAO/USD | 56.520 | 145.4749 | +0.06% | 1.25x |
| 7 | ZEC/USD | 56.030 | 635.4 | +0.02% | 2.16x |
| 8 | XMR/USD | 55.268 | 356.68 | -0.23% | 1.51x |
| 9 | ALGO/USD | 47.665 | 0.09207 | -1.07% | 1.35x |
| 10 | TIA/USD | 42.814 | 0.2304 | -0.39% | 0.88x |
| 11 | CAP/USD | 39.544 | 0.129295 | +0.29% | 1.49x |
| 12 | ARB/USD | 33.595 | 0.0977 | +0.00% | 1.95x |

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

- Persisted scans: 4209; predictions: 40448; observations: 2546164.
- Matured sampled outcomes across 1/6/24/48h: 120733; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 979 (sampled only; not a success-rate estimate).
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

**Writer:** 49469392036 · **Generation:** 4209 · **Legacy run:** 49469392036
**Main quote time:** 2026-12-15T05:18:11.658208+00:00 · **Legacy report time:** 2026-12-15T05:18:43.570754+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | QNT/USD ⭐ | 114.81 | 80.43 | +0.25% | 2.53x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | MON/USD | 0.00771 | 71.55 | -0.90% | 0.82x | WEAK 36/100 | VERY_HIGH 74/100 | Watch |
| 3 | SAPIEN/USD | 0.04155 | 67.97 | +1.11% | 0.23x | MODERATE 59/100 | VERY_HIGH 81/100 | Watch |
| 4 | ZEC/USD | 635.4 | 67.68 | +0.02% | 2.16x | STRONG 79/100 | HIGH 55/100 | Watch |
| 5 | TAO/USD ⭐ | 145.4749 | 59.37 | +0.06% | 1.25x | MODERATE 65/100 | HIGH 55/100 | Watch |
| 6 | XMR/USD | 356.68 | 59.19 | -0.23% | 1.51x | MODERATE 45/100 | HIGH 67/100 | Watch |
| 7 | NIGHT/USD | 0.03495 | 55.34 | +0.69% | 0.50x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 8 | NEAR/USD | 2.3088 | 52.92 | +0.18% | 0.52x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 9 | CAP/USD | 0.129295 | 45.85 | +0.29% | 1.49x | MODERATE 68/100 | HIGH 55/100 | Watch |
| 10 | ALGO/USD | 0.09207 | 45.82 | -1.07% | 1.35x | WEAK 43/100 | HIGH 65/100 | Watch |
| 11 | ARB/USD | 0.0977 | 43.13 | +0.00% | 1.95x | MODERATE 47/100 | HIGH 67/100 | Watch |
| 12 | TIA/USD | 0.2304 | 39.71 | -0.39% | 0.88x | WEAK 25/100 | VERY_HIGH 73/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | QNT/USD ⭐ | 114.81 | 79.12 | +0.25% | 2.53x | 6159 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ENA/USD | 0.1009 | 54.30 | +0.10% | 2.82x | 3322 | STRONG 72/100 | HIGH 55/100 | Watch |
| 3 | TAO/USD ⭐ | 145.4749 | 47.69 | +0.06% | 1.25x | 12949 | MODERATE 59/100 | HIGH 55/100 | Watch |

**Same-run overlap:** QNT/USD, TAO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
