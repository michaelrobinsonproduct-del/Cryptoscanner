# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T17:49:04.065170+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48365332634
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b72c1a101e144b17d61a662af97a0b654c70db9d (atomic ledger/results publication)
**Ledger generation:** 3572 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 63.4 | 112.709 | 99.212 | +6.88% | +0.05% | 2.33x | 1.6 | 2026-12-09T17:48:56.041928+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | XBT/USD | 50666.2 | 102.767 | 99.566 | +7.13% | +0.21% | 1.21x | 0.9 | 2026-12-09T17:48:56.041928+00:00 | Not calibrated | STRONG 85/100 | HIGH 62/100 | Watch | WATCH |
| 3 | ETH/USD | 1501.06 | 98.065 | 90.585 | +5.09% | +0.10% | 1.70x | 0.1 | 2026-12-09T17:48:56.041928+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 4 | TRUST/USD | 0.07586 | 89.013 | 81.609 | +7.83% | +1.51% | 0.99x | 19.8 | 2026-12-09T17:48:56.041928+00:00 | Not calibrated | STRONG 70/100 | HIGH 68/100 | Watch | WATCH |
| 5 | LINK/USD | 7.44799 | 81.505 | 70.440 | +2.50% | -0.31% | 2.26x | 4.2 | 2026-12-09T17:48:56.041928+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 6 | CC/USD | 0.07126 | 81.460 | 67.493 | +5.03% | +0.82% | 1.99x | 5.6 | 2026-12-09T17:48:56.041928+00:00 | Not calibrated | STRONG 86/100 | HIGH 60/100 | Consider small entry | WATCH |
| 7 | LTC/USD | 35.82 | 80.302 | 70.313 | +2.52% | -0.42% | 2.21x | 2.8 | 2026-12-09T17:48:56.041928+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 8 | XRP/USD | 0.80662 | 76.288 | 70.891 | +2.30% | -0.05% | 1.56x | 0.4 | 2026-12-09T17:48:56.041928+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 9 | SOL/USD | 61.87 | 74.434 | 79.879 | +3.67% | +0.28% | 0.32x | 1.6 | 2026-12-09T17:48:56.041928+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | VVV/USD | 24.134 | 68.177 | 75.620 | +4.94% | -0.69% | 0.60x | 8.3 | 2026-12-09T17:48:56.041928+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | PIEVERSE/USD | 4.4655 | 62.557 | 68.337 | +6.73% | +0.61% | 0.12x | 19.5 | 2026-12-09T17:48:56.041928+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 12 | AVAX/USD | 5.821 | 57.841 | 54.965 | +2.55% | +0.14% | 1.22x | 1.7 | 2026-12-09T17:48:56.041928+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 99.566 | 50666.2 | +0.21% | 1.21x |
| 2 | HYPE/USD | 99.212 | 63.4 | +0.05% | 2.33x |
| 3 | ETH/USD | 90.585 | 1501.06 | +0.10% | 1.70x |
| 4 | TRUST/USD | 81.609 | 0.07586 | +1.51% | 0.99x |
| 5 | SOL/USD | 79.879 | 61.87 | +0.28% | 0.32x |
| 6 | VVV/USD | 75.620 | 24.134 | -0.69% | 0.60x |
| 7 | XRP/USD | 70.891 | 0.80662 | -0.05% | 1.56x |
| 8 | LINK/USD | 70.440 | 7.44799 | -0.31% | 2.26x |
| 9 | LTC/USD | 70.313 | 35.82 | -0.42% | 2.21x |
| 10 | PIEVERSE/USD | 68.337 | 4.4655 | +0.61% | 0.12x |
| 11 | CC/USD | 67.493 | 0.07126 | +0.82% | 1.99x |
| 12 | AVAX/USD | 54.965 | 5.821 | +0.14% | 1.22x |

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

- Persisted scans: 3572; predictions: 33592; observations: 2164622.
- Matured sampled outcomes across 1/6/24/48h: 94207; gap abstentions: 36373. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 634 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48365332634 · **Generation:** 3572 · **Legacy run:** 48365332634
**Main quote time:** 2026-12-09T17:49:04.065170+00:00 · **Legacy report time:** 2026-12-09T17:49:34.671551+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 63.4 | 112.71 | +0.05% | 2.33x | STRONG 95/100 | HIGH 55/100 | Watch |
| 2 | XBT/USD ⭐ | 50666.2 | 102.77 | +0.21% | 1.21x | STRONG 95/100 | HIGH 62/100 | Watch |
| 3 | ETH/USD ⭐ | 1501.06 | 98.07 | +0.10% | 1.70x | STRONG 94/100 | HIGH 55/100 | Watch |
| 4 | TRUST/USD | 0.07586 | 89.01 | +1.51% | 0.99x | STRONG 70/100 | HIGH 68/100 | Watch |
| 5 | LINK/USD | 7.44799 | 81.51 | -0.31% | 2.26x | STRONG 71/100 | HIGH 61/100 | Watch |
| 6 | CC/USD ⭐ | 0.07126 | 81.46 | +0.82% | 1.99x | STRONG 96/100 | HIGH 60/100 | Consider small entry |
| 7 | LTC/USD | 35.82 | 80.30 | -0.42% | 2.21x | STRONG 70/100 | HIGH 61/100 | Watch |
| 8 | XRP/USD | 0.80662 | 76.29 | -0.05% | 1.56x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 9 | SOL/USD | 61.87 | 74.43 | +0.28% | 0.32x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 10 | VVV/USD | 24.134 | 68.18 | -0.69% | 0.60x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 11 | PIEVERSE/USD | 4.4655 | 62.56 | +0.61% | 0.12x | MODERATE 56/100 | VERY_HIGH 81/100 | Watch |
| 12 | AVAX/USD | 5.821 | 57.84 | +0.14% | 1.22x | MODERATE 54/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1501.13 | 100.00 | +0.10% | 1.70x | 51479 | STRONG 95/100 | HIGH 55/100 | Watch |
| 2 | XBT/USD ⭐ | 50703.9 | 100.00 | +0.21% | 1.21x | 160938 | STRONG 95/100 | HIGH 62/100 | Watch |
| 3 | CC/USD ⭐ | 0.07123 | 79.48 | +0.82% | 1.99x | 4291 | STRONG 95/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** XBT/USD, ETH/USD, CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
