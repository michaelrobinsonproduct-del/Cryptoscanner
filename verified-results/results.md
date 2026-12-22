# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T04:57:10.493973+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50976136792
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** cdc66f8ae17a51e11a67cd238956008e0336dde7 (atomic ledger/results publication)
**Ledger generation:** 4972 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ONDO/USD | 0.15408 | 90.749 | 80.466 | +4.33% | -0.94% | 3.28x | 9.7 | 2026-12-22T04:57:03.153121+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XBT/USD | 45556.3 | 68.192 | 63.677 | +1.24% | +0.04% | 1.43x | 0.0 | 2026-12-22T04:57:03.153121+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ZEC/USD | 613.84 | 65.700 | 58.328 | +0.76% | +0.16% | 1.66x | 3.9 | 2026-12-22T04:57:03.153121+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |
| 4 | GRASS/USD | 0.3221 | 65.297 | 70.292 | +9.74% | +0.44% | 0.28x | 12.4 | 2026-12-22T04:57:03.153121+00:00 | Not calibrated | MODERATE 58/100 | EXTREME 88/100 | Do nothing | WATCH |
| 5 | ETH/USD | 1489.79 | 65.266 | 56.860 | +0.27% | -0.00% | 1.84x | 0.1 | 2026-12-22T04:57:03.153121+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 6 | LTC/USD | 41.84 | 62.257 | 54.255 | +0.43% | +0.05% | 1.78x | 2.4 | 2026-12-22T04:57:03.153121+00:00 | Not calibrated | MODERATE 66/100 | HIGH 55/100 | Watch | WATCH |
| 7 | XLM/USD | 0.1122 | 42.780 | 50.795 | +0.72% | +0.12% | 0.14x | 4.8 | 2026-12-22T04:57:03.153121+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | XDG/USD | 0.0479468 | 39.919 | 43.276 | +0.53% | +0.19% | 0.57x | 2.0 | 2026-12-22T04:57:03.153121+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | PEARL/USD | 1.4255 | 39.368 | 33.943 | +0.45% | +0.78% | 1.15x | 8.4 | 2026-12-22T04:57:03.153121+00:00 | Not calibrated | MODERATE 55/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ONDO/USD | 80.466 | 0.15408 | -0.94% | 3.28x |
| 2 | GRASS/USD | 70.292 | 0.3221 | +0.44% | 0.28x |
| 3 | XBT/USD | 63.677 | 45556.3 | +0.04% | 1.43x |
| 4 | ZEC/USD | 58.328 | 613.84 | +0.16% | 1.66x |
| 5 | ETH/USD | 56.860 | 1489.79 | -0.00% | 1.84x |
| 6 | LTC/USD | 54.255 | 41.84 | +0.05% | 1.78x |
| 7 | XLM/USD | 50.795 | 0.1122 | +0.12% | 0.14x |
| 8 | XDG/USD | 43.276 | 0.0479468 | +0.19% | 0.57x |
| 9 | PEARL/USD | 33.943 | 1.4255 | +0.78% | 1.15x |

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

- Persisted scans: 4972; predictions: 48374; observations: 3004203.
- Matured sampled outcomes across 1/6/24/48h: 142004; gap abstentions: 48614. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 995 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 15; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50976136792 · **Generation:** 4972 · **Legacy run:** 50976136792
**Main quote time:** 2026-12-22T04:57:10.493973+00:00 · **Legacy report time:** 2026-12-22T04:57:45.235188+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ONDO/USD | 0.15408 | 90.75 | -0.94% | 3.28x | STRONG 75/100 | HIGH 61/100 | Watch |
| 2 | XBT/USD | 45556.3 | 68.19 | +0.04% | 1.43x | MODERATE 69/100 | HIGH 55/100 | Watch |
| 3 | ZEC/USD ⭐ | 613.84 | 65.70 | +0.16% | 1.66x | STRONG 78/100 | HIGH 55/100 | Watch |
| 4 | GRASS/USD | 0.3221 | 65.30 | +0.44% | 0.28x | MODERATE 58/100 | EXTREME 88/100 | Do nothing |
| 5 | ETH/USD | 1489.79 | 65.27 | -0.00% | 1.84x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 6 | LTC/USD | 41.84 | 62.26 | +0.05% | 1.78x | MODERATE 66/100 | HIGH 55/100 | Watch |
| 7 | XLM/USD | 0.1122 | 42.78 | +0.12% | 0.14x | WEAK 41/100 | VERY_HIGH 70/100 | Watch |
| 8 | XDG/USD | 0.0479468 | 39.92 | +0.19% | 0.57x | WEAK 40/100 | VERY_HIGH 70/100 | Watch |
| 9 | PEARL/USD | 1.4255 | 39.37 | +0.78% | 1.15x | MODERATE 55/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | INJ/USD | 5.014 | 60.65 | +0.22% | 7.84x | 3212 | STRONG 85/100 | HIGH 60/100 | Watch |
| 2 | ZEC/USD ⭐ | 613.24 | 54.49 | +0.16% | 1.66x | 23486 | STRONG 72/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ZEC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
