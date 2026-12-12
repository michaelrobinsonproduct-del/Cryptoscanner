# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T03:01:58.519860+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48921986616
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e476c5a7295d457e12f6a91d7075aed9c9b89b0c (atomic ledger/results publication)
**Ledger generation:** 3859 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PONS/USD | 0.1318 | 63.868 | 68.730 | +10.29% | -0.08% | 0.55x | 15.2 | 2026-12-12T03:01:50.169857+00:00 | Not calibrated | WEAK 32/100 | EXTREME 94/100 | Do nothing | WATCH |
| 2 | ZEC/USD | 725.32 | 60.822 | 59.462 | +1.17% | +0.63% | 0.82x | 7.4 | 2026-12-12T03:01:50.169857+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 3 | ENA/USD | 0.0988 | 58.331 | 54.858 | +2.60% | +0.71% | 0.99x | 10.1 | 2026-12-12T03:01:50.169857+00:00 | Not calibrated | MODERATE 54/100 | HIGH 68/100 | Watch | WATCH |
| 4 | XBT/USD | 47384.3 | 56.171 | 61.725 | +0.96% | -0.18% | 0.53x | 0.0 | 2026-12-12T03:01:50.169857+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 5 | SOL/USD | 57.54 | 55.729 | 57.186 | +0.44% | -0.12% | 0.92x | 1.7 | 2026-12-12T03:01:50.169857+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 6 | HBAR/USD | 0.04699 | 55.518 | 39.771 | +0.77% | +0.15% | 3.04x | 2.1 | 2026-12-12T03:01:50.169857+00:00 | Not calibrated | STRONG 73/100 | HIGH 60/100 | Watch | WATCH |
| 7 | SUI/USD | 0.5801 | 53.831 | 57.655 | +0.50% | +0.14% | 0.55x | 1.7 | 2026-12-12T03:01:50.169857+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | ETH/USD | 1454.69 | 51.991 | 57.811 | +0.41% | -0.20% | 0.52x | 0.1 | 2026-12-12T03:01:50.169857+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | XRP/USD | 0.77817 | 51.895 | 58.625 | +0.53% | +0.00% | 0.33x | 0.1 | 2026-12-12T03:01:50.169857+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0476142 | 51.454 | 53.278 | +0.71% | +0.02% | 0.81x | 0.1 | 2026-12-12T03:01:50.169857+00:00 | Not calibrated | MODERATE 46/100 | HIGH 62/100 | Watch | WATCH |
| 11 | AVAX/USD | 5.741 | 42.451 | 40.124 | +1.07% | +0.05% | 1.21x | 7.0 | 2026-12-12T03:01:50.169857+00:00 | Not calibrated | MODERATE 46/100 | HIGH 67/100 | Watch | WATCH |
| 12 | ICP/USD | 1.517 | 38.869 | 30.912 | +0.33% | +0.26% | 1.66x | 13.2 | 2026-12-12T03:01:50.169857+00:00 | Not calibrated | MODERATE 59/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PONS/USD | 68.730 | 0.1318 | -0.08% | 0.55x |
| 2 | XBT/USD | 61.725 | 47384.3 | -0.18% | 0.53x |
| 3 | ZEC/USD | 59.462 | 725.32 | +0.63% | 0.82x |
| 4 | XRP/USD | 58.625 | 0.77817 | +0.00% | 0.33x |
| 5 | ETH/USD | 57.811 | 1454.69 | -0.20% | 0.52x |
| 6 | SUI/USD | 57.655 | 0.5801 | +0.14% | 0.55x |
| 7 | SOL/USD | 57.186 | 57.54 | -0.12% | 0.92x |
| 8 | ENA/USD | 54.858 | 0.0988 | +0.71% | 0.99x |
| 9 | XDG/USD | 53.278 | 0.0476142 | +0.02% | 0.81x |
| 10 | AVAX/USD | 40.124 | 5.741 | +0.05% | 1.21x |
| 11 | HBAR/USD | 39.771 | 0.04699 | +0.15% | 3.04x |
| 12 | ICP/USD | 30.912 | 1.517 | +0.26% | 1.66x |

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

- Persisted scans: 3859; predictions: 36545; observations: 2335544.
- Matured sampled outcomes across 1/6/24/48h: 105302; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 766 (sampled only; not a success-rate estimate).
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

**Writer:** 48921986616 · **Generation:** 3859 · **Legacy run:** 48921986616
**Main quote time:** 2026-12-12T03:01:58.519860+00:00 · **Legacy report time:** 2026-12-12T03:02:47.122885+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PONS/USD | 0.1318 | 63.87 | -0.08% | 0.55x | WEAK 32/100 | EXTREME 94/100 | Do nothing |
| 2 | ZEC/USD | 725.32 | 60.82 | +0.63% | 0.82x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 3 | ENA/USD | 0.0988 | 58.33 | +0.71% | 0.99x | MODERATE 54/100 | HIGH 68/100 | Watch |
| 4 | XBT/USD | 47384.3 | 56.17 | -0.18% | 0.53x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 5 | SOL/USD | 57.54 | 55.73 | -0.12% | 0.92x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 6 | HBAR/USD | 0.04699 | 55.52 | +0.15% | 3.04x | STRONG 73/100 | HIGH 60/100 | Watch |
| 7 | SUI/USD | 0.5801 | 53.83 | +0.14% | 0.55x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 8 | ETH/USD | 1454.69 | 51.99 | -0.20% | 0.52x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | XRP/USD | 0.77817 | 51.89 | +0.00% | 0.33x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 10 | XDG/USD | 0.0476142 | 51.45 | +0.02% | 0.81x | MODERATE 46/100 | HIGH 62/100 | Watch |
| 11 | AVAX/USD | 5.741 | 42.45 | +0.05% | 1.21x | MODERATE 46/100 | HIGH 67/100 | Watch |
| 12 | ICP/USD | 1.517 | 38.87 | +0.26% | 1.66x | MODERATE 59/100 | HIGH 66/100 | Watch |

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
