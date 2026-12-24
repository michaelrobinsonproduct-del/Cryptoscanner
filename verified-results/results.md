# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T21:46:42.300070+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51671676630
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 8dda47464c5a97683dc1d38f49b0b31f367aa32a (atomic ledger/results publication)
**Ledger generation:** 5314 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 757.85 | 92.665 | 97.822 | +6.48% | -0.11% | 0.54x | 4.4 | 2026-12-24T21:46:32.950105+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | PUMP/USD | 0.003008 | 77.808 | 80.487 | +7.74% | -0.23% | 0.85x | 13.3 | 2026-12-24T21:46:32.950105+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 3 | XBT/USD | 48485.8 | 77.656 | 77.048 | +3.15% | -0.05% | 1.08x | 0.0 | 2026-12-24T21:46:32.950105+00:00 | Not calibrated | MODERATE 49/100 | HIGH 68/100 | Watch | WATCH |
| 4 | LINK/USD | 7.84397 | 76.565 | 62.629 | +1.73% | -0.21% | 6.53x | 4.2 | 2026-12-24T21:46:32.950105+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 5 | HYPE/USD | 69.52 | 73.528 | 67.124 | +2.04% | +0.49% | 1.39x | 4.3 | 2026-12-24T21:46:32.950105+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 6 | WLFI/USD | 0.00698 | 72.211 | 69.348 | +7.06% | +0.29% | 1.14x | 14.3 | 2026-12-24T21:46:32.950105+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 7 | XRP/USD | 0.79661 | 66.182 | 74.444 | +2.89% | -0.28% | 0.31x | 1.5 | 2026-12-24T21:46:32.950105+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | SOL/USD | 60.26 | 65.160 | 66.356 | +1.86% | +0.03% | 0.86x | 3.3 | 2026-12-24T21:46:32.950105+00:00 | Not calibrated | MODERATE 53/100 | HIGH 62/100 | Watch | WATCH |
| 9 | ALGO/USD | 0.1119 | 64.463 | 70.658 | +2.81% | +0.22% | 0.27x | 0.9 | 2026-12-24T21:46:32.950105+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | ETH/USD | 1546.32 | 59.686 | 64.963 | +1.43% | -0.01% | 0.48x | 0.1 | 2026-12-24T21:46:32.950105+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | TRX/USD | 0.286047 | 59.559 | 44.496 | +0.61% | +0.01% | 2.66x | 1.4 | 2026-12-24T21:46:32.950105+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 12 | XLM/USD | 0.11769 | 55.609 | 63.429 | +2.15% | -0.14% | 0.29x | 1.7 | 2026-12-24T21:46:32.950105+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 97.822 | 757.85 | -0.11% | 0.54x |
| 2 | PUMP/USD | 80.487 | 0.003008 | -0.23% | 0.85x |
| 3 | XBT/USD | 77.048 | 48485.8 | -0.05% | 1.08x |
| 4 | XRP/USD | 74.444 | 0.79661 | -0.28% | 0.31x |
| 5 | ALGO/USD | 70.658 | 0.1119 | +0.22% | 0.27x |
| 6 | WLFI/USD | 69.348 | 0.00698 | +0.29% | 1.14x |
| 7 | HYPE/USD | 67.124 | 69.52 | +0.49% | 1.39x |
| 8 | SOL/USD | 66.356 | 60.26 | +0.03% | 0.86x |
| 9 | ETH/USD | 64.963 | 1546.32 | -0.01% | 0.48x |
| 10 | XLM/USD | 63.429 | 0.11769 | -0.14% | 0.29x |
| 11 | LINK/USD | 62.629 | 7.84397 | -0.21% | 6.53x |
| 12 | TRX/USD | 44.496 | 0.286047 | +0.01% | 2.66x |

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

- Persisted scans: 5314; predictions: 51510; observations: 3209154.
- Matured sampled outcomes across 1/6/24/48h: 152774; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1131 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51671676630 · **Generation:** 5314 · **Legacy run:** 51671676630
**Main quote time:** 2026-12-24T21:46:42.300070+00:00 · **Legacy report time:** 2026-12-24T21:47:05.127329+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 757.85 | 92.66 | -0.11% | 0.54x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 2 | PUMP/USD | 0.003008 | 77.81 | -0.23% | 0.85x | WEAK 39/100 | VERY_HIGH 74/100 | Watch |
| 3 | XBT/USD | 48485.8 | 77.66 | -0.05% | 1.08x | MODERATE 49/100 | HIGH 68/100 | Watch |
| 4 | LINK/USD | 7.84397 | 76.57 | -0.21% | 6.53x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 5 | HYPE/USD | 69.52 | 73.53 | +0.49% | 1.39x | STRONG 82/100 | HIGH 55/100 | Watch |
| 6 | WLFI/USD | 0.00698 | 72.21 | +0.29% | 1.14x | MODERATE 66/100 | VERY_HIGH 80/100 | Watch |
| 7 | XRP/USD | 0.79661 | 66.18 | -0.28% | 0.31x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 8 | SOL/USD | 60.26 | 65.16 | +0.03% | 0.86x | MODERATE 53/100 | HIGH 62/100 | Watch |
| 9 | ALGO/USD | 0.1119 | 64.46 | +0.22% | 0.27x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 10 | ETH/USD | 1546.32 | 59.69 | -0.01% | 0.48x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 11 | TRX/USD | 0.286047 | 59.56 | +0.01% | 2.66x | STRONG 75/100 | HIGH 55/100 | Watch |
| 12 | XLM/USD | 0.11769 | 55.61 | -0.14% | 0.29x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |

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
