# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T04:30:41.500842+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52448447466
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b54d819bffafd906ba52719a4fcae15f56b6b902 (atomic ledger/results publication)
**Ledger generation:** 5754 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 179.626 | 72.226 | 60.720 | +1.36% | +0.98% | 1.66x | 7.6 | 2026-12-29T04:30:33.068837+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ALGO/USD | 0.11175 | 72.048 | 72.534 | +4.82% | +0.42% | 0.74x | 8.9 | 2026-12-29T04:30:33.068837+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | LINK/USD | 7.737 | 71.428 | 57.065 | +2.06% | -0.13% | 3.11x | 3.1 | 2026-12-29T04:30:33.068837+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 4 | VVV/USD | 37.787 | 68.166 | 70.649 | +2.92% | +0.39% | 0.56x | 9.5 | 2026-12-29T04:30:33.068837+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | XDG/USD | 0.0476496 | 66.742 | 56.696 | +0.40% | +0.07% | 1.97x | 0.3 | 2026-12-29T04:30:33.068837+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |
| 6 | NEAR/USD | 2.2574 | 66.684 | 69.029 | +2.32% | -0.11% | 0.82x | 4.4 | 2026-12-29T04:30:33.068837+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 7 | HYPE/USD | 69.16 | 60.501 | 56.093 | +0.36% | -0.03% | 1.46x | 2.9 | 2026-12-29T04:30:33.068837+00:00 | Not calibrated | MODERATE 50/100 | HIGH 61/100 | Watch | WATCH |
| 8 | ZEC/USD | 825.56 | 59.506 | 61.217 | +1.04% | -0.30% | 0.98x | 2.2 | 2026-12-29T04:30:33.068837+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 9 | ETH/USD | 1580 | 58.557 | 58.043 | +0.44% | -0.04% | 1.07x | 0.1 | 2026-12-29T04:30:33.068837+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 10 | TRX/USD | 0.285755 | 58.342 | 43.030 | +0.52% | +0.06% | 12.18x | 2.8 | 2026-12-29T04:30:33.068837+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 11 | XBT/USD | 49160 | 56.823 | 57.729 | +0.39% | -0.04% | 0.93x | 0.0 | 2026-12-29T04:30:33.068837+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 12 | AKE/USD | 0.000394 | 54.075 | 61.029 | +5.97% | -0.00% | 0.31x | 24.8 | 2026-12-29T04:30:33.068837+00:00 | Not calibrated | WEAK 22/100 | EXTREME 100/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 72.534 | 0.11175 | +0.42% | 0.74x |
| 2 | VVV/USD | 70.649 | 37.787 | +0.39% | 0.56x |
| 3 | NEAR/USD | 69.029 | 2.2574 | -0.11% | 0.82x |
| 4 | ZEC/USD | 61.217 | 825.56 | -0.30% | 0.98x |
| 5 | AKE/USD | 61.029 | 0.000394 | -0.00% | 0.31x |
| 6 | TAO/USD | 60.720 | 179.626 | +0.98% | 1.66x |
| 7 | ETH/USD | 58.043 | 1580 | -0.04% | 1.07x |
| 8 | XBT/USD | 57.729 | 49160 | -0.04% | 0.93x |
| 9 | LINK/USD | 57.065 | 7.737 | -0.13% | 3.11x |
| 10 | XDG/USD | 56.696 | 0.0476496 | +0.07% | 1.97x |
| 11 | HYPE/USD | 56.093 | 69.16 | -0.03% | 1.46x |
| 12 | TRX/USD | 43.030 | 0.285755 | +0.06% | 12.18x |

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

- Persisted scans: 5754; predictions: 55157; observations: 3474790.
- Matured sampled outcomes across 1/6/24/48h: 168076; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1138 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52448447466 · **Generation:** 5754 · **Legacy run:** 52448447466
**Main quote time:** 2026-12-29T04:30:41.500842+00:00 · **Legacy report time:** 2026-12-29T04:31:11.558783+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 179.626 | 72.23 | +0.98% | 1.66x | STRONG 81/100 | HIGH 55/100 | Consider small entry |
| 2 | ALGO/USD | 0.11175 | 72.05 | +0.42% | 0.74x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 3 | LINK/USD | 7.737 | 71.43 | -0.13% | 3.11x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 4 | VVV/USD | 37.787 | 68.17 | +0.39% | 0.56x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 5 | XDG/USD ⭐ | 0.0476496 | 66.74 | +0.07% | 1.97x | STRONG 78/100 | HIGH 55/100 | Watch |
| 6 | NEAR/USD | 2.2574 | 66.68 | -0.11% | 0.82x | WEAK 38/100 | HIGH 68/100 | Watch |
| 7 | HYPE/USD | 69.16 | 60.50 | -0.03% | 1.46x | MODERATE 50/100 | HIGH 61/100 | Watch |
| 8 | ZEC/USD | 825.56 | 59.51 | -0.30% | 0.98x | WEAK 35/100 | HIGH 68/100 | Watch |
| 9 | ETH/USD | 1580 | 58.56 | -0.04% | 1.07x | WEAK 39/100 | HIGH 68/100 | Watch |
| 10 | TRX/USD | 0.285755 | 58.34 | +0.06% | 12.18x | STRONG 74/100 | HIGH 55/100 | Watch |
| 11 | XBT/USD | 49160 | 56.82 | -0.04% | 0.93x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 12 | AKE/USD | 0.000394 | 54.07 | -0.00% | 0.31x | WEAK 22/100 | EXTREME 100/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD ⭐ | 0.0476897 | 60.33 | +0.07% | 1.97x | 6273 | STRONG 75/100 | HIGH 55/100 | Watch |

**Same-run overlap:** XDG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
