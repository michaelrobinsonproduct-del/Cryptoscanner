# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T11:30:55.597352+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48968418706
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** bdd47d12e1b7b7df59151ac16b00cf9028f99318 (atomic ledger/results publication)
**Ledger generation:** 3895 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 47716.9 | 81.224 | 66.686 | +1.67% | -0.09% | 2.59x | 0.0 | 2026-12-12T11:30:49.426585+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ZEC/USD | 745.24 | 80.999 | 80.753 | +3.95% | +0.05% | 1.00x | 3.8 | 2026-12-12T11:30:49.426585+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 3 | HYPE/USD | 60.16 | 72.684 | 57.435 | +0.59% | +0.05% | 6.49x | 3.3 | 2026-12-12T11:30:49.426585+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 4 | AVAX/USD | 5.822 | 70.835 | 56.436 | +2.50% | -0.12% | 5.92x | 3.4 | 2026-12-12T11:30:49.426585+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 5 | ETH/USD | 1462.87 | 68.492 | 61.764 | +0.97% | -0.10% | 1.72x | 0.1 | 2026-12-12T11:30:49.426585+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XRP/USD | 0.78019 | 67.837 | 60.452 | +0.79% | -0.13% | 1.80x | 0.1 | 2026-12-12T11:30:49.426585+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 7 | SUI/USD | 0.5825 | 67.593 | 53.279 | +0.92% | -0.14% | 2.59x | 1.7 | 2026-12-12T11:30:49.426585+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 8 | SOL/USD | 57.91 | 62.014 | 61.712 | +1.08% | -0.28% | 1.17x | 1.7 | 2026-12-12T11:30:49.426585+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 9 | LTC/USD | 38.77 | 57.758 | 54.411 | +0.28% | +0.08% | 1.30x | 5.2 | 2026-12-12T11:30:49.426585+00:00 | Not calibrated | MODERATE 54/100 | HIGH 55/100 | Watch | WATCH |
| 10 | CAP/USD | 0.128613 | 57.014 | 40.306 | +0.35% | +0.34% | 4.77x | 10.3 | 2026-12-12T11:30:49.426585+00:00 | Not calibrated | STRONG 79/100 | HIGH 61/100 | Watch | WATCH |
| 11 | UNI/USD | 3.8001 | 56.334 | 42.973 | +0.76% | -0.33% | 4.77x | 0.3 | 2026-12-12T11:30:49.426585+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 12 | DGAI/USD | 0.78911 | 52.848 | 51.815 | +2.75% | -0.09% | 1.15x | 23.3 | 2026-12-12T11:30:49.426585+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 80/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 80.753 | 745.24 | +0.05% | 1.00x |
| 2 | XBT/USD | 66.686 | 47716.9 | -0.09% | 2.59x |
| 3 | ETH/USD | 61.764 | 1462.87 | -0.10% | 1.72x |
| 4 | SOL/USD | 61.712 | 57.91 | -0.28% | 1.17x |
| 5 | XRP/USD | 60.452 | 0.78019 | -0.13% | 1.80x |
| 6 | HYPE/USD | 57.435 | 60.16 | +0.05% | 6.49x |
| 7 | AVAX/USD | 56.436 | 5.822 | -0.12% | 5.92x |
| 8 | LTC/USD | 54.411 | 38.77 | +0.08% | 1.30x |
| 9 | SUI/USD | 53.279 | 0.5825 | -0.14% | 2.59x |
| 10 | DGAI/USD | 51.815 | 0.78911 | -0.09% | 1.15x |
| 11 | UNI/USD | 42.973 | 3.8001 | -0.33% | 4.77x |
| 12 | CAP/USD | 40.306 | 0.128613 | +0.34% | 4.77x |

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

- Persisted scans: 3895; predictions: 36977; observations: 2357180.
- Matured sampled outcomes across 1/6/24/48h: 107044; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 809 (sampled only; not a success-rate estimate).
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

**Writer:** 48968418706 · **Generation:** 3895 · **Legacy run:** 48968418706
**Main quote time:** 2026-12-12T11:30:55.597352+00:00 · **Legacy report time:** 2026-12-12T11:31:47.121112+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD | 47716.9 | 81.22 | -0.09% | 2.59x | STRONG 71/100 | HIGH 61/100 | Watch |
| 2 | ZEC/USD | 745.24 | 81.00 | +0.05% | 1.00x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 3 | HYPE/USD | 60.16 | 72.68 | +0.05% | 6.49x | STRONG 81/100 | HIGH 55/100 | Watch |
| 4 | AVAX/USD | 5.822 | 70.84 | -0.12% | 5.92x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 5 | ETH/USD | 1462.87 | 68.49 | -0.10% | 1.72x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 6 | XRP/USD | 0.78019 | 67.84 | -0.13% | 1.80x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 7 | SUI/USD | 0.5825 | 67.59 | -0.14% | 2.59x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 8 | SOL/USD | 57.91 | 62.01 | -0.28% | 1.17x | WEAK 41/100 | HIGH 68/100 | Watch |
| 9 | LTC/USD ⭐ | 38.77 | 57.76 | +0.08% | 1.30x | MODERATE 64/100 | HIGH 55/100 | Watch |
| 10 | CAP/USD | 0.128613 | 57.01 | +0.34% | 4.77x | STRONG 79/100 | HIGH 61/100 | Watch |
| 11 | UNI/USD | 3.8001 | 56.33 | -0.33% | 4.77x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 12 | DGAI/USD | 0.78911 | 52.85 | -0.09% | 1.15x | WEAK 26/100 | VERY_HIGH 80/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 38.76 | 51.36 | +0.08% | 1.30x | 21696 | MODERATE 61/100 | HIGH 55/100 | Watch |

**Same-run overlap:** LTC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
