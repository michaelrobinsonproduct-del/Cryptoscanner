# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T12:14:00.913612+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48298696050
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4e1b98b20da30b7e3544bdb4ec7bda186a5392f0 (atomic ledger/results publication)
**Ledger generation:** 3542 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 597; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 48637.7 | 76.881 | 74.881 | +2.84% | +0.12% | 1.14x | 0.0 | 2026-12-09T12:13:53.342961+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 2 | HYPE/USD | 61.37 | 73.672 | 77.562 | +3.46% | -0.18% | 0.70x | 3.3 | 2026-12-09T12:13:53.342961+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | ANTS/USD | 0.3249 | 72.943 | 75.177 | +7.80% | -0.46% | 1.01x | 9.2 | 2026-12-09T12:13:53.342961+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | ETH/USD | 1443.57 | 71.276 | 61.751 | +1.06% | -0.11% | 2.01x | 1.4 | 2026-12-09T12:13:53.342961+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 5 | LINK/USD | 7.29843 | 69.817 | 56.146 | +0.45% | -0.27% | 4.61x | 4.0 | 2026-12-09T12:13:53.342961+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 6 | LTC/USD | 35.39 | 60.907 | 62.603 | +1.29% | -0.23% | 0.94x | 2.8 | 2026-12-09T12:13:53.342961+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 7 | SOL/USD | 60.75 | 60.703 | 66.727 | +1.79% | -0.15% | 0.47x | 1.6 | 2026-12-09T12:13:53.342961+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | XRP/USD | 0.79558 | 58.326 | 60.271 | +0.90% | -0.13% | 0.87x | 2.0 | 2026-12-09T12:13:53.342961+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 9 | TRUST/USD | 0.0778 | 56.595 | 81.826 | +10.59% | -4.07% | 0.51x | 23.2 | 2026-12-09T12:13:53.342961+00:00 | Not calibrated | WEAK 23/100 | EXTREME 92/100 | Do nothing | WATCH |
| 10 | XMR/USD | 352.07 | 55.858 | 60.133 | +1.51% | -0.01% | 0.58x | 10.8 | 2026-12-09T12:13:53.342961+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 11 | XAUT/USD | 3751.9 | 49.620 | 35.126 | +0.56% | -0.10% | 52.82x | 0.5 | 2026-12-09T12:13:53.342961+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 12 | XLM/USD | 0.121869 | 46.954 | 47.705 | +0.49% | +0.09% | 0.88x | 0.1 | 2026-12-09T12:13:53.342961+00:00 | Not calibrated | WEAK 43/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TRUST/USD | 81.826 | 0.0778 | -4.07% | 0.51x |
| 2 | HYPE/USD | 77.562 | 61.37 | -0.18% | 0.70x |
| 3 | ANTS/USD | 75.177 | 0.3249 | -0.46% | 1.01x |
| 4 | XBT/USD | 74.881 | 48637.7 | +0.12% | 1.14x |
| 5 | SOL/USD | 66.727 | 60.75 | -0.15% | 0.47x |
| 6 | LTC/USD | 62.603 | 35.39 | -0.23% | 0.94x |
| 7 | ETH/USD | 61.751 | 1443.57 | -0.11% | 2.01x |
| 8 | XRP/USD | 60.271 | 0.79558 | -0.13% | 0.87x |
| 9 | XMR/USD | 60.133 | 352.07 | -0.01% | 0.58x |
| 10 | LINK/USD | 56.146 | 7.29843 | -0.27% | 4.61x |
| 11 | XLM/USD | 47.705 | 0.121869 | +0.09% | 0.88x |
| 12 | XAUT/USD | 35.126 | 3751.9 | -0.10% | 52.82x |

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

- Persisted scans: 3542; predictions: 33232; observations: 2146713.
- Matured sampled outcomes across 1/6/24/48h: 93512; gap abstentions: 35965. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 634 (sampled only; not a success-rate estimate).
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

**Writer:** 48298696050 · **Generation:** 3542 · **Legacy run:** 48298696050
**Main quote time:** 2026-12-09T12:14:00.913612+00:00 · **Legacy report time:** 2026-12-09T12:14:31.348602+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 48637.7 | 76.88 | +0.12% | 1.14x | STRONG 73/100 | HIGH 62/100 | Watch |
| 2 | HYPE/USD | 61.37 | 73.67 | -0.18% | 0.70x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 3 | ANTS/USD | 0.3249 | 72.94 | -0.46% | 1.01x | MODERATE 46/100 | VERY_HIGH 73/100 | Watch |
| 4 | ETH/USD | 1443.57 | 71.28 | -0.11% | 2.01x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 5 | LINK/USD | 7.29843 | 69.82 | -0.27% | 4.61x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 6 | LTC/USD | 35.39 | 60.91 | -0.23% | 0.94x | WEAK 35/100 | HIGH 68/100 | Watch |
| 7 | SOL/USD | 60.75 | 60.70 | -0.15% | 0.47x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 8 | XRP/USD | 0.79558 | 58.33 | -0.13% | 0.87x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 9 | TRUST/USD | 0.0778 | 56.59 | -4.07% | 0.51x | WEAK 23/100 | EXTREME 92/100 | Do nothing |
| 10 | XMR/USD | 352.07 | 55.86 | -0.01% | 0.58x | WEAK 28/100 | VERY_HIGH 82/100 | Do nothing |
| 11 | XAUT/USD | 3751.9 | 49.62 | -0.10% | 52.82x | MODERATE 55/100 | VERY_HIGH 73/100 | Watch |
| 12 | XLM/USD | 0.121869 | 46.95 | +0.09% | 0.88x | WEAK 43/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 48665.2 | 87.68 | +0.12% | 1.14x | 138324 | STRONG 79/100 | HIGH 62/100 | Watch |

**Same-run overlap:** XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
