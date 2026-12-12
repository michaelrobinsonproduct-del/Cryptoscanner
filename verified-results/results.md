# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T18:56:06.253820+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49012328150
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9eacbb0e886eccd018faba3cf7a337fe7ad76ade (atomic ledger/results publication)
**Ledger generation:** 3929 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 39.81 | 74.119 | 73.312 | +2.97% | -0.67% | 1.42x | 5.0 | 2026-12-12T18:55:57.426126+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 2 | MON/USD | 0.00677 | 62.917 | 48.659 | +4.15% | -0.15% | 2.51x | 29.6 | 2026-12-12T18:55:57.426126+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 3 | XMR/USD | 339.33 | 62.783 | 55.187 | +0.36% | +0.25% | 1.63x | 4.7 | 2026-12-12T18:55:57.426126+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 4 | FLR/USD | 0.004237 | 62.728 | 67.028 | +5.58% | -0.12% | 0.63x | 7.1 | 2026-12-12T18:55:57.426126+00:00 | Not calibrated | WEAK 36/100 | EXTREME 88/100 | Do nothing | WATCH |
| 5 | XBT/USD | 47682.9 | 62.615 | 66.179 | +1.60% | -0.03% | 0.66x | 0.0 | 2026-12-12T18:55:57.426126+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | XRP/USD | 0.77909 | 62.281 | 59.265 | +0.65% | -0.09% | 1.35x | 0.5 | 2026-12-12T18:55:57.426126+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 7 | ETH/USD | 1458.75 | 61.953 | 59.773 | +0.69% | -0.03% | 1.23x | 0.1 | 2026-12-12T18:55:57.426126+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 8 | TRX/USD | 0.272303 | 58.898 | 48.590 | +1.74% | +0.01% | 2.02x | 1.0 | 2026-12-12T18:55:57.426126+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 9 | PEARL/USD | 1.634 | 54.605 | 39.727 | +0.42% | -0.02% | 53.38x | 0.6 | 2026-12-12T18:55:57.426126+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0474913 | 53.877 | 40.507 | +0.45% | -0.33% | 4.58x | 0.7 | 2026-12-12T18:55:57.426126+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 11 | SOL/USD | 57.45 | 53.370 | 56.085 | +0.28% | +0.02% | 0.72x | 1.7 | 2026-12-12T18:55:57.426126+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | ZEC/USD | 722.97 | 52.732 | 59.574 | +0.84% | +0.04% | 0.30x | 2.6 | 2026-12-12T18:55:57.426126+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LTC/USD | 73.312 | 39.81 | -0.67% | 1.42x |
| 2 | FLR/USD | 67.028 | 0.004237 | -0.12% | 0.63x |
| 3 | XBT/USD | 66.179 | 47682.9 | -0.03% | 0.66x |
| 4 | ETH/USD | 59.773 | 1458.75 | -0.03% | 1.23x |
| 5 | ZEC/USD | 59.574 | 722.97 | +0.04% | 0.30x |
| 6 | XRP/USD | 59.265 | 0.77909 | -0.09% | 1.35x |
| 7 | SOL/USD | 56.085 | 57.45 | +0.02% | 0.72x |
| 8 | XMR/USD | 55.187 | 339.33 | +0.25% | 1.63x |
| 9 | MON/USD | 48.659 | 0.00677 | -0.15% | 2.51x |
| 10 | TRX/USD | 48.590 | 0.272303 | +0.01% | 2.02x |
| 11 | XDG/USD | 40.507 | 0.0474913 | -0.33% | 4.58x |
| 12 | PEARL/USD | 39.727 | 1.634 | -0.02% | 53.38x |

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

- Persisted scans: 3929; predictions: 37385; observations: 2377614.
- Matured sampled outcomes across 1/6/24/48h: 108629; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 857 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49012328150 · **Generation:** 3929 · **Legacy run:** 49012328150
**Main quote time:** 2026-12-12T18:56:06.253820+00:00 · **Legacy report time:** 2026-12-12T18:56:44.915722+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD | 39.81 | 74.12 | -0.67% | 1.42x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 2 | MON/USD | 0.00677 | 62.92 | -0.15% | 2.51x | MODERATE 51/100 | VERY_HIGH 78/100 | Watch |
| 3 | XMR/USD | 339.33 | 62.78 | +0.25% | 1.63x | STRONG 76/100 | HIGH 55/100 | Watch |
| 4 | FLR/USD | 0.004237 | 62.73 | -0.12% | 0.63x | WEAK 36/100 | EXTREME 88/100 | Do nothing |
| 5 | XBT/USD | 47682.9 | 62.62 | -0.03% | 0.66x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 6 | XRP/USD | 0.77909 | 62.28 | -0.09% | 1.35x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 7 | ETH/USD | 1458.75 | 61.95 | -0.03% | 1.23x | WEAK 41/100 | HIGH 68/100 | Watch |
| 8 | TRX/USD | 0.272303 | 58.90 | +0.01% | 2.02x | STRONG 74/100 | HIGH 55/100 | Watch |
| 9 | PEARL/USD | 1.634 | 54.60 | -0.02% | 53.38x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 10 | XDG/USD | 0.0474913 | 53.88 | -0.33% | 4.58x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 11 | SOL/USD | 57.45 | 53.37 | +0.02% | 0.72x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 12 | ZEC/USD | 722.97 | 52.73 | +0.04% | 0.30x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
