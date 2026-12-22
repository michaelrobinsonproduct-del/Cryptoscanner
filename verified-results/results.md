# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T08:57:57.771817+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51015763817
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5149753282a5104cf6dd67b79f1bc8cdae2ff921 (atomic ledger/results publication)
**Ledger generation:** 4996 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09895 | 88.401 | 61.033 | +2.66% | +2.47% | 13.24x | 25.1 | 2026-12-22T08:57:51.568172+00:00 | Not calibrated | STRONG 89/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | WLD/USD | 0.2493 | 87.599 | 62.173 | +4.27% | +2.08% | 4.93x | 8.0 | 2026-12-22T08:57:51.568172+00:00 | Not calibrated | STRONG 99/100 | HIGH 60/100 | Consider small entry | WATCH |
| 3 | ONDO/USD | 0.15356 | 74.061 | 77.007 | +3.98% | +0.10% | 0.66x | 11.7 | 2026-12-22T08:57:51.568172+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | XBT/USD | 45541 | 70.552 | 63.439 | +1.21% | -0.02% | 1.72x | 0.0 | 2026-12-22T08:57:51.568172+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 5 | CC/USD | 0.0846 | 69.564 | 70.128 | +5.41% | +0.20% | 0.84x | 9.5 | 2026-12-22T08:57:51.568172+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 6 | DGAI/USD | 0.73171 | 63.209 | 62.433 | +3.87% | -0.03% | 1.09x | 16.5 | 2026-12-22T08:57:51.568172+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 7 | DCR/USD | 7.44 | 51.239 | 43.736 | +1.92% | +0.00% | 1.75x | 1.3 | 2026-12-22T08:57:51.568172+00:00 | Not calibrated | MODERATE 61/100 | HIGH 67/100 | Watch | WATCH |
| 8 | BNB/USD | 443.88 | 44.991 | 38.521 | +0.66% | +0.14% | 1.58x | 3.6 | 2026-12-22T08:57:51.568172+00:00 | Not calibrated | MODERATE 57/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ONDO/USD | 77.007 | 0.15356 | +0.10% | 0.66x |
| 2 | CC/USD | 70.128 | 0.0846 | +0.20% | 0.84x |
| 3 | XBT/USD | 63.439 | 45541 | -0.02% | 1.72x |
| 4 | DGAI/USD | 62.433 | 0.73171 | -0.03% | 1.09x |
| 5 | WLD/USD | 62.173 | 0.2493 | +2.08% | 4.93x |
| 6 | ALGO/USD | 61.033 | 0.09895 | +2.47% | 13.24x |
| 7 | DCR/USD | 43.736 | 7.44 | +0.00% | 1.75x |
| 8 | BNB/USD | 38.521 | 443.88 | +0.14% | 1.58x |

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

- Persisted scans: 4996; predictions: 48608; observations: 3018694.
- Matured sampled outcomes across 1/6/24/48h: 142453; gap abstentions: 48729. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 997 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 16; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51015763817 · **Generation:** 4996 · **Legacy run:** 51015763817
**Main quote time:** 2026-12-22T08:57:57.771817+00:00 · **Legacy report time:** 2026-12-22T08:58:33.949833+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.09895 | 88.40 | +2.47% | 13.24x | STRONG 99/100 | HIGH 67/100 | Consider small entry |
| 2 | WLD/USD ⭐ | 0.2493 | 87.60 | +2.08% | 4.93x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 3 | ONDO/USD | 0.15356 | 74.06 | +0.10% | 0.66x | MODERATE 52/100 | VERY_HIGH 76/100 | Watch |
| 4 | XBT/USD | 45541 | 70.55 | -0.02% | 1.72x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 5 | CC/USD | 0.0846 | 69.56 | +0.20% | 0.84x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 6 | DGAI/USD | 0.73171 | 63.21 | -0.03% | 1.09x | WEAK 37/100 | VERY_HIGH 74/100 | Watch |
| 7 | DCR/USD | 7.44 | 51.24 | +0.00% | 1.75x | MODERATE 61/100 | HIGH 67/100 | Watch |
| 8 | BNB/USD | 443.88 | 44.99 | +0.14% | 1.58x | MODERATE 57/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.0997 | 93.63 | +2.47% | 13.24x | 10169 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | WLD/USD ⭐ | 0.2501 | 88.07 | +2.08% | 4.93x | 4366 | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 3 | FUN/USD | 0.00881 | 75.11 | +0.57% | 2.39x | 3909 | STRONG 83/100 | VERY_HIGH 79/100 | Watch |
| 4 | AUD/USD | 0.64994 | 44.31 | +0.10% | 1.36x | 4600 | MODERATE 57/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ALGO/USD, WLD/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
