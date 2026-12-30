# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T05:19:17.292065+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52685133499
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ed08243449e380e2956f5abf3a6bec769e7dc32f (atomic ledger/results publication)
**Ledger generation:** 5900 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 920.06 | 128.033 | 93.934 | +6.38% | +3.82% | 21.43x | 11.5 | 2026-12-30T05:19:08.794923+00:00 | Not calibrated | STRONG 100/100 | VERY_HIGH 71/100 | Watch | WATCH |
| 2 | CC/USD | 0.09523 | 109.634 | 94.677 | +6.31% | +1.59% | 1.70x | 5.3 | 2026-12-30T05:19:08.794923+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | STRK/USD | 0.06406 | 109.312 | 79.983 | +9.17% | +4.87% | 1.50x | 25.0 | 2026-12-30T05:19:08.794923+00:00 | Not calibrated | STRONG 85/100 | VERY_HIGH 77/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.04324 | 96.282 | 82.229 | +5.95% | +1.40% | 1.70x | 11.5 | 2026-12-30T05:19:08.794923+00:00 | Not calibrated | STRONG 88/100 | HIGH 61/100 | Consider small entry | WATCH |
| 5 | HYPE/USD | 66 | 86.496 | 67.425 | +1.88% | +0.81% | 3.81x | 1.5 | 2026-12-30T05:19:08.794923+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | ETH/USD | 1567.67 | 83.237 | 68.163 | +2.05% | +1.04% | 1.99x | 2.4 | 2026-12-30T05:19:08.794923+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | XRP/USD | 0.75905 | 81.921 | 62.883 | +1.26% | +0.81% | 17.63x | 1.8 | 2026-12-30T05:19:08.794923+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | VVV/USD | 36.286 | 81.080 | 62.595 | +1.77% | +0.70% | 3.24x | 9.6 | 2026-12-30T05:19:08.794923+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | PENGU/USD | 0.003451 | 78.782 | 78.279 | +5.31% | +0.70% | 0.70x | 8.7 | 2026-12-30T05:19:08.794923+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XBT/USD | 48643 | 74.688 | 64.027 | +1.29% | +1.02% | 1.56x | 0.0 | 2026-12-30T05:19:08.794923+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Consider small entry | WATCH |
| 11 | LTC/USD | 39.85 | 64.324 | 58.201 | +1.17% | +0.71% | 1.26x | 2.5 | 2026-12-30T05:19:08.794923+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 12 | SOL/USD | 60.13 | 61.609 | 63.134 | +1.40% | +1.08% | 0.31x | 3.3 | 2026-12-30T05:19:08.794923+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 94.677 | 0.09523 | +1.59% | 1.70x |
| 2 | ZEC/USD | 93.934 | 920.06 | +3.82% | 21.43x |
| 3 | NIGHT/USD | 82.229 | 0.04324 | +1.40% | 1.70x |
| 4 | STRK/USD | 79.983 | 0.06406 | +4.87% | 1.50x |
| 5 | PENGU/USD | 78.279 | 0.003451 | +0.70% | 0.70x |
| 6 | ETH/USD | 68.163 | 1567.67 | +1.04% | 1.99x |
| 7 | HYPE/USD | 67.425 | 66 | +0.81% | 3.81x |
| 8 | XBT/USD | 64.027 | 48643 | +1.02% | 1.56x |
| 9 | SOL/USD | 63.134 | 60.13 | +1.08% | 0.31x |
| 10 | XRP/USD | 62.883 | 0.75905 | +0.81% | 17.63x |
| 11 | VVV/USD | 62.595 | 36.286 | +0.70% | 3.24x |
| 12 | LTC/USD | 58.201 | 39.85 | +0.71% | 1.26x |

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

- Persisted scans: 5900; predictions: 56830; observations: 3563076.
- Matured sampled outcomes across 1/6/24/48h: 173174; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1163 (sampled only; not a success-rate estimate).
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

**Writer:** 52685133499 · **Generation:** 5900 · **Legacy run:** 52685133499
**Main quote time:** 2026-12-30T05:19:17.292065+00:00 · **Legacy report time:** 2026-12-30T05:19:57.322049+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 920.06 | 128.03 | +3.82% | 21.43x | STRONG 100/100 | VERY_HIGH 71/100 | Watch |
| 2 | CC/USD ⭐ | 0.09523 | 109.63 | +1.59% | 1.70x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | STRK/USD ⭐ | 0.06406 | 109.31 | +4.87% | 1.50x | STRONG 95/100 | VERY_HIGH 77/100 | Watch |
| 4 | NIGHT/USD ⭐ | 0.04324 | 96.28 | +1.40% | 1.70x | STRONG 98/100 | HIGH 61/100 | Consider small entry |
| 5 | HYPE/USD ⭐ | 66 | 86.50 | +0.81% | 3.81x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | ETH/USD ⭐ | 1567.67 | 83.24 | +1.04% | 1.99x | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 7 | XRP/USD ⭐ | 0.75905 | 81.92 | +0.81% | 17.63x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | VVV/USD ⭐ | 36.286 | 81.08 | +0.70% | 3.24x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 9 | PENGU/USD | 0.003451 | 78.78 | +0.70% | 0.70x | MODERATE 69/100 | VERY_HIGH 70/100 | Watch |
| 10 | XBT/USD ⭐ | 48643 | 74.69 | +1.02% | 1.56x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 11 | LTC/USD | 39.85 | 64.32 | +0.71% | 1.26x | MODERATE 67/100 | HIGH 55/100 | Watch |
| 12 | SOL/USD | 60.13 | 61.61 | +1.08% | 0.31x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 922.6 | 100.00 | +3.82% | 21.43x | 54442 | STRONG 100/100 | HIGH 65/100 | Consider small entry |
| 2 | CC/USD ⭐ | 0.09524 | 95.96 | +1.59% | 1.70x | 17393 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | STRK/USD ⭐ | 0.0647 | 90.60 | +4.87% | 1.50x | 11052 | STRONG 90/100 | VERY_HIGH 77/100 | Watch |
| 4 | NIGHT/USD ⭐ | 0.04341 | 86.88 | +1.40% | 1.70x | 24596 | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 5 | ETH/USD ⭐ | 1567.57 | 83.46 | +1.04% | 1.99x | 38298 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 6 | TIA/USD | 0.2455 | 80.38 | +2.19% | 6.01x | 2229 | STRONG 95/100 | HIGH 67/100 | Consider small entry |
| 7 | ENA/USD | 0.1206 | 79.09 | +2.05% | 3.90x | 3201 | STRONG 90/100 | HIGH 66/100 | Consider small entry |
| 8 | VVV/USD ⭐ | 36.402 | 77.92 | +0.70% | 3.24x | 14183 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 9 | DOT/USD | 0.5321 | 76.62 | +1.31% | 2.23x | 7003 | STRONG 93/100 | HIGH 60/100 | Consider small entry |
| 10 | HYPE/USD ⭐ | 65.99 | 75.76 | +0.81% | 3.81x | 19605 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 11 | XRP/USD ⭐ | 0.75827 | 73.63 | +0.81% | 17.63x | 20791 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 12 | XBT/USD ⭐ | 48675.6 | 73.55 | +1.02% | 1.56x | 125731 | STRONG 92/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ZEC/USD, CC/USD, STRK/USD, NIGHT/USD, HYPE/USD, ETH/USD, XRP/USD, VVV/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
