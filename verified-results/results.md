# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T11:22:27.102590+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49274264821
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 3527a05081ecb0af00836e2191829dac4257c934 (atomic ledger/results publication)
**Ledger generation:** 4101 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 61.92 | 78.044 | 59.546 | +0.76% | +0.70% | 8.12x | 1.6 | 2026-12-14T11:22:19.551834+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | MOG/USD | 6.071e-08 | 69.729 | 56.267 | +9.94% | +0.17% | 2.26x | 42.9 | 2026-12-14T11:22:19.551834+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | MON/USD | 0.00726 | 66.701 | 69.760 | +7.40% | -0.95% | 1.17x | 27.6 | 2026-12-14T11:22:19.551834+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 4 | STRK/USD | 0.04031 | 65.810 | 64.854 | +4.95% | +1.23% | 0.48x | 14.9 | 2026-12-14T11:22:19.551834+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | CRO/USD | 0.0351 | 64.374 | 56.313 | +6.46% | +1.15% | 1.23x | 42.9 | 2026-12-14T11:22:19.551834+00:00 | Not calibrated | MODERATE 52/100 | EXTREME 89/100 | Do nothing | WATCH |
| 6 | ALGO/USD | 0.09481 | 63.468 | 50.358 | +2.00% | -0.38% | 3.55x | 8.4 | 2026-12-14T11:22:19.551834+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 7 | CC/USD | 0.0719 | 51.203 | 49.444 | +2.52% | -0.70% | 1.53x | 2.8 | 2026-12-14T11:22:19.551834+00:00 | Not calibrated | MODERATE 46/100 | HIGH 66/100 | Watch | WATCH |
| 8 | UNI/USD | 4.0004 | 47.673 | 44.383 | +1.13% | -0.24% | 1.45x | 4.8 | 2026-12-14T11:22:19.551834+00:00 | Not calibrated | WEAK 44/100 | HIGH 61/100 | Watch | WATCH |
| 9 | FARTCOIN/USD | 0.05835 | 46.369 | 35.113 | +0.97% | -0.09% | 2.17x | 6.9 | 2026-12-14T11:22:19.551834+00:00 | Not calibrated | MODERATE 53/100 | HIGH 66/100 | Watch | WATCH |
| 10 | TAO/USD | 150.146 | 44.892 | 52.684 | +1.26% | +0.12% | 0.16x | 4.9 | 2026-12-14T11:22:19.551834+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | TRX/USD | 0.277586 | 33.607 | 37.965 | +0.50% | +0.03% | 0.55x | 1.3 | 2026-12-14T11:22:19.551834+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 12 | HBAR/USD | 0.04771 | 32.029 | 38.901 | +1.06% | -0.36% | 0.49x | 2.1 | 2026-12-14T11:22:19.551834+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 69.760 | 0.00726 | -0.95% | 1.17x |
| 2 | STRK/USD | 64.854 | 0.04031 | +1.23% | 0.48x |
| 3 | HYPE/USD | 59.546 | 61.92 | +0.70% | 8.12x |
| 4 | CRO/USD | 56.313 | 0.0351 | +1.15% | 1.23x |
| 5 | MOG/USD | 56.267 | 6.071e-08 | +0.17% | 2.26x |
| 6 | TAO/USD | 52.684 | 150.146 | +0.12% | 0.16x |
| 7 | ALGO/USD | 50.358 | 0.09481 | -0.38% | 3.55x |
| 8 | CC/USD | 49.444 | 0.0719 | -0.70% | 1.53x |
| 9 | UNI/USD | 44.383 | 4.0004 | -0.24% | 1.45x |
| 10 | HBAR/USD | 38.901 | 0.04771 | -0.36% | 0.49x |
| 11 | TRX/USD | 37.965 | 0.277586 | +0.03% | 0.55x |
| 12 | FARTCOIN/USD | 35.113 | 0.05835 | -0.09% | 2.17x |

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

- Persisted scans: 4101; predictions: 39388; observations: 2481158.
- Matured sampled outcomes across 1/6/24/48h: 116863; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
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

**Writer:** 49274264821 · **Generation:** 4101 · **Legacy run:** 49274264821
**Main quote time:** 2026-12-14T11:22:27.102590+00:00 · **Legacy report time:** 2026-12-14T11:23:22.833773+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 61.92 | 78.04 | +0.70% | 8.12x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | MOG/USD ⭐ | 6.071e-08 | 69.73 | +0.17% | 2.26x | STRONG 75/100 | VERY_HIGH 82/100 | Watch |
| 3 | MON/USD | 0.00726 | 66.70 | -0.95% | 1.17x | WEAK 33/100 | VERY_HIGH 80/100 | Do nothing |
| 4 | STRK/USD | 0.04031 | 65.81 | +1.23% | 0.48x | MODERATE 58/100 | VERY_HIGH 76/100 | Watch |
| 5 | CRO/USD ⭐ | 0.0351 | 64.37 | +1.15% | 1.23x | MODERATE 62/100 | EXTREME 89/100 | Do nothing |
| 6 | ALGO/USD | 0.09481 | 63.47 | -0.38% | 3.55x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 7 | CC/USD | 0.0719 | 51.20 | -0.70% | 1.53x | MODERATE 46/100 | HIGH 66/100 | Watch |
| 8 | UNI/USD | 4.0004 | 47.67 | -0.24% | 1.45x | WEAK 44/100 | HIGH 61/100 | Watch |
| 9 | FARTCOIN/USD | 0.05835 | 46.37 | -0.09% | 2.17x | MODERATE 53/100 | HIGH 66/100 | Watch |
| 10 | TAO/USD | 150.146 | 44.89 | +0.12% | 0.16x | WEAK 42/100 | VERY_HIGH 70/100 | Watch |
| 11 | TRX/USD | 0.277586 | 33.61 | +0.03% | 0.55x | WEAK 37/100 | VERY_HIGH 75/100 | Watch |
| 12 | HBAR/USD | 0.04771 | 32.03 | -0.36% | 0.49x | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MOG/USD ⭐ | 6.071e-08 | 76.48 | +0.17% | 2.26x | 2555 | STRONG 78/100 | VERY_HIGH 82/100 | Watch |
| 2 | CRO/USD ⭐ | 0.03503 | 76.03 | +1.15% | 1.23x | 3378 | MODERATE 68/100 | VERY_HIGH 79/100 | Watch |
| 3 | HYPE/USD ⭐ | 61.93 | 65.01 | +0.70% | 8.12x | 9292 | STRONG 98/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** HYPE/USD, MOG/USD, CRO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
