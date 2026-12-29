# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T08:07:20.318620+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52477446741
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c2c7867d9a30df4c78f2d7383cee538ba6628f8a (atomic ledger/results publication)
**Ledger generation:** 5775 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 10s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 37.818 | 78.860 | 70.978 | +3.00% | +0.08% | 1.75x | 10.1 | 2026-12-29T08:07:10.807681+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 2 | TRX/USD | 0.285671 | 51.552 | 40.947 | +0.49% | -0.05% | 2.09x | 0.0 | 2026-12-29T08:07:10.807681+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ZAMA/USD | 0.02972 | 47.111 | 46.311 | +2.70% | -0.47% | 1.31x | 6.7 | 2026-12-29T08:07:10.807681+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | DGAI/USD | 0.72074 | 39.252 | 37.123 | +0.36% | -0.17% | 1.30x | 17.7 | 2026-12-29T08:07:10.807681+00:00 | Not calibrated | WEAK 25/100 | HIGH 67/100 | Do nothing | WATCH |
| 5 | TRUST/USD | 0.09624 | 28.273 | 36.302 | +1.65% | -1.74% | 1.07x | 16.6 | 2026-12-29T08:07:10.807681+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 83/100 | Do nothing | WATCH |
| 6 | PENGU/USD | 0.003198 | 24.864 | 29.516 | +0.85% | -0.19% | 0.63x | 18.8 | 2026-12-29T08:07:10.807681+00:00 | Not calibrated | WEAK 12/100 | EXTREME 87/100 | Do nothing | WATCH |
| 7 | ZEREBRO/USD | 0.02149 | 24.120 | 32.072 | +2.87% | -1.29% | 0.85x | 37.4 | 2026-12-29T08:07:10.807681+00:00 | Not calibrated | WEAK 2/100 | EXTREME 96/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 70.978 | 37.818 | +0.08% | 1.75x |
| 2 | ZAMA/USD | 46.311 | 0.02972 | -0.47% | 1.31x |
| 3 | TRX/USD | 40.947 | 0.285671 | -0.05% | 2.09x |
| 4 | DGAI/USD | 37.123 | 0.72074 | -0.17% | 1.30x |
| 5 | TRUST/USD | 36.302 | 0.09624 | -1.74% | 1.07x |
| 6 | ZEREBRO/USD | 32.072 | 0.02149 | -1.29% | 0.85x |
| 7 | PENGU/USD | 29.516 | 0.003198 | -0.19% | 0.63x |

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

- Persisted scans: 5775; predictions: 55395; observations: 3487495.
- Matured sampled outcomes across 1/6/24/48h: 168672; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1142 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 17; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52477446741 · **Generation:** 5775 · **Legacy run:** 52477446741
**Main quote time:** 2026-12-29T08:07:20.318620+00:00 · **Legacy report time:** 2026-12-29T08:07:53.765685+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 37.818 | 78.86 | +0.08% | 1.75x | STRONG 79/100 | HIGH 61/100 | Watch |
| 2 | TRX/USD | 0.285671 | 51.55 | -0.05% | 2.09x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 3 | ZAMA/USD | 0.02972 | 47.11 | -0.47% | 1.31x | WEAK 44/100 | VERY_HIGH 73/100 | Watch |
| 4 | DGAI/USD | 0.72074 | 39.25 | -0.17% | 1.30x | WEAK 25/100 | HIGH 67/100 | Do nothing |
| 5 | TRUST/USD | 0.09624 | 28.27 | -1.74% | 1.07x | WEAK 19/100 | VERY_HIGH 83/100 | Do nothing |
| 6 | PENGU/USD | 0.003198 | 24.86 | -0.19% | 0.63x | WEAK 12/100 | EXTREME 87/100 | Do nothing |
| 7 | ZEREBRO/USD | 0.02149 | 24.12 | -1.29% | 0.85x | WEAK 2/100 | EXTREME 96/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 37.789 | 75.30 | +0.08% | 1.75x | 15081 | STRONG 83/100 | HIGH 55/100 | Watch |

**Same-run overlap:** VVV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
