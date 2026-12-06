# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T03:45:47.900909+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47604375045
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** b9031baf1c3ea0db5f2dde52f7b60f8d6318a952 (atomic ledger/results publication)
**Ledger generation:** 3195 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1398.36 | 96.174 | 91.183 | +5.31% | -0.20% | 1.60x | 1.9 | 2026-12-06T03:45:39.987463+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 2 | SOL/USD | 59.34 | 86.829 | 88.693 | +4.93% | -0.13% | 0.88x | 1.7 | 2026-12-06T03:45:39.987463+00:00 | Not calibrated | MODERATE 48/100 | HIGH 68/100 | Watch | WATCH |
| 3 | HYPE/USD | 61.26 | 83.606 | 82.708 | +4.31% | -0.24% | 1.21x | 4.9 | 2026-12-06T03:45:39.987463+00:00 | Not calibrated | MODERATE 52/100 | HIGH 68/100 | Watch | WATCH |
| 4 | UNI/USD | 3.8292 | 81.054 | 68.949 | +2.25% | -0.58% | 2.52x | 3.7 | 2026-12-06T03:45:39.987463+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XBT/USD | 44264.5 | 79.944 | 74.634 | +2.87% | -0.34% | 1.70x | 1.0 | 2026-12-06T03:45:39.987463+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 6 | BNB/USD | 440.74 | 77.055 | 76.155 | +3.76% | -0.39% | 1.28x | 4.1 | 2026-12-06T03:45:39.987463+00:00 | Not calibrated | MODERATE 49/100 | HIGH 61/100 | Watch | WATCH |
| 7 | XDG/USD | 0.0455341 | 76.895 | 70.767 | +2.35% | -0.46% | 1.84x | 1.3 | 2026-12-06T03:45:39.987463+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 8 | XRP/USD | 0.7445 | 74.510 | 61.510 | +1.01% | -0.40% | 2.57x | 1.1 | 2026-12-06T03:45:39.987463+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 9 | LTC/USD | 33.1 | 72.191 | 72.161 | +2.67% | -0.27% | 1.14x | 3.0 | 2026-12-06T03:45:39.987463+00:00 | Not calibrated | MODERATE 46/100 | HIGH 68/100 | Watch | WATCH |
| 10 | LINK/USD | 7.45866 | 69.554 | 69.012 | +2.58% | -0.12% | 1.11x | 8.1 | 2026-12-06T03:45:39.987463+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |
| 11 | XMR/USD | 256.64 | 68.781 | 79.592 | +3.68% | -0.60% | 0.22x | 2.3 | 2026-12-06T03:45:39.987463+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | SUI/USD | 0.5678 | 68.213 | 61.725 | +1.21% | -0.51% | 1.90x | 3.5 | 2026-12-06T03:45:39.987463+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 91.183 | 1398.36 | -0.20% | 1.60x |
| 2 | SOL/USD | 88.693 | 59.34 | -0.13% | 0.88x |
| 3 | HYPE/USD | 82.708 | 61.26 | -0.24% | 1.21x |
| 4 | XMR/USD | 79.592 | 256.64 | -0.60% | 0.22x |
| 5 | BNB/USD | 76.155 | 440.74 | -0.39% | 1.28x |
| 6 | XBT/USD | 74.634 | 44264.5 | -0.34% | 1.70x |
| 7 | LTC/USD | 72.161 | 33.1 | -0.27% | 1.14x |
| 8 | XDG/USD | 70.767 | 0.0455341 | -0.46% | 1.84x |
| 9 | LINK/USD | 69.012 | 7.45866 | -0.12% | 1.11x |
| 10 | UNI/USD | 68.949 | 3.8292 | -0.58% | 2.52x |
| 11 | SUI/USD | 61.725 | 0.5678 | -0.51% | 1.90x |
| 12 | XRP/USD | 61.510 | 0.7445 | -0.40% | 2.57x |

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

- Persisted scans: 3195; predictions: 29301; observations: 1937711.
- Matured sampled outcomes across 1/6/24/48h: 81910; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 472 (sampled only; not a success-rate estimate).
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

**Writer:** 47604375045 · **Generation:** 3195 · **Legacy run:** 47604375045
**Main quote time:** 2026-12-06T03:45:47.900909+00:00 · **Legacy report time:** 2026-12-06T03:46:17.525284+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD | 1398.36 | 96.17 | -0.20% | 1.60x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 2 | SOL/USD | 59.34 | 86.83 | -0.13% | 0.88x | MODERATE 48/100 | HIGH 68/100 | Watch |
| 3 | HYPE/USD | 61.26 | 83.61 | -0.24% | 1.21x | MODERATE 52/100 | HIGH 68/100 | Watch |
| 4 | UNI/USD | 3.8292 | 81.05 | -0.58% | 2.52x | STRONG 71/100 | HIGH 61/100 | Watch |
| 5 | XBT/USD | 44264.5 | 79.94 | -0.34% | 1.70x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 6 | BNB/USD | 440.74 | 77.06 | -0.39% | 1.28x | MODERATE 49/100 | HIGH 61/100 | Watch |
| 7 | XDG/USD | 0.0455341 | 76.90 | -0.46% | 1.84x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 8 | XRP/USD | 0.7445 | 74.51 | -0.40% | 2.57x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 9 | LTC/USD | 33.1 | 72.19 | -0.27% | 1.14x | MODERATE 46/100 | HIGH 68/100 | Watch |
| 10 | LINK/USD | 7.45866 | 69.55 | -0.12% | 1.11x | MODERATE 45/100 | HIGH 68/100 | Watch |
| 11 | XMR/USD | 256.64 | 68.78 | -0.60% | 0.22x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 12 | SUI/USD | 0.5678 | 68.21 | -0.51% | 1.90x | MODERATE 54/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DRV/USD | 0.34783 | 80.86 | +0.90% | 1.79x | 7545 | STRONG 80/100 | HIGH 61/100 | Consider small entry |
| 2 | PEAQ/USD | 0.01987 | 80.49 | +0.66% | 32.63x | 5211 | STRONG 90/100 | VERY_HIGH 73/100 | Watch |
| 3 | TRAC/USD | 0.201 | 79.95 | +2.02% | 1.85x | 3026 | STRONG 70/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
