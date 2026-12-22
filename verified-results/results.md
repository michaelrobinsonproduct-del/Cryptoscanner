# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T12:23:17.740243+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51055731908
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ce4948521a66415380e57627c1d6e6ffdb538fd5 (atomic ledger/results publication)
**Ledger generation:** 5016 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 581; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10212 | 83.778 | 90.749 | +5.94% | +0.13% | 0.24x | 11.7 | 2026-12-22T12:23:09.501877+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | ONDO/USD | 0.15348 | 71.663 | 73.362 | +3.93% | -0.46% | 1.06x | 18.3 | 2026-12-22T12:23:09.501877+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 3 | XBT/USD | 45342.2 | 68.950 | 59.729 | +0.77% | +0.44% | 1.70x | 1.3 | 2026-12-22T12:23:09.501877+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 4 | DGAI/USD | 0.74031 | 68.463 | 70.010 | +5.09% | +0.11% | 0.79x | 18.8 | 2026-12-22T12:23:09.501877+00:00 | Not calibrated | MODERATE 49/100 | HIGH 68/100 | Watch | WATCH |
| 5 | WLD/USD | 0.2474 | 57.242 | 57.696 | +3.47% | +1.06% | 0.42x | 12.1 | 2026-12-22T12:23:09.501877+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | CC/USD | 0.08354 | 56.918 | 62.684 | +4.09% | -0.48% | 0.66x | 8.4 | 2026-12-22T12:23:09.501877+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | HYPE/USD | 65.82 | 56.599 | 61.222 | +1.00% | -0.14% | 0.61x | 1.5 | 2026-12-22T12:23:09.501877+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | LTC/USD | 41.93 | 53.953 | 53.561 | +0.65% | -0.07% | 1.07x | 2.4 | 2026-12-22T12:23:09.501877+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 9 | ZEC/USD | 613.62 | 47.482 | 57.020 | +0.72% | -0.38% | 0.24x | 6.0 | 2026-12-22T12:23:09.501877+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | TRX/USD | 0.278802 | 44.721 | 50.308 | +0.49% | +0.09% | 0.40x | 0.4 | 2026-12-22T12:23:09.501877+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | DCR/USD | 7.443 | 41.321 | 43.379 | +1.96% | -0.17% | 0.88x | 2.7 | 2026-12-22T12:23:09.501877+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 12 | BNB/USD | 442.69 | 37.646 | 38.810 | +0.39% | +0.17% | 0.80x | 2.5 | 2026-12-22T12:23:09.501877+00:00 | Not calibrated | WEAK 39/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 90.749 | 0.10212 | +0.13% | 0.24x |
| 2 | ONDO/USD | 73.362 | 0.15348 | -0.46% | 1.06x |
| 3 | DGAI/USD | 70.010 | 0.74031 | +0.11% | 0.79x |
| 4 | CC/USD | 62.684 | 0.08354 | -0.48% | 0.66x |
| 5 | HYPE/USD | 61.222 | 65.82 | -0.14% | 0.61x |
| 6 | XBT/USD | 59.729 | 45342.2 | +0.44% | 1.70x |
| 7 | WLD/USD | 57.696 | 0.2474 | +1.06% | 0.42x |
| 8 | ZEC/USD | 57.020 | 613.62 | -0.38% | 0.24x |
| 9 | LTC/USD | 53.561 | 41.93 | -0.07% | 1.07x |
| 10 | TRX/USD | 50.308 | 0.278802 | +0.09% | 0.40x |
| 11 | DCR/USD | 43.379 | 7.443 | -0.17% | 0.88x |
| 12 | BNB/USD | 38.810 | 442.69 | +0.17% | 0.80x |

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

- Persisted scans: 5016; predictions: 48847; observations: 3030466.
- Matured sampled outcomes across 1/6/24/48h: 143012; gap abstentions: 48873. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1000 (sampled only; not a success-rate estimate).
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

**Writer:** 51055731908 · **Generation:** 5016 · **Legacy run:** 51055731908
**Main quote time:** 2026-12-22T12:23:17.740243+00:00 · **Legacy report time:** 2026-12-22T12:23:55.753964+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10212 | 83.78 | +0.13% | 0.24x | MODERATE 57/100 | VERY_HIGH 76/100 | Watch |
| 2 | ONDO/USD | 0.15348 | 71.66 | -0.46% | 1.06x | WEAK 41/100 | VERY_HIGH 74/100 | Watch |
| 3 | XBT/USD ⭐ | 45342.2 | 68.95 | +0.44% | 1.70x | STRONG 89/100 | HIGH 55/100 | Consider small entry |
| 4 | DGAI/USD | 0.74031 | 68.46 | +0.11% | 0.79x | MODERATE 49/100 | HIGH 68/100 | Watch |
| 5 | WLD/USD | 0.2474 | 57.24 | +1.06% | 0.42x | MODERATE 54/100 | VERY_HIGH 76/100 | Watch |
| 6 | CC/USD | 0.08354 | 56.92 | -0.48% | 0.66x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | HYPE/USD | 65.82 | 56.60 | -0.14% | 0.61x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | LTC/USD | 41.93 | 53.95 | -0.07% | 1.07x | WEAK 37/100 | HIGH 68/100 | Watch |
| 9 | ZEC/USD | 613.62 | 47.48 | -0.38% | 0.24x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | TRX/USD | 0.278802 | 44.72 | +0.09% | 0.40x | WEAK 42/100 | VERY_HIGH 70/100 | Watch |
| 11 | DCR/USD | 7.443 | 41.32 | -0.17% | 0.88x | WEAK 26/100 | VERY_HIGH 80/100 | Do nothing |
| 12 | BNB/USD | 442.69 | 37.65 | +0.17% | 0.80x | WEAK 39/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 45350.8 | 65.49 | +0.44% | 1.70x | 158524 | STRONG 88/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
