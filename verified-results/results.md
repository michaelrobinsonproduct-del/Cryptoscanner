# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T10:50:56.742224+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48964771266
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 8914686e969b8db8fe8ef6c99bff8c13d5e500d5 (atomic ledger/results publication)
**Ledger generation:** 3892 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 744.5 | 81.187 | 80.835 | +3.84% | -0.11% | 1.09x | 2.1 | 2026-12-12T10:50:48.648246+00:00 | Not calibrated | MODERATE 51/100 | HIGH 68/100 | Watch | WATCH |
| 2 | XBT/USD | 47640.2 | 70.699 | 65.542 | +1.51% | -0.09% | 1.56x | 0.0 | 2026-12-12T10:50:48.648246+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 3 | PONS/USD | 0.1327 | 66.026 | 72.567 | +11.05% | -0.45% | 0.57x | 7.5 | 2026-12-12T10:50:48.648246+00:00 | Not calibrated | WEAK 38/100 | EXTREME 88/100 | Do nothing | WATCH |
| 4 | ETH/USD | 1461.63 | 62.756 | 61.165 | +0.89% | -0.06% | 1.19x | 0.1 | 2026-12-12T10:50:48.648246+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 5 | XRP/USD | 0.78087 | 57.671 | 61.067 | +0.88% | +0.05% | 0.64x | 0.1 | 2026-12-12T10:50:48.648246+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | SOL/USD | 58.01 | 57.628 | 62.936 | +1.26% | +0.14% | 0.40x | 1.7 | 2026-12-12T10:50:48.648246+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | SUI/USD | 0.5823 | 54.827 | 53.728 | +0.88% | -0.07% | 1.14x | 1.7 | 2026-12-12T10:50:48.648246+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 8 | LTC/USD | 38.9 | 52.633 | 56.774 | +0.62% | +0.18% | 0.50x | 5.1 | 2026-12-12T10:50:48.648246+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0476682 | 52.502 | 44.760 | +0.82% | -0.03% | 1.79x | 0.1 | 2026-12-12T10:50:48.648246+00:00 | Not calibrated | MODERATE 46/100 | HIGH 61/100 | Watch | WATCH |
| 10 | TRX/USD | 0.270383 | 50.575 | 47.117 | +1.02% | +0.00% | 1.34x | 1.5 | 2026-12-12T10:50:48.648246+00:00 | Not calibrated | MODERATE 60/100 | HIGH 55/100 | Watch | WATCH |
| 11 | AVAX/USD | 5.827 | 48.457 | 57.838 | +2.59% | -0.03% | 0.08x | 1.7 | 2026-12-12T10:50:48.648246+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | HYPE/USD | 59.96 | 47.362 | 55.088 | +0.25% | +0.02% | 0.22x | 3.3 | 2026-12-12T10:50:48.648246+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 80.835 | 744.5 | -0.11% | 1.09x |
| 2 | PONS/USD | 72.567 | 0.1327 | -0.45% | 0.57x |
| 3 | XBT/USD | 65.542 | 47640.2 | -0.09% | 1.56x |
| 4 | SOL/USD | 62.936 | 58.01 | +0.14% | 0.40x |
| 5 | ETH/USD | 61.165 | 1461.63 | -0.06% | 1.19x |
| 6 | XRP/USD | 61.067 | 0.78087 | +0.05% | 0.64x |
| 7 | AVAX/USD | 57.838 | 5.827 | -0.03% | 0.08x |
| 8 | LTC/USD | 56.774 | 38.9 | +0.18% | 0.50x |
| 9 | HYPE/USD | 55.088 | 59.96 | +0.02% | 0.22x |
| 10 | SUI/USD | 53.728 | 0.5823 | -0.07% | 1.14x |
| 11 | TRX/USD | 47.117 | 0.270383 | +0.00% | 1.34x |
| 12 | XDG/USD | 44.760 | 0.0476682 | -0.03% | 1.79x |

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

- Persisted scans: 3892; predictions: 36941; observations: 2355377.
- Matured sampled outcomes across 1/6/24/48h: 106911; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 807 (sampled only; not a success-rate estimate).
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

**Writer:** 48964771266 · **Generation:** 3892 · **Legacy run:** 48964771266
**Main quote time:** 2026-12-12T10:50:56.742224+00:00 · **Legacy report time:** 2026-12-12T10:51:35.577603+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 744.5 | 81.19 | -0.11% | 1.09x | MODERATE 51/100 | HIGH 68/100 | Watch |
| 2 | XBT/USD | 47640.2 | 70.70 | -0.09% | 1.56x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 3 | PONS/USD | 0.1327 | 66.03 | -0.45% | 0.57x | WEAK 38/100 | EXTREME 88/100 | Do nothing |
| 4 | ETH/USD | 1461.63 | 62.76 | -0.06% | 1.19x | WEAK 41/100 | HIGH 68/100 | Watch |
| 5 | XRP/USD | 0.78087 | 57.67 | +0.05% | 0.64x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 6 | SOL/USD | 58.01 | 57.63 | +0.14% | 0.40x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 7 | SUI/USD | 0.5823 | 54.83 | -0.07% | 1.14x | WEAK 37/100 | HIGH 68/100 | Watch |
| 8 | LTC/USD | 38.9 | 52.63 | +0.18% | 0.50x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 9 | XDG/USD | 0.0476682 | 52.50 | -0.03% | 1.79x | MODERATE 46/100 | HIGH 61/100 | Watch |
| 10 | TRX/USD | 0.270383 | 50.58 | +0.00% | 1.34x | MODERATE 60/100 | HIGH 55/100 | Watch |
| 11 | AVAX/USD | 5.827 | 48.46 | -0.03% | 0.08x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | HYPE/USD | 59.96 | 47.36 | +0.02% | 0.22x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |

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
