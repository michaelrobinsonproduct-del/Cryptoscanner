# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T13:56:30.765574+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48981842008
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b24984f61c868440082bef53369ea3135c6f19b6 (atomic ledger/results publication)
**Ledger generation:** 3906 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1466.71 | 78.292 | 63.619 | +1.24% | -0.07% | 4.23x | 0.1 | 2026-12-12T13:56:22.928211+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 2 | HYPE/USD | 60.15 | 71.901 | 57.316 | +0.57% | -0.08% | 12.62x | 3.3 | 2026-12-12T13:56:22.928211+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XBT/USD | 47785.2 | 68.603 | 67.705 | +1.82% | -0.08% | 1.13x | 0.0 | 2026-12-12T13:56:22.928211+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 4 | FLR/USD | 0.00425 | 68.509 | 66.538 | +5.91% | +0.14% | 1.13x | 11.8 | 2026-12-12T13:56:22.928211+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 5 | PONS/USD | 0.133 | 67.579 | 72.491 | +11.30% | -0.08% | 0.55x | 7.5 | 2026-12-12T13:56:22.928211+00:00 | Not calibrated | WEAK 39/100 | EXTREME 88/100 | Do nothing | WATCH |
| 6 | DGAI/USD | 0.79825 | 66.308 | 60.357 | +3.94% | +0.83% | 1.18x | 22.7 | 2026-12-12T13:56:22.928211+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 7 | AVAX/USD | 5.791 | 65.475 | 52.815 | +1.95% | -0.28% | 2.40x | 3.5 | 2026-12-12T13:56:22.928211+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 8 | ZEC/USD | 739.75 | 64.767 | 74.769 | +3.18% | -0.49% | 0.24x | 5.0 | 2026-12-12T13:56:22.928211+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | SOL/USD | 57.93 | 60.452 | 61.957 | +1.12% | -0.09% | 0.89x | 1.7 | 2026-12-12T13:56:22.928211+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 10 | XRP/USD | 0.78311 | 60.020 | 62.646 | +1.17% | -0.12% | 0.80x | 1.0 | 2026-12-12T13:56:22.928211+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0477714 | 59.647 | 45.633 | +1.04% | -0.14% | 2.47x | 0.7 | 2026-12-12T13:56:22.928211+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 12 | TRX/USD | 0.271225 | 52.710 | 48.928 | +1.33% | -0.02% | 1.39x | 0.7 | 2026-12-12T13:56:22.928211+00:00 | Not calibrated | MODERATE 46/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 74.769 | 739.75 | -0.49% | 0.24x |
| 2 | PONS/USD | 72.491 | 0.133 | -0.08% | 0.55x |
| 3 | XBT/USD | 67.705 | 47785.2 | -0.08% | 1.13x |
| 4 | FLR/USD | 66.538 | 0.00425 | +0.14% | 1.13x |
| 5 | ETH/USD | 63.619 | 1466.71 | -0.07% | 4.23x |
| 6 | XRP/USD | 62.646 | 0.78311 | -0.12% | 0.80x |
| 7 | SOL/USD | 61.957 | 57.93 | -0.09% | 0.89x |
| 8 | DGAI/USD | 60.357 | 0.79825 | +0.83% | 1.18x |
| 9 | HYPE/USD | 57.316 | 60.15 | -0.08% | 12.62x |
| 10 | AVAX/USD | 52.815 | 5.791 | -0.28% | 2.40x |
| 11 | TRX/USD | 48.928 | 0.271225 | -0.02% | 1.39x |
| 12 | XDG/USD | 45.633 | 0.0477714 | -0.14% | 2.47x |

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

- Persisted scans: 3906; predictions: 37109; observations: 2363791.
- Matured sampled outcomes across 1/6/24/48h: 107527; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 826 (sampled only; not a success-rate estimate).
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

**Writer:** 48981842008 · **Generation:** 3906 · **Legacy run:** 48981842008
**Main quote time:** 2026-12-12T13:56:30.765574+00:00 · **Legacy report time:** 2026-12-12T13:57:22.700223+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD | 1466.71 | 78.29 | -0.07% | 4.23x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 2 | HYPE/USD | 60.15 | 71.90 | -0.08% | 12.62x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 3 | XBT/USD | 47785.2 | 68.60 | -0.08% | 1.13x | WEAK 44/100 | HIGH 68/100 | Watch |
| 4 | FLR/USD ⭐ | 0.00425 | 68.51 | +0.14% | 1.13x | MODERATE 64/100 | VERY_HIGH 80/100 | Watch |
| 5 | PONS/USD | 0.133 | 67.58 | -0.08% | 0.55x | WEAK 39/100 | EXTREME 88/100 | Do nothing |
| 6 | DGAI/USD ⭐ | 0.79825 | 66.31 | +0.83% | 1.18x | MODERATE 68/100 | VERY_HIGH 74/100 | Watch |
| 7 | AVAX/USD | 5.791 | 65.48 | -0.28% | 2.40x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 8 | ZEC/USD | 739.75 | 64.77 | -0.49% | 0.24x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 9 | SOL/USD | 57.93 | 60.45 | -0.09% | 0.89x | WEAK 35/100 | HIGH 68/100 | Watch |
| 10 | XRP/USD | 0.78311 | 60.02 | -0.12% | 0.80x | WEAK 35/100 | HIGH 68/100 | Watch |
| 11 | XDG/USD | 0.0477714 | 59.65 | -0.14% | 2.47x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 12 | TRX/USD | 0.271225 | 52.71 | -0.02% | 1.39x | MODERATE 46/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD ⭐ | 0.7984 | 81.17 | +0.83% | 1.18x | 37002 | STRONG 81/100 | HIGH 68/100 | Watch |
| 2 | FLR/USD ⭐ | 0.004248 | 62.99 | +0.14% | 1.13x | 1609 | MODERATE 61/100 | VERY_HIGH 80/100 | Watch |

**Same-run overlap:** FLR/USD, DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
