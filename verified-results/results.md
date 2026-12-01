# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T18:12:20.319992+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46711463699
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** a3db0701f1e576f22e2ce944e61cfe3761b2aa8b (atomic ledger/results publication)
**Ledger generation:** 2620 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 3.2967 | 94.425 | 88.396 | +5.07% | -0.28% | 1.74x | 4.2 | 2026-12-01T18:12:13.450562+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XTEN/USD | 0.1407 | 80.211 | 75.242 | +5.87% | +2.55% | 0.22x | 35.2 | 2026-12-01T18:12:13.450562+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | SUI/USD | 0.6807 | 78.877 | 66.295 | +1.72% | -0.48% | 5.36x | 1.5 | 2026-12-01T18:12:13.450562+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 4 | BILL/USD | 0.004416 | 74.567 | 67.890 | +7.08% | +0.68% | 1.33x | 15.8 | 2026-12-01T18:12:13.450562+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | WLFI/USD | 0.01461 | 73.736 | 71.521 | +11.70% | -0.41% | 1.43x | 20.5 | 2026-12-01T18:12:13.450562+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 6 | ENA/USD | 0.1085 | 72.441 | 72.794 | +4.53% | -0.28% | 1.10x | 18.5 | 2026-12-01T18:12:13.450562+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 7 | XBT/USD | 60384.1 | 70.423 | 64.939 | +1.42% | -0.42% | 1.76x | 0.0 | 2026-12-01T18:12:13.450562+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 8 | SKY/USD | 0.05252 | 67.424 | 69.228 | +5.40% | -0.79% | 1.22x | 9.5 | 2026-12-01T18:12:13.450562+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 9 | ETH/USD | 1680.05 | 59.999 | 61.586 | +1.00% | -0.44% | 1.06x | 0.8 | 2026-12-01T18:12:13.450562+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 10 | AKE/USD | 0.00098125 | 59.583 | 67.959 | +10.20% | -0.48% | 0.40x | 25.4 | 2026-12-01T18:12:13.450562+00:00 | Not calibrated | WEAK 25/100 | EXTREME 93/100 | Do nothing | WATCH |
| 11 | SOL/USD | 73.09 | 58.705 | 60.110 | +0.83% | -0.46% | 1.09x | 1.4 | 2026-12-01T18:12:13.450562+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 12 | BNB/USD | 560.3 | 57.296 | 44.537 | +1.19% | -0.45% | 9.70x | 0.5 | 2026-12-01T18:12:13.450562+00:00 | Not calibrated | MODERATE 59/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 88.396 | 3.2967 | -0.28% | 1.74x |
| 2 | XTEN/USD | 75.242 | 0.1407 | +2.55% | 0.22x |
| 3 | ENA/USD | 72.794 | 0.1085 | -0.28% | 1.10x |
| 4 | WLFI/USD | 71.521 | 0.01461 | -0.41% | 1.43x |
| 5 | SKY/USD | 69.228 | 0.05252 | -0.79% | 1.22x |
| 6 | AKE/USD | 67.959 | 0.00098125 | -0.48% | 0.40x |
| 7 | BILL/USD | 67.890 | 0.004416 | +0.68% | 1.33x |
| 8 | SUI/USD | 66.295 | 0.6807 | -0.48% | 5.36x |
| 9 | XBT/USD | 64.939 | 60384.1 | -0.42% | 1.76x |
| 10 | ETH/USD | 61.586 | 1680.05 | -0.44% | 1.06x |
| 11 | SOL/USD | 60.110 | 73.09 | -0.46% | 1.09x |
| 12 | BNB/USD | 44.537 | 560.3 | -0.45% | 9.70x |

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

- Persisted scans: 2620; predictions: 23636; observations: 1588156.
- Matured sampled outcomes across 1/6/24/48h: 63059; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 213 (sampled only; not a success-rate estimate).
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

**Writer:** 46711463699 · **Generation:** 2620 · **Legacy run:** 46711463699
**Main quote time:** 2026-12-01T18:12:20.319992+00:00 · **Legacy report time:** 2026-12-01T18:13:05.318774+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 3.2967 | 94.42 | -0.28% | 1.74x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 2 | XTEN/USD | 0.1407 | 80.21 | +2.55% | 0.22x | MODERATE 55/100 | VERY_HIGH 82/100 | Watch |
| 3 | SUI/USD | 0.6807 | 78.88 | -0.48% | 5.36x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 4 | BILL/USD | 0.004416 | 74.57 | +0.68% | 1.33x | STRONG 77/100 | VERY_HIGH 73/100 | Watch |
| 5 | WLFI/USD | 0.01461 | 73.74 | -0.41% | 1.43x | MODERATE 47/100 | VERY_HIGH 73/100 | Watch |
| 6 | ENA/USD | 0.1085 | 72.44 | -0.28% | 1.10x | WEAK 41/100 | VERY_HIGH 74/100 | Watch |
| 7 | XBT/USD | 60384.1 | 70.42 | -0.42% | 1.76x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 8 | SKY/USD | 0.05252 | 67.42 | -0.79% | 1.22x | WEAK 44/100 | VERY_HIGH 73/100 | Watch |
| 9 | ETH/USD | 1680.05 | 60.00 | -0.44% | 1.06x | WEAK 40/100 | HIGH 68/100 | Watch |
| 10 | AKE/USD | 0.00098125 | 59.58 | -0.48% | 0.40x | WEAK 25/100 | EXTREME 93/100 | Do nothing |
| 11 | SOL/USD | 73.09 | 58.71 | -0.46% | 1.09x | WEAK 39/100 | HIGH 68/100 | Watch |
| 12 | BNB/USD | 560.3 | 57.30 | -0.45% | 9.70x | MODERATE 59/100 | HIGH 66/100 | Watch |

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
