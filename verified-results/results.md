# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T22:10:54.505054+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48885448733
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 48a4d481d06d81e9a36e8d0ccb1d0d06abade3b1 (atomic ledger/results publication)
**Ledger generation:** 3837 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 600; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 38.88 | 95.573 | 98.714 | +7.91% | -0.08% | 0.72x | 2.6 | 2026-12-11T22:10:48.394559+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | SUI/USD | 0.5744 | 72.120 | 59.285 | +0.74% | -0.43% | 6.12x | 1.7 | 2026-12-11T22:10:48.394559+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XLM/USD | 0.121681 | 69.663 | 79.212 | +3.74% | -0.11% | 0.10x | 0.3 | 2026-12-11T22:10:48.394559+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | SENT/USD | 0.025648 | 68.298 | 73.536 | +10.50% | -0.90% | 0.93x | 5.1 | 2026-12-11T22:10:48.394559+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 5 | PAXG/USD | 3705.87 | 67.135 | 52.208 | +1.57% | -0.01% | 7.07x | 0.4 | 2026-12-11T22:10:48.394559+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 6 | ALGO/USD | 0.0999 | 65.288 | 75.704 | +3.46% | -0.17% | 0.04x | 7.0 | 2026-12-11T22:10:48.394559+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | BCH/USD | 189 | 62.848 | 62.453 | +4.00% | +0.29% | 0.90x | 5.3 | 2026-12-11T22:10:48.394559+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 8 | XAUT/USD | 3708 | 57.237 | 42.278 | +1.39% | -0.01% | 6.48x | 0.3 | 2026-12-11T22:10:48.394559+00:00 | Not calibrated | MODERATE 59/100 | HIGH 66/100 | Watch | WATCH |
| 9 | TAO/USD | 145.0936 | 54.900 | 52.516 | +0.30% | -0.36% | 1.42x | 4.0 | 2026-12-11T22:10:48.394559+00:00 | Not calibrated | MODERATE 47/100 | HIGH 61/100 | Watch | WATCH |
| 10 | AVAX/USD | 5.642 | 52.960 | 41.024 | +1.06% | -0.46% | 2.42x | 1.8 | 2026-12-11T22:10:48.394559+00:00 | Not calibrated | MODERATE 56/100 | HIGH 66/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0470338 | 46.313 | 51.688 | +0.30% | -0.27% | 0.60x | 0.1 | 2026-12-11T22:10:48.394559+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | ADA/USD | 0.12462 | 35.105 | 45.128 | +0.27% | -0.54% | 0.27x | 5.9 | 2026-12-11T22:10:48.394559+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LTC/USD | 98.714 | 38.88 | -0.08% | 0.72x |
| 2 | XLM/USD | 79.212 | 0.121681 | -0.11% | 0.10x |
| 3 | ALGO/USD | 75.704 | 0.0999 | -0.17% | 0.04x |
| 4 | SENT/USD | 73.536 | 0.025648 | -0.90% | 0.93x |
| 5 | BCH/USD | 62.453 | 189 | +0.29% | 0.90x |
| 6 | SUI/USD | 59.285 | 0.5744 | -0.43% | 6.12x |
| 7 | TAO/USD | 52.516 | 145.0936 | -0.36% | 1.42x |
| 8 | PAXG/USD | 52.208 | 3705.87 | -0.01% | 7.07x |
| 9 | XDG/USD | 51.688 | 0.0470338 | -0.27% | 0.60x |
| 10 | ADA/USD | 45.128 | 0.12462 | -0.54% | 0.27x |
| 11 | XAUT/USD | 42.278 | 3708 | -0.01% | 6.48x |
| 12 | AVAX/USD | 41.024 | 5.642 | -0.46% | 2.42x |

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

- Persisted scans: 3837; predictions: 36295; observations: 2322326.
- Matured sampled outcomes across 1/6/24/48h: 104369; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 747 (sampled only; not a success-rate estimate).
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

**Writer:** 48885448733 · **Generation:** 3837 · **Legacy run:** 48885448733
**Main quote time:** 2026-12-11T22:10:54.505054+00:00 · **Legacy report time:** 2026-12-11T22:11:46.901891+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD | 38.88 | 95.57 | -0.08% | 0.72x | MODERATE 53/100 | VERY_HIGH 76/100 | Watch |
| 2 | SUI/USD | 0.5744 | 72.12 | -0.43% | 6.12x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 3 | XLM/USD | 0.121681 | 69.66 | -0.11% | 0.10x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 4 | SENT/USD | 0.025648 | 68.30 | -0.90% | 0.93x | WEAK 39/100 | VERY_HIGH 80/100 | Watch |
| 5 | PAXG/USD | 3705.87 | 67.14 | -0.01% | 7.07x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 6 | ALGO/USD | 0.0999 | 65.29 | -0.17% | 0.04x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 7 | BCH/USD | 189 | 62.85 | +0.29% | 0.90x | MODERATE 61/100 | HIGH 62/100 | Watch |
| 8 | XAUT/USD | 3708 | 57.24 | -0.01% | 6.48x | MODERATE 59/100 | HIGH 66/100 | Watch |
| 9 | TAO/USD | 145.0936 | 54.90 | -0.36% | 1.42x | MODERATE 47/100 | HIGH 61/100 | Watch |
| 10 | AVAX/USD | 5.642 | 52.96 | -0.46% | 2.42x | MODERATE 56/100 | HIGH 66/100 | Watch |
| 11 | XDG/USD | 0.0470338 | 46.31 | -0.27% | 0.60x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | ADA/USD | 0.12462 | 35.10 | -0.54% | 0.27x | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing |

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
