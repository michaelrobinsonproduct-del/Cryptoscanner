# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T20:05:34.311351+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51154730941
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2ac014ac36398967c967ca50449b38ec9f6661e8 (atomic ledger/results publication)
**Ledger generation:** 5061 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 669.88 | 130.056 | 90.056 | +9.95% | +11.21% | 47.09x | 19.9 | 2026-12-22T20:05:25.376844+00:00 | Not calibrated | STRONG 100/100 | VERY_HIGH 71/100 | Watch | WATCH |
| 2 | ONDO/USD | 0.15449 | 98.714 | 79.921 | +4.61% | +1.93% | 1.92x | 13.6 | 2026-12-22T20:05:25.376844+00:00 | Not calibrated | STRONG 89/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | ALGO/USD | 0.10654 | 97.670 | 98.592 | +10.53% | +1.53% | 0.14x | 2.8 | 2026-12-22T20:05:25.376844+00:00 | Not calibrated | STRONG 79/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | HYPE/USD | 65.9 | 87.605 | 62.081 | +1.12% | +2.10% | 6.46x | 1.5 | 2026-12-22T20:05:25.376844+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | MON/USD | 0.00786 | 79.694 | 68.590 | +5.79% | +0.38% | 1.92x | 12.7 | 2026-12-22T20:05:25.376844+00:00 | Not calibrated | STRONG 80/100 | HIGH 66/100 | Consider small entry | WATCH |
| 6 | LTC/USD | 42 | 75.504 | 55.458 | +0.82% | +1.01% | 2.81x | 2.4 | 2026-12-22T20:05:25.376844+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | VVV/USD | 29.21 | 68.303 | 45.392 | +0.35% | +1.58% | 3.55x | 8.6 | 2026-12-22T20:05:25.376844+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 8 | XDG/USD | 0.0484219 | 64.821 | 54.180 | +1.53% | +1.08% | 1.52x | 0.6 | 2026-12-22T20:05:25.376844+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 9 | CC/USD | 0.08124 | 62.988 | 49.949 | +1.22% | -0.39% | 2.70x | 2.5 | 2026-12-22T20:05:25.376844+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 10 | OP/USD | 0.06021 | 61.002 | 48.502 | +3.10% | +0.40% | 2.05x | 8.3 | 2026-12-22T20:05:25.376844+00:00 | Not calibrated | STRONG 86/100 | HIGH 67/100 | Watch | WATCH |
| 11 | XBT/USD | 45379.5 | 59.885 | 60.927 | +0.85% | +0.23% | 0.78x | 0.0 | 2026-12-22T20:05:25.376844+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 12 | PEARL/USD | 1.4422 | 52.300 | 45.253 | +1.63% | +0.59% | 1.41x | 6.3 | 2026-12-22T20:05:25.376844+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 98.592 | 0.10654 | +1.53% | 0.14x |
| 2 | ZEC/USD | 90.056 | 669.88 | +11.21% | 47.09x |
| 3 | ONDO/USD | 79.921 | 0.15449 | +1.93% | 1.92x |
| 4 | MON/USD | 68.590 | 0.00786 | +0.38% | 1.92x |
| 5 | HYPE/USD | 62.081 | 65.9 | +2.10% | 6.46x |
| 6 | XBT/USD | 60.927 | 45379.5 | +0.23% | 0.78x |
| 7 | LTC/USD | 55.458 | 42 | +1.01% | 2.81x |
| 8 | XDG/USD | 54.180 | 0.0484219 | +1.08% | 1.52x |
| 9 | CC/USD | 49.949 | 0.08124 | -0.39% | 2.70x |
| 10 | OP/USD | 48.502 | 0.06021 | +0.40% | 2.05x |
| 11 | VVV/USD | 45.392 | 29.21 | +1.58% | 3.55x |
| 12 | PEARL/USD | 45.253 | 1.4422 | +0.59% | 1.41x |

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

- Persisted scans: 5061; predictions: 49357; observations: 3057046.
- Matured sampled outcomes across 1/6/24/48h: 144247; gap abstentions: 49201. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1010 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51154730941 · **Generation:** 5061 · **Legacy run:** 51154730941
**Main quote time:** 2026-12-22T20:05:34.311351+00:00 · **Legacy report time:** 2026-12-22T20:06:21.370154+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 669.88 | 130.06 | +11.21% | 47.09x | STRONG 100/100 | VERY_HIGH 71/100 | Watch |
| 2 | ONDO/USD ⭐ | 0.15449 | 98.71 | +1.93% | 1.92x | STRONG 99/100 | HIGH 61/100 | Consider small entry |
| 3 | ALGO/USD | 0.10654 | 97.67 | +1.53% | 0.14x | STRONG 79/100 | VERY_HIGH 70/100 | Watch |
| 4 | HYPE/USD ⭐ | 65.9 | 87.60 | +2.10% | 6.46x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | MON/USD ⭐ | 0.00786 | 79.69 | +0.38% | 1.92x | STRONG 90/100 | HIGH 66/100 | Consider small entry |
| 6 | LTC/USD | 42 | 75.50 | +1.01% | 2.81x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 7 | VVV/USD | 29.21 | 68.30 | +1.58% | 3.55x | STRONG 89/100 | HIGH 55/100 | Watch |
| 8 | XDG/USD ⭐ | 0.0484219 | 64.82 | +1.08% | 1.52x | STRONG 87/100 | HIGH 55/100 | Consider small entry |
| 9 | CC/USD | 0.08124 | 62.99 | -0.39% | 2.70x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 10 | OP/USD | 0.06021 | 61.00 | +0.40% | 2.05x | STRONG 86/100 | HIGH 67/100 | Watch |
| 11 | XBT/USD | 45379.5 | 59.88 | +0.23% | 0.78x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 12 | PEARL/USD | 1.4422 | 52.30 | +0.59% | 1.41x | STRONG 71/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 677.74 | 100.00 | +11.21% | 47.09x | 28729 | STRONG 100/100 | VERY_HIGH 71/100 | Watch |
| 2 | ONDO/USD ⭐ | 0.15513 | 94.17 | +1.93% | 1.92x | 21723 | STRONG 97/100 | HIGH 61/100 | Consider small entry |
| 3 | HYPE/USD ⭐ | 66.03 | 79.12 | +2.10% | 6.46x | 10038 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | MON/USD ⭐ | 0.00788 | 77.51 | +0.38% | 1.92x | 2902 | STRONG 84/100 | VERY_HIGH 72/100 | Watch |
| 5 | XDG/USD ⭐ | 0.0484127 | 68.40 | +1.08% | 1.52x | 5884 | STRONG 89/100 | HIGH 55/100 | Consider small entry |
| 6 | DGAI/USD | 0.72239 | 64.12 | +1.05% | 1.10x | 41585 | MODERATE 52/100 | VERY_HIGH 84/100 | Watch |

**Same-run overlap:** ZEC/USD, ONDO/USD, HYPE/USD, MON/USD, XDG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
