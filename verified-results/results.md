# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T19:44:58.103171+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48630731755
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** cb0220fde41d69daafb8fc641542d3a17010bcb8 (atomic ledger/results publication)
**Ledger generation:** 3713 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 593; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09901 | 101.633 | 81.022 | +5.25% | +1.12% | 3.01x | 8.1 | 2026-12-10T19:44:51.506369+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | CAP/USD | 0.099549 | 93.770 | 84.160 | +6.89% | +0.12% | 1.90x | 5.1 | 2026-12-10T19:44:51.506369+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 3 | GRASS/USD | 0.3061 | 81.404 | 70.399 | +8.09% | +0.63% | 1.79x | 19.6 | 2026-12-10T19:44:51.506369+00:00 | Not calibrated | STRONG 81/100 | HIGH 66/100 | Consider small entry | WATCH |
| 4 | LTC/USD | 36.07 | 71.216 | 56.927 | +0.47% | +0.45% | 2.21x | 2.8 | 2026-12-10T19:44:51.506369+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | SENT/USD | 0.024218 | 60.433 | 39.579 | +1.56% | +1.17% | 5.12x | 4.1 | 2026-12-10T19:44:51.506369+00:00 | Not calibrated | STRONG 85/100 | HIGH 67/100 | Watch | WATCH |
| 6 | JTO/USD | 0.15973 | 56.758 | 51.973 | +3.99% | +0.04% | 1.46x | 13.9 | 2026-12-10T19:44:51.506369+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | AKE/USD | 0.00056126 | 54.741 | 41.465 | +2.95% | +0.67% | 1.99x | 21.2 | 2026-12-10T19:44:51.506369+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 8 | STRK/USD | 0.04453 | 50.884 | 55.982 | +3.37% | +0.56% | 0.21x | 20.2 | 2026-12-10T19:44:51.506369+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 9 | FET/USD | 0.0892 | 43.664 | 49.568 | +2.65% | +0.22% | 0.30x | 22.4 | 2026-12-10T19:44:51.506369+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 10 | XDC/USD | 0.02401 | 40.105 | 24.481 | +0.33% | +0.12% | 3.23x | 20.8 | 2026-12-10T19:44:51.506369+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 11 | XPL/USD | 0.02519 | 39.752 | 50.063 | +2.52% | -1.80% | 0.87x | 4.0 | 2026-12-10T19:44:51.506369+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 12 | MORPHO/USD | 1.30018 | 37.917 | 35.977 | +1.37% | +0.33% | 1.03x | 10.2 | 2026-12-10T19:44:51.506369+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 80/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CAP/USD | 84.160 | 0.099549 | +0.12% | 1.90x |
| 2 | ALGO/USD | 81.022 | 0.09901 | +1.12% | 3.01x |
| 3 | GRASS/USD | 70.399 | 0.3061 | +0.63% | 1.79x |
| 4 | LTC/USD | 56.927 | 36.07 | +0.45% | 2.21x |
| 5 | STRK/USD | 55.982 | 0.04453 | +0.56% | 0.21x |
| 6 | JTO/USD | 51.973 | 0.15973 | +0.04% | 1.46x |
| 7 | XPL/USD | 50.063 | 0.02519 | -1.80% | 0.87x |
| 8 | FET/USD | 49.568 | 0.0892 | +0.22% | 0.30x |
| 9 | AKE/USD | 41.465 | 0.00056126 | +0.67% | 1.99x |
| 10 | SENT/USD | 39.579 | 0.024218 | +1.17% | 5.12x |
| 11 | MORPHO/USD | 35.977 | 1.30018 | +0.33% | 1.03x |
| 12 | XDC/USD | 24.481 | 0.02401 | +0.12% | 3.23x |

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

- Persisted scans: 3713; predictions: 34937; observations: 2248358.
- Matured sampled outcomes across 1/6/24/48h: 98636; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 652 (sampled only; not a success-rate estimate).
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

**Writer:** 48630731755 · **Generation:** 3713 · **Legacy run:** 48630731755
**Main quote time:** 2026-12-10T19:44:58.103171+00:00 · **Legacy report time:** 2026-12-10T19:45:48.369545+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.09901 | 101.63 | +1.12% | 3.01x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | CAP/USD | 0.099549 | 93.77 | +0.12% | 1.90x | STRONG 82/100 | HIGH 55/100 | Watch |
| 3 | GRASS/USD ⭐ | 0.3061 | 81.40 | +0.63% | 1.79x | STRONG 91/100 | HIGH 66/100 | Consider small entry |
| 4 | LTC/USD ⭐ | 36.07 | 71.22 | +0.45% | 2.21x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | SENT/USD ⭐ | 0.024218 | 60.43 | +1.17% | 5.12x | STRONG 95/100 | HIGH 67/100 | Consider small entry |
| 6 | JTO/USD | 0.15973 | 56.76 | +0.04% | 1.46x | MODERATE 58/100 | VERY_HIGH 73/100 | Watch |
| 7 | AKE/USD | 0.00056126 | 54.74 | +0.67% | 1.99x | MODERATE 62/100 | VERY_HIGH 79/100 | Watch |
| 8 | STRK/USD | 0.04453 | 50.88 | +0.56% | 0.21x | MODERATE 45/100 | VERY_HIGH 82/100 | Watch |
| 9 | FET/USD | 0.0892 | 43.66 | +0.22% | 0.30x | WEAK 42/100 | VERY_HIGH 82/100 | Watch |
| 10 | XDC/USD | 0.02401 | 40.10 | +0.12% | 3.23x | MODERATE 55/100 | VERY_HIGH 72/100 | Watch |
| 11 | XPL/USD | 0.02519 | 39.75 | -1.80% | 0.87x | WEAK 25/100 | VERY_HIGH 77/100 | Do nothing |
| 12 | MORPHO/USD | 1.30018 | 37.92 | +0.33% | 1.03x | MODERATE 49/100 | VERY_HIGH 80/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.09906 | 89.42 | +0.12% | 4.55x | 9194 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | GRASS/USD ⭐ | 0.3069 | 73.40 | +0.89% | 2.10x | 1823 | STRONG 97/100 | HIGH 66/100 | Consider small entry |
| 3 | SENT/USD ⭐ | 0.024218 | 63.22 | +1.33% | 5.47x | 2714 | STRONG 97/100 | HIGH 67/100 | Consider small entry |
| 4 | LTC/USD ⭐ | 36.08 | 57.19 | +0.76% | 7.63x | 13254 | STRONG 94/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ALGO/USD, GRASS/USD, LTC/USD, SENT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
