# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T19:30:27.523052+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49883974404
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2ef023344548b0d15fddbab1d4c8a1dfba018029 (atomic ledger/results publication)
**Ledger generation:** 4414 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 24.806 | 106.165 | 90.134 | +7.77% | +0.21% | 3.06x | 8.9 | 2026-12-16T19:30:20.308346+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ZRO/USD | 0.642 | 93.513 | 73.018 | +6.47% | +1.10% | 7.62x | 15.6 | 2026-12-16T19:30:20.308346+00:00 | Not calibrated | STRONG 97/100 | HIGH 66/100 | Consider small entry | WATCH |
| 3 | PEPE/USD | 3.621e-06 | 90.291 | 79.535 | +4.74% | -0.85% | 3.29x | 2.8 | 2026-12-16T19:30:20.308346+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 4 | TAO/USD | 150.1303 | 81.829 | 78.878 | +3.96% | -0.30% | 1.45x | 7.7 | 2026-12-16T19:30:20.308346+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 5 | HYPE/USD | 63.14 | 71.398 | 65.150 | +1.79% | +0.11% | 1.57x | 4.8 | 2026-12-16T19:30:20.308346+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |
| 6 | ZEC/USD | 630.67 | 70.487 | 68.451 | +2.22% | +1.18% | 0.61x | 4.1 | 2026-12-16T19:30:20.308346+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | FARTCOIN/USD | 0.0615 | 69.378 | 71.733 | +5.74% | +0.80% | 0.36x | 11.3 | 2026-12-16T19:30:20.308346+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | XMR/USD | 350.97 | 66.571 | 55.905 | +0.48% | +0.83% | 1.65x | 4.8 | 2026-12-16T19:30:20.308346+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 9 | LTC/USD | 40.83 | 64.147 | 56.342 | +0.54% | +0.02% | 1.77x | 4.9 | 2026-12-16T19:30:20.308346+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 10 | WLD/USD | 0.197 | 63.116 | 71.382 | +5.80% | -0.50% | 0.43x | 5.1 | 2026-12-16T19:30:20.308346+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 11 | ENA/USD | 0.1005 | 61.772 | 65.104 | +4.25% | -0.69% | 1.01x | 19.9 | 2026-12-16T19:30:20.308346+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 12 | SENT/USD | 0.024621 | 56.868 | 69.670 | +8.57% | -1.01% | 0.22x | 12.6 | 2026-12-16T19:30:20.308346+00:00 | Not calibrated | WEAK 28/100 | EXTREME 98/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 90.134 | 24.806 | +0.21% | 3.06x |
| 2 | PEPE/USD | 79.535 | 3.621e-06 | -0.85% | 3.29x |
| 3 | TAO/USD | 78.878 | 150.1303 | -0.30% | 1.45x |
| 4 | ZRO/USD | 73.018 | 0.642 | +1.10% | 7.62x |
| 5 | FARTCOIN/USD | 71.733 | 0.0615 | +0.80% | 0.36x |
| 6 | WLD/USD | 71.382 | 0.197 | -0.50% | 0.43x |
| 7 | SENT/USD | 69.670 | 0.024621 | -1.01% | 0.22x |
| 8 | ZEC/USD | 68.451 | 630.67 | +1.18% | 0.61x |
| 9 | HYPE/USD | 65.150 | 63.14 | +0.11% | 1.57x |
| 10 | ENA/USD | 65.104 | 0.1005 | -0.69% | 1.01x |
| 11 | LTC/USD | 56.342 | 40.83 | +0.02% | 1.77x |
| 12 | XMR/USD | 55.905 | 350.97 | +0.83% | 1.65x |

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

- Persisted scans: 4414; predictions: 42853; observations: 2668467.
- Matured sampled outcomes across 1/6/24/48h: 126116; gap abstentions: 40263. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49883974404 · **Generation:** 4414 · **Legacy run:** 49883974404
**Main quote time:** 2026-12-16T19:30:27.523052+00:00 · **Legacy report time:** 2026-12-16T19:31:05.242589+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 24.806 | 106.17 | +0.21% | 3.06x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ZRO/USD ⭐ | 0.642 | 93.51 | +1.10% | 7.62x | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 3 | PEPE/USD | 3.621e-06 | 90.29 | -0.85% | 3.29x | STRONG 75/100 | HIGH 61/100 | Watch |
| 4 | TAO/USD | 150.1303 | 81.83 | -0.30% | 1.45x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 5 | HYPE/USD ⭐ | 63.14 | 71.40 | +0.11% | 1.57x | STRONG 81/100 | HIGH 55/100 | Watch |
| 6 | ZEC/USD | 630.67 | 70.49 | +1.18% | 0.61x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 7 | FARTCOIN/USD | 0.0615 | 69.38 | +0.80% | 0.36x | MODERATE 60/100 | VERY_HIGH 76/100 | Watch |
| 8 | XMR/USD | 350.97 | 66.57 | +0.83% | 1.65x | STRONG 78/100 | HIGH 55/100 | Watch |
| 9 | LTC/USD | 40.83 | 64.15 | +0.02% | 1.77x | MODERATE 67/100 | HIGH 55/100 | Watch |
| 10 | WLD/USD | 0.197 | 63.12 | -0.50% | 0.43x | WEAK 37/100 | VERY_HIGH 81/100 | Watch |
| 11 | ENA/USD | 0.1005 | 61.77 | -0.69% | 1.01x | WEAK 36/100 | VERY_HIGH 74/100 | Watch |
| 12 | SENT/USD | 0.024621 | 56.87 | -1.01% | 0.22x | WEAK 28/100 | EXTREME 98/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 24.776 | 90.20 | +0.21% | 3.06x | 11370 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ZRO/USD ⭐ | 0.641 | 75.91 | +1.10% | 7.62x | 1575 | STRONG 98/100 | HIGH 66/100 | Consider small entry |
| 3 | HYPE/USD ⭐ | 63.14 | 69.74 | +0.11% | 1.57x | 16601 | STRONG 80/100 | HIGH 55/100 | Watch |

**Same-run overlap:** VVV/USD, ZRO/USD, HYPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
