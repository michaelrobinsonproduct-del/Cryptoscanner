# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T15:07:15.406978+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50640762664
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4a9e96bdfa7d897ea5f2f79c5465fe212a7f600c (atomic ledger/results publication)
**Ledger generation:** 4792 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 603; OHLC screened: 16.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 31.859 | 91.787 | 95.439 | +11.49% | +0.94% | 0.17x | 9.1 | 2026-12-20T15:07:10.099502+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | PIEVERSE/USD | 3.8305 | 79.175 | 67.524 | +6.54% | -0.67% | 2.54x | 23.0 | 2026-12-20T15:07:10.099502+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 3 | RIVER/USD | 1.2589 | 77.490 | 57.957 | +5.12% | +1.95% | 1.98x | 21.4 | 2026-12-20T15:07:10.099502+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.04074 | 68.353 | 70.865 | +4.43% | +0.59% | 0.45x | 2.5 | 2026-12-20T15:07:10.099502+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | ALGO/USD | 0.10691 | 62.185 | 54.673 | +2.33% | -0.31% | 1.91x | 10.3 | 2026-12-20T15:07:10.099502+00:00 | Not calibrated | MODERATE 46/100 | HIGH 67/100 | Watch | WATCH |
| 6 | ARB/USD | 0.1139 | 44.188 | 52.201 | +3.26% | +0.35% | 0.02x | 17.6 | 2026-12-20T15:07:10.099502+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | TRUST/USD | 0.0808 | 43.837 | 34.898 | +0.92% | -0.02% | 1.91x | 16.1 | 2026-12-20T15:07:10.099502+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 8 | PEARL/USD | 1.4917 | 38.664 | 37.791 | +2.00% | -0.08% | 1.13x | 24.9 | 2026-12-20T15:07:10.099502+00:00 | Not calibrated | WEAK 19/100 | EXTREME 85/100 | Do nothing | WATCH |
| 9 | BCH/USD | 184.52 | 35.213 | 36.562 | +0.45% | +0.16% | 0.79x | 0.5 | 2026-12-20T15:07:10.099502+00:00 | Not calibrated | WEAK 38/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 95.439 | 31.859 | +0.94% | 0.17x |
| 2 | NIGHT/USD | 70.865 | 0.04074 | +0.59% | 0.45x |
| 3 | PIEVERSE/USD | 67.524 | 3.8305 | -0.67% | 2.54x |
| 4 | RIVER/USD | 57.957 | 1.2589 | +1.95% | 1.98x |
| 5 | ALGO/USD | 54.673 | 0.10691 | -0.31% | 1.91x |
| 6 | ARB/USD | 52.201 | 0.1139 | +0.35% | 0.02x |
| 7 | PEARL/USD | 37.791 | 1.4917 | -0.08% | 1.13x |
| 8 | BCH/USD | 36.562 | 184.52 | +0.16% | 0.79x |
| 9 | TRUST/USD | 34.898 | 0.0808 | -0.02% | 1.91x |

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

- Persisted scans: 4792; predictions: 47137; observations: 2895522.
- Matured sampled outcomes across 1/6/24/48h: 139181; gap abstentions: 45798. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50640762664 · **Generation:** 4792 · **Legacy run:** 50640762664
**Main quote time:** 2026-12-20T15:07:15.406978+00:00 · **Legacy report time:** 2026-12-20T15:07:49.952976+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 31.859 | 91.79 | +0.94% | 0.17x | STRONG 76/100 | VERY_HIGH 70/100 | Watch |
| 2 | PIEVERSE/USD | 3.8305 | 79.17 | -0.67% | 2.54x | MODERATE 60/100 | VERY_HIGH 78/100 | Watch |
| 3 | RIVER/USD ⭐ | 1.2589 | 77.49 | +1.95% | 1.98x | STRONG 84/100 | VERY_HIGH 72/100 | Watch |
| 4 | NIGHT/USD | 0.04074 | 68.35 | +0.59% | 0.45x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 5 | ALGO/USD | 0.10691 | 62.19 | -0.31% | 1.91x | MODERATE 46/100 | HIGH 67/100 | Watch |
| 6 | ARB/USD | 0.1139 | 44.19 | +0.35% | 0.02x | MODERATE 47/100 | VERY_HIGH 76/100 | Watch |
| 7 | TRUST/USD | 0.0808 | 43.84 | -0.02% | 1.91x | WEAK 37/100 | VERY_HIGH 72/100 | Watch |
| 8 | PEARL/USD | 1.4917 | 38.66 | -0.08% | 1.13x | WEAK 19/100 | EXTREME 85/100 | Do nothing |
| 9 | BCH/USD | 184.52 | 35.21 | +0.16% | 0.79x | WEAK 38/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | RIVER/USD ⭐ | 1.2569 | 81.46 | +1.95% | 1.98x | 3490 | STRONG 81/100 | VERY_HIGH 82/100 | Watch |

**Same-run overlap:** RIVER/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
