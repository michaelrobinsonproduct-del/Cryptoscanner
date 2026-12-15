# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T23:39:09.006341+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49675092668
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 85c35110d9fc96280c584ec1af5afa6eebb27e46 (atomic ledger/results publication)
**Ledger generation:** 4309 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 22.966 | 106.553 | 91.270 | +6.72% | +0.06% | 7.68x | 4.8 | 2026-12-15T23:39:00.416394+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.1001 | 88.133 | 94.010 | +10.00% | -0.25% | 0.54x | 12.0 | 2026-12-15T23:39:00.416394+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | LTC/USD | 40.46 | 70.971 | 67.549 | +2.15% | +0.88% | 0.90x | 4.9 | 2026-12-15T23:39:00.416394+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 4 | FARTCOIN/USD | 0.0582 | 66.996 | 74.521 | +6.77% | -0.70% | 0.60x | 18.9 | 2026-12-15T23:39:00.416394+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 5 | HYPE/USD | 61.79 | 66.905 | 63.379 | +1.43% | -0.18% | 1.44x | 3.2 | 2026-12-15T23:39:00.416394+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 6 | LINK/USD | 6.9083 | 65.478 | 51.389 | +0.27% | -0.18% | 4.52x | 8.4 | 2026-12-15T23:39:00.416394+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 7 | DRV/USD | 0.30752 | 65.241 | 68.362 | +7.86% | -0.36% | 0.87x | 17.3 | 2026-12-15T23:39:00.416394+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 8 | NIGHT/USD | 0.03478 | 63.604 | 50.330 | +1.08% | -0.35% | 7.03x | 2.9 | 2026-12-15T23:39:00.416394+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 9 | NEAR/USD | 2.331 | 58.655 | 63.865 | +1.54% | +0.03% | 0.46x | 3.9 | 2026-12-15T23:39:00.416394+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XAUT/USD | 3681.1 | 57.327 | 42.137 | +0.94% | +0.04% | 120.01x | 0.3 | 2026-12-15T23:39:00.416394+00:00 | Not calibrated | STRONG 74/100 | HIGH 60/100 | Watch | WATCH |
| 11 | INJ/USD | 4.685 | 56.978 | 42.404 | +1.34% | -0.09% | 4.31x | 6.4 | 2026-12-15T23:39:00.416394+00:00 | Not calibrated | MODERATE 58/100 | HIGH 66/100 | Watch | WATCH |
| 12 | TRX/USD | 0.279009 | 55.930 | 41.517 | +0.28% | -0.12% | 2.76x | 3.9 | 2026-12-15T23:39:00.416394+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 94.010 | 0.1001 | -0.25% | 0.54x |
| 2 | VVV/USD | 91.270 | 22.966 | +0.06% | 7.68x |
| 3 | FARTCOIN/USD | 74.521 | 0.0582 | -0.70% | 0.60x |
| 4 | DRV/USD | 68.362 | 0.30752 | -0.36% | 0.87x |
| 5 | LTC/USD | 67.549 | 40.46 | +0.88% | 0.90x |
| 6 | NEAR/USD | 63.865 | 2.331 | +0.03% | 0.46x |
| 7 | HYPE/USD | 63.379 | 61.79 | -0.18% | 1.44x |
| 8 | LINK/USD | 51.389 | 6.9083 | -0.18% | 4.52x |
| 9 | NIGHT/USD | 50.330 | 0.03478 | -0.35% | 7.03x |
| 10 | INJ/USD | 42.404 | 4.685 | -0.09% | 4.31x |
| 11 | XAUT/USD | 42.137 | 3681.1 | +0.04% | 120.01x |
| 12 | TRX/USD | 41.517 | 0.279009 | -0.12% | 2.76x |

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

- Persisted scans: 4309; predictions: 41620; observations: 2605591.
- Matured sampled outcomes across 1/6/24/48h: 122897; gap abstentions: 38611. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49675092668 · **Generation:** 4309 · **Legacy run:** 49675092668
**Main quote time:** 2026-12-15T23:39:09.006341+00:00 · **Legacy report time:** 2026-12-15T23:39:39.697404+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 22.966 | 106.55 | +0.06% | 7.68x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | ALGO/USD | 0.1001 | 88.13 | -0.25% | 0.54x | WEAK 44/100 | VERY_HIGH 82/100 | Watch |
| 3 | LTC/USD | 40.46 | 70.97 | +0.88% | 0.90x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 4 | FARTCOIN/USD | 0.0582 | 67.00 | -0.70% | 0.60x | WEAK 33/100 | VERY_HIGH 82/100 | Do nothing |
| 5 | HYPE/USD | 61.79 | 66.90 | -0.18% | 1.44x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 6 | LINK/USD | 6.9083 | 65.48 | -0.18% | 4.52x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 7 | DRV/USD | 0.30752 | 65.24 | -0.36% | 0.87x | WEAK 33/100 | VERY_HIGH 79/100 | Do nothing |
| 8 | NIGHT/USD | 0.03478 | 63.60 | -0.35% | 7.03x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 9 | NEAR/USD | 2.331 | 58.66 | +0.03% | 0.46x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 10 | XAUT/USD | 3681.1 | 57.33 | +0.04% | 120.01x | STRONG 74/100 | HIGH 60/100 | Watch |
| 11 | INJ/USD | 4.685 | 56.98 | -0.09% | 4.31x | MODERATE 58/100 | HIGH 66/100 | Watch |
| 12 | TRX/USD | 0.279009 | 55.93 | -0.12% | 2.76x | MODERATE 58/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 22.991 | 100.00 | +0.06% | 7.68x | 9598 | STRONG 100/100 | HIGH 55/100 | Watch |

**Same-run overlap:** VVV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
