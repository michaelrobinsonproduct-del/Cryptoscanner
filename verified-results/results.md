# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T05:18:02.158274+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50979125680
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1c88be85bb4c69ffdaac738db092b93f65f059ee (atomic ledger/results publication)
**Ledger generation:** 4974 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.08221 | 64.854 | 52.234 | +2.43% | +0.60% | 1.96x | 1.2 | 2026-12-22T05:17:54.573419+00:00 | Not calibrated | STRONG 77/100 | HIGH 60/100 | Watch | WATCH |
| 2 | LTC/USD | 41.91 | 58.102 | 55.294 | +0.60% | +0.22% | 1.17x | 2.4 | 2026-12-22T05:17:54.573419+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 3 | XBT/USD | 45514.5 | 57.648 | 63.027 | +1.15% | +0.06% | 0.43x | 0.0 | 2026-12-22T05:17:54.573419+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | PEARL/USD | 1.4446 | 57.379 | 45.961 | +1.80% | +1.40% | 1.44x | 3.5 | 2026-12-22T05:17:54.573419+00:00 | Not calibrated | STRONG 74/100 | HIGH 60/100 | Watch | WATCH |
| 5 | ONDO/USD | 0.15227 | 57.370 | 71.497 | +3.11% | -1.33% | 0.25x | 10.5 | 2026-12-22T05:17:54.573419+00:00 | Not calibrated | WEAK 29/100 | EXTREME 86/100 | Do nothing | WATCH |
| 6 | ETH/USD | 1489.61 | 55.641 | 56.776 | +0.26% | +0.09% | 0.84x | 0.1 | 2026-12-22T05:17:54.573419+00:00 | Not calibrated | MODERATE 48/100 | HIGH 62/100 | Watch | WATCH |
| 7 | GRASS/USD | 0.3176 | 52.906 | 63.964 | +8.21% | -0.40% | 0.10x | 25.3 | 2026-12-22T05:17:54.573419+00:00 | Not calibrated | WEAK 21/100 | EXTREME 100/100 | Do nothing | WATCH |
| 8 | XLM/USD | 0.111984 | 42.190 | 50.117 | +0.53% | -0.06% | 0.23x | 2.7 | 2026-12-22T05:17:54.573419+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | XDG/USD | 0.0478509 | 39.263 | 42.551 | +0.33% | -0.05% | 0.70x | 0.5 | 2026-12-22T05:17:54.573419+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | INJ/USD | 4.982 | 31.680 | 43.476 | +1.57% | -0.42% | 0.03x | 6.0 | 2026-12-22T05:17:54.573419+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 11 | CAP/USD | 0.095807 | 27.346 | 33.337 | +0.31% | -0.08% | 0.44x | 0.7 | 2026-12-22T05:17:54.573419+00:00 | Not calibrated | WEAK 19/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ONDO/USD | 71.497 | 0.15227 | -1.33% | 0.25x |
| 2 | GRASS/USD | 63.964 | 0.3176 | -0.40% | 0.10x |
| 3 | XBT/USD | 63.027 | 45514.5 | +0.06% | 0.43x |
| 4 | ETH/USD | 56.776 | 1489.61 | +0.09% | 0.84x |
| 5 | LTC/USD | 55.294 | 41.91 | +0.22% | 1.17x |
| 6 | CC/USD | 52.234 | 0.08221 | +0.60% | 1.96x |
| 7 | XLM/USD | 50.117 | 0.111984 | -0.06% | 0.23x |
| 8 | PEARL/USD | 45.961 | 1.4446 | +1.40% | 1.44x |
| 9 | INJ/USD | 43.476 | 4.982 | -0.42% | 0.03x |
| 10 | XDG/USD | 42.551 | 0.0478509 | -0.05% | 0.70x |
| 11 | CAP/USD | 33.337 | 0.095807 | -0.08% | 0.44x |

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

- Persisted scans: 4974; predictions: 48395; observations: 3005411.
- Matured sampled outcomes across 1/6/24/48h: 142050; gap abstentions: 48626. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 995 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50979125680 · **Generation:** 4974 · **Legacy run:** 50979125680
**Main quote time:** 2026-12-22T05:18:02.158274+00:00 · **Legacy report time:** 2026-12-22T05:18:51.811769+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.08221 | 64.85 | +0.60% | 1.96x | STRONG 87/100 | HIGH 60/100 | Consider small entry |
| 2 | LTC/USD ⭐ | 41.91 | 58.10 | +0.22% | 1.17x | STRONG 74/100 | HIGH 62/100 | Watch |
| 3 | XBT/USD | 45514.5 | 57.65 | +0.06% | 0.43x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 4 | PEARL/USD ⭐ | 1.4446 | 57.38 | +1.40% | 1.44x | STRONG 84/100 | HIGH 60/100 | Watch |
| 5 | ONDO/USD | 0.15227 | 57.37 | -1.33% | 0.25x | WEAK 29/100 | EXTREME 86/100 | Do nothing |
| 6 | ETH/USD | 1489.61 | 55.64 | +0.09% | 0.84x | MODERATE 48/100 | HIGH 62/100 | Watch |
| 7 | GRASS/USD | 0.3176 | 52.91 | -0.40% | 0.10x | WEAK 21/100 | EXTREME 100/100 | Do nothing |
| 8 | XLM/USD | 0.111984 | 42.19 | -0.06% | 0.23x | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | XDG/USD | 0.0478509 | 39.26 | -0.05% | 0.70x | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | INJ/USD | 4.982 | 31.68 | -0.42% | 0.03x | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing |
| 11 | CAP/USD | 0.095807 | 27.35 | -0.08% | 0.44x | WEAK 19/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.08231 | 74.38 | +0.60% | 1.96x | 4735 | STRONG 92/100 | HIGH 60/100 | Consider small entry |
| 2 | PEARL/USD ⭐ | 1.4446 | 66.22 | +1.40% | 1.44x | 4985 | STRONG 88/100 | HIGH 60/100 | Watch |
| 3 | LTC/USD ⭐ | 41.91 | 54.13 | +0.22% | 1.17x | 12443 | STRONG 72/100 | HIGH 62/100 | Watch |

**Same-run overlap:** CC/USD, LTC/USD, PEARL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
