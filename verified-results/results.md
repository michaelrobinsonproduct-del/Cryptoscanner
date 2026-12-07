# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T17:14:01.751594+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47875318765
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 88e34fd175f45e46dd9380129af93c3cb95248c2 (atomic ledger/results publication)
**Ledger generation:** 3416 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 618; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 600; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XPL/USD | 0.02601 | 101.886 | 76.268 | +11.06% | +2.12% | 4.43x | 7.7 | 2026-12-07T17:13:53.193266+00:00 | Not calibrated | STRONG 100/100 | HIGH 60/100 | Consider small entry | WATCH |
| 2 | XRP/USD | 0.78819 | 86.597 | 72.218 | +2.47% | -0.12% | 3.41x | 0.1 | 2026-12-07T17:13:53.193266+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XMR/USD | 312.99 | 82.129 | 84.848 | +4.95% | +0.84% | 0.31x | 9.6 | 2026-12-07T17:13:53.193266+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | PEARL/USD | 1.4713 | 75.002 | 71.432 | +5.93% | +0.07% | 1.32x | 8.2 | 2026-12-07T17:13:53.193266+00:00 | Not calibrated | STRONG 73/100 | HIGH 60/100 | Watch | WATCH |
| 5 | TRX/USD | 0.265236 | 73.169 | 57.520 | +0.54% | +0.13% | 2.53x | 2.5 | 2026-12-07T17:13:53.193266+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XLM/USD | 0.121492 | 70.846 | 59.885 | +1.53% | -0.81% | 2.78x | 3.5 | 2026-12-07T17:13:53.193266+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 7 | PEPE/USD | 3.617e-06 | 68.331 | 72.397 | +3.08% | -0.33% | 0.76x | 8.3 | 2026-12-07T17:13:53.193266+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 8 | VVV/USD | 24.182 | 67.424 | 68.581 | +3.05% | -0.30% | 1.04x | 6.6 | 2026-12-07T17:13:53.193266+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 9 | ETH/USD | 1455.92 | 65.673 | 65.347 | +1.76% | +0.19% | 0.94x | 4.0 | 2026-12-07T17:13:53.193266+00:00 | Not calibrated | MODERATE 53/100 | HIGH 62/100 | Watch | WATCH |
| 10 | XBT/USD | 47385.5 | 64.169 | 70.044 | +2.16% | -0.33% | 0.58x | 0.1 | 2026-12-07T17:13:53.193266+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | STX/USD | 0.2125 | 62.797 | 54.797 | +3.51% | +0.52% | 1.54x | 4.7 | 2026-12-07T17:13:53.193266+00:00 | Not calibrated | STRONG 76/100 | HIGH 60/100 | Watch | WATCH |
| 12 | PIEVERSE/USD | 3.8104 | 58.542 | 65.583 | +9.73% | -0.62% | 0.61x | 35.0 | 2026-12-07T17:13:53.193266+00:00 | Not calibrated | WEAK 19/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 84.848 | 312.99 | +0.84% | 0.31x |
| 2 | XPL/USD | 76.268 | 0.02601 | +2.12% | 4.43x |
| 3 | PEPE/USD | 72.397 | 3.617e-06 | -0.33% | 0.76x |
| 4 | XRP/USD | 72.218 | 0.78819 | -0.12% | 3.41x |
| 5 | PEARL/USD | 71.432 | 1.4713 | +0.07% | 1.32x |
| 6 | XBT/USD | 70.044 | 47385.5 | -0.33% | 0.58x |
| 7 | VVV/USD | 68.581 | 24.182 | -0.30% | 1.04x |
| 8 | PIEVERSE/USD | 65.583 | 3.8104 | -0.62% | 0.61x |
| 9 | ETH/USD | 65.347 | 1455.92 | +0.19% | 0.94x |
| 10 | XLM/USD | 59.885 | 0.121492 | -0.81% | 2.78x |
| 11 | TRX/USD | 57.520 | 0.265236 | +0.13% | 2.53x |
| 12 | STX/USD | 54.797 | 0.2125 | +0.52% | 1.54x |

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

- Persisted scans: 3416; predictions: 31916; observations: 2071852.
- Matured sampled outcomes across 1/6/24/48h: 91015; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 624 (sampled only; not a success-rate estimate).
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

**Writer:** 47875318765 · **Generation:** 3416 · **Legacy run:** 47875318765
**Main quote time:** 2026-12-07T17:14:01.751594+00:00 · **Legacy report time:** 2026-12-07T17:14:34.286904+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XPL/USD ⭐ | 0.02601 | 101.89 | +2.12% | 4.43x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | XRP/USD | 0.78819 | 86.60 | -0.12% | 3.41x | STRONG 73/100 | HIGH 61/100 | Watch |
| 3 | XMR/USD | 312.99 | 82.13 | +0.84% | 0.31x | STRONG 71/100 | VERY_HIGH 70/100 | Watch |
| 4 | PEARL/USD ⭐ | 1.4713 | 75.00 | +0.07% | 1.32x | STRONG 83/100 | HIGH 60/100 | Watch |
| 5 | TRX/USD | 0.265236 | 73.17 | +0.13% | 2.53x | STRONG 82/100 | HIGH 55/100 | Watch |
| 6 | XLM/USD | 0.121492 | 70.85 | -0.81% | 2.78x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 7 | PEPE/USD | 3.617e-06 | 68.33 | -0.33% | 0.76x | WEAK 39/100 | HIGH 68/100 | Watch |
| 8 | VVV/USD | 24.182 | 67.42 | -0.30% | 1.04x | WEAK 44/100 | HIGH 68/100 | Watch |
| 9 | ETH/USD | 1455.92 | 65.67 | +0.19% | 0.94x | MODERATE 53/100 | HIGH 62/100 | Watch |
| 10 | XBT/USD | 47385.5 | 64.17 | -0.33% | 0.58x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 11 | STX/USD | 0.2125 | 62.80 | +0.52% | 1.54x | STRONG 76/100 | HIGH 60/100 | Watch |
| 12 | PIEVERSE/USD | 3.8104 | 58.54 | -0.62% | 0.61x | WEAK 19/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XPL/USD ⭐ | 0.02615 | 87.47 | +2.12% | 4.43x | 6180 | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 2 | PEARL/USD ⭐ | 1.4716 | 73.92 | +0.07% | 1.32x | 3891 | STRONG 77/100 | HIGH 66/100 | Watch |

**Same-run overlap:** XPL/USD, PEARL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
