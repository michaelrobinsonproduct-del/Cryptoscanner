# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T17:38:55.096639+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46290362283
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 3b962d9afb3e7daca756c63e24217f37f23a9027 (atomic ledger/results publication)
**Ledger generation:** 2332 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 65.89 | 93.400 | 88.862 | +5.05% | +0.52% | 1.19x | 3.0 | 2026-11-29T17:38:46.380270+00:00 | Not calibrated | STRONG 82/100 | HIGH 62/100 | Watch | WATCH |
| 2 | ZEC/USD | 743.21 | 92.573 | 76.589 | +3.33% | +0.20% | 3.72x | 3.5 | 2026-11-29T17:38:46.380270+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Watch | WATCH |
| 3 | SOL/USD | 71.85 | 78.116 | 67.910 | +1.94% | -0.06% | 2.05x | 1.4 | 2026-11-29T17:38:46.380270+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XBT/USD | 59873.1 | 76.314 | 61.480 | +0.93% | -0.03% | 5.77x | 0.0 | 2026-11-29T17:38:46.380270+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 5 | NIGHT/USD | 0.05456 | 75.644 | 75.673 | +3.61% | -0.33% | 1.16x | 9.2 | 2026-11-29T17:38:46.380270+00:00 | Not calibrated | MODERATE 48/100 | HIGH 68/100 | Watch | WATCH |
| 6 | ETH/USD | 1652.4 | 72.651 | 57.666 | +0.39% | -0.00% | 2.56x | 0.1 | 2026-11-29T17:38:46.380270+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 7 | LINK/USD | 9.2476 | 72.116 | 60.118 | +2.30% | +0.41% | 2.00x | 2.9 | 2026-11-29T17:38:46.380270+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | PEPE/USD | 3.48e-06 | 64.579 | 66.197 | +3.08% | -0.26% | 0.97x | 2.9 | 2026-11-29T17:38:46.380270+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 9 | DRV/USD | 0.36415 | 62.482 | 62.674 | +5.29% | -0.08% | 1.02x | 14.3 | 2026-11-29T17:38:46.380270+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0577608 | 58.196 | 61.303 | +1.86% | -0.13% | 0.76x | 0.2 | 2026-11-29T17:38:46.380270+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | LTC/USD | 44.19 | 55.996 | 54.691 | +0.96% | +0.02% | 1.12x | 2.3 | 2026-11-29T17:38:46.380270+00:00 | Not calibrated | MODERATE 53/100 | HIGH 62/100 | Watch | WATCH |
| 12 | MELANIA/USD | 0.048 | 55.933 | 65.757 | +8.11% | -1.03% | 0.53x | 20.9 | 2026-11-29T17:38:46.380270+00:00 | Not calibrated | WEAK 23/100 | EXTREME 100/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 88.862 | 65.89 | +0.52% | 1.19x |
| 2 | ZEC/USD | 76.589 | 743.21 | +0.20% | 3.72x |
| 3 | NIGHT/USD | 75.673 | 0.05456 | -0.33% | 1.16x |
| 4 | SOL/USD | 67.910 | 71.85 | -0.06% | 2.05x |
| 5 | PEPE/USD | 66.197 | 3.48e-06 | -0.26% | 0.97x |
| 6 | MELANIA/USD | 65.757 | 0.048 | -1.03% | 0.53x |
| 7 | DRV/USD | 62.674 | 0.36415 | -0.08% | 1.02x |
| 8 | XBT/USD | 61.480 | 59873.1 | -0.03% | 5.77x |
| 9 | XDG/USD | 61.303 | 0.0577608 | -0.13% | 0.76x |
| 10 | LINK/USD | 60.118 | 9.2476 | +0.41% | 2.00x |
| 11 | ETH/USD | 57.666 | 1652.4 | -0.00% | 2.56x |
| 12 | LTC/USD | 54.691 | 44.19 | +0.02% | 1.12x |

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

- Persisted scans: 2332; predictions: 20397; observations: 1412602.
- Matured sampled outcomes across 1/6/24/48h: 51728; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 162 (sampled only; not a success-rate estimate).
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

**Writer:** 46290362283 · **Generation:** 2332 · **Legacy run:** 46290362283
**Main quote time:** 2026-11-29T17:38:55.096639+00:00 · **Legacy report time:** 2026-11-29T17:39:47.308717+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 65.89 | 93.40 | +0.52% | 1.19x | STRONG 92/100 | HIGH 62/100 | Watch |
| 2 | ZEC/USD ⭐ | 743.21 | 92.57 | +0.20% | 3.72x | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | SOL/USD | 71.85 | 78.12 | -0.06% | 2.05x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 4 | XBT/USD | 59873.1 | 76.31 | -0.03% | 5.77x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 5 | NIGHT/USD | 0.05456 | 75.64 | -0.33% | 1.16x | MODERATE 48/100 | HIGH 68/100 | Watch |
| 6 | ETH/USD | 1652.4 | 72.65 | -0.00% | 2.56x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 7 | LINK/USD ⭐ | 9.2476 | 72.12 | +0.41% | 2.00x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 8 | PEPE/USD | 3.48e-06 | 64.58 | -0.26% | 0.97x | WEAK 37/100 | HIGH 68/100 | Watch |
| 9 | DRV/USD | 0.36415 | 62.48 | -0.08% | 1.02x | WEAK 36/100 | VERY_HIGH 79/100 | Watch |
| 10 | XDG/USD | 0.0577608 | 58.20 | -0.13% | 0.76x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 11 | LTC/USD | 44.19 | 56.00 | +0.02% | 1.12x | MODERATE 53/100 | HIGH 62/100 | Watch |
| 12 | MELANIA/USD | 0.048 | 55.93 | -1.03% | 0.53x | WEAK 23/100 | EXTREME 100/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 65.83 | 99.30 | +0.52% | 1.19x | 15445 | STRONG 95/100 | HIGH 62/100 | Watch |
| 2 | ZEC/USD ⭐ | 742.68 | 90.55 | +0.20% | 3.72x | 18314 | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | PUMP/USD | 0.002647 | 77.27 | +0.23% | 1.98x | 2948 | STRONG 79/100 | HIGH 66/100 | Consider small entry |
| 4 | LINK/USD ⭐ | 9.2476 | 72.73 | +0.41% | 2.00x | 6237 | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 5 | TIA/USD | 0.3382 | 71.49 | +0.09% | 6.49x | 2054 | STRONG 81/100 | HIGH 67/100 | Watch |

**Same-run overlap:** HYPE/USD, ZEC/USD, LINK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
