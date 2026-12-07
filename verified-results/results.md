# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T12:48:37.352814+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47823194218
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 6efe83df198bd77cdd09b5a8ae1b7658d26d2e74 (atomic ledger/results publication)
**Ledger generation:** 3390 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 315.46 | 95.817 | 85.932 | +5.78% | -1.02% | 2.69x | 19.0 | 2026-12-07T12:48:30.938571+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 71/100 | Watch | WATCH |
| 2 | AKE/USD | 0.00050752 | 79.971 | 58.999 | +5.65% | +1.27% | 2.46x | 26.0 | 2026-12-07T12:48:30.938571+00:00 | Not calibrated | STRONG 85/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | XRP/USD | 0.7878 | 70.811 | 71.863 | +2.42% | -0.34% | 1.07x | 0.1 | 2026-12-07T12:48:30.938571+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |
| 4 | TRX/USD | 0.265705 | 69.464 | 58.710 | +0.72% | -0.11% | 2.13x | 2.1 | 2026-12-07T12:48:30.938571+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 5 | PEPE/USD | 3.625e-06 | 68.744 | 76.761 | +3.31% | -0.79% | 0.59x | 2.8 | 2026-12-07T12:48:30.938571+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | ETH/USD | 1460.03 | 68.741 | 69.316 | +2.05% | -0.14% | 1.01x | 0.1 | 2026-12-07T12:48:30.938571+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 7 | XLM/USD | 0.121779 | 67.899 | 61.657 | +1.77% | -0.61% | 1.93x | 4.6 | 2026-12-07T12:48:30.938571+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 8 | XDG/USD | 0.0492088 | 66.912 | 56.788 | +0.43% | -0.43% | 2.23x | 2.5 | 2026-12-07T12:48:30.938571+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 9 | XBT/USD | 46802.9 | 62.212 | 61.284 | +0.90% | -0.41% | 1.30x | 0.0 | 2026-12-07T12:48:30.938571+00:00 | Not calibrated | WEAK 41/100 | HIGH 61/100 | Watch | WATCH |
| 10 | LTC/USD | 34.79 | 60.240 | 54.345 | +0.32% | -0.29% | 1.73x | 5.8 | 2026-12-07T12:48:30.938571+00:00 | Not calibrated | MODERATE 50/100 | HIGH 61/100 | Watch | WATCH |
| 11 | BCH/USD | 184.82 | 60.115 | 55.056 | +2.46% | -0.37% | 1.69x | 5.4 | 2026-12-07T12:48:30.938571+00:00 | Not calibrated | MODERATE 50/100 | HIGH 61/100 | Watch | WATCH |
| 12 | SOL/USD | 61.42 | 58.841 | 57.276 | +0.44% | -0.18% | 1.25x | 1.6 | 2026-12-07T12:48:30.938571+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 85.932 | 315.46 | -1.02% | 2.69x |
| 2 | PEPE/USD | 76.761 | 3.625e-06 | -0.79% | 0.59x |
| 3 | XRP/USD | 71.863 | 0.7878 | -0.34% | 1.07x |
| 4 | ETH/USD | 69.316 | 1460.03 | -0.14% | 1.01x |
| 5 | XLM/USD | 61.657 | 0.121779 | -0.61% | 1.93x |
| 6 | XBT/USD | 61.284 | 46802.9 | -0.41% | 1.30x |
| 7 | AKE/USD | 58.999 | 0.00050752 | +1.27% | 2.46x |
| 8 | TRX/USD | 58.710 | 0.265705 | -0.11% | 2.13x |
| 9 | SOL/USD | 57.276 | 61.42 | -0.18% | 1.25x |
| 10 | XDG/USD | 56.788 | 0.0492088 | -0.43% | 2.23x |
| 11 | BCH/USD | 55.056 | 184.82 | -0.37% | 1.69x |
| 12 | LTC/USD | 54.345 | 34.79 | -0.29% | 1.73x |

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

- Persisted scans: 3390; predictions: 31604; observations: 2056184.
- Matured sampled outcomes across 1/6/24/48h: 89825; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 615 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47823194218 · **Generation:** 3390 · **Legacy run:** 47823194218
**Main quote time:** 2026-12-07T12:48:37.352814+00:00 · **Legacy report time:** 2026-12-07T12:49:18.770891+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 315.46 | 95.82 | -1.02% | 2.69x | STRONG 73/100 | VERY_HIGH 71/100 | Watch |
| 2 | AKE/USD ⭐ | 0.00050752 | 79.97 | +1.27% | 2.46x | STRONG 95/100 | VERY_HIGH 72/100 | Watch |
| 3 | XRP/USD | 0.7878 | 70.81 | -0.34% | 1.07x | MODERATE 45/100 | HIGH 68/100 | Watch |
| 4 | TRX/USD | 0.265705 | 69.46 | -0.11% | 2.13x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 5 | PEPE/USD | 3.625e-06 | 68.74 | -0.79% | 0.59x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 6 | ETH/USD | 1460.03 | 68.74 | -0.14% | 1.01x | WEAK 44/100 | HIGH 68/100 | Watch |
| 7 | XLM/USD | 0.121779 | 67.90 | -0.61% | 1.93x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 8 | XDG/USD | 0.0492088 | 66.91 | -0.43% | 2.23x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 9 | XBT/USD | 46802.9 | 62.21 | -0.41% | 1.30x | WEAK 41/100 | HIGH 61/100 | Watch |
| 10 | LTC/USD | 34.79 | 60.24 | -0.29% | 1.73x | MODERATE 50/100 | HIGH 61/100 | Watch |
| 11 | BCH/USD | 184.82 | 60.11 | -0.37% | 1.69x | MODERATE 50/100 | HIGH 61/100 | Watch |
| 12 | SOL/USD | 61.42 | 58.84 | -0.18% | 1.25x | WEAK 39/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | AKE/USD ⭐ | 0.00050724 | 81.12 | +1.27% | 2.46x | 5787 | STRONG 91/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** AKE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
