# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T04:45:12.501231+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48230124332
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 72e3c00a9c52b22454db81bb950b24ce7338a69c (atomic ledger/results publication)
**Ledger generation:** 3498 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 596; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | APE/USD | 0.04317 | 67.987 | 60.826 | +7.20% | +1.36% | 1.04x | 34.7 | 2026-12-09T04:45:08.369622+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 2 | XBT/USD | 47469 | 56.687 | 57.583 | +0.37% | +0.28% | 0.77x | 0.0 | 2026-12-09T04:45:08.369622+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 3 | XLM/USD | 0.121748 | 45.054 | 47.650 | +0.39% | +0.52% | 0.48x | 3.5 | 2026-12-09T04:45:08.369622+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | AZTEC/USD | 0.008716 | 44.505 | 38.038 | +1.92% | +0.70% | 1.29x | 12.6 | 2026-12-09T04:45:08.369622+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | XAUT/USD | 3762.1 | 37.135 | 37.537 | +0.84% | +0.06% | 0.93x | 0.3 | 2026-12-09T04:45:08.369622+00:00 | Not calibrated | WEAK 39/100 | HIGH 67/100 | Watch | WATCH |
| 6 | PAXG/USD | 3760.22 | 33.235 | 42.199 | +0.83% | +0.08% | 0.06x | 1.1 | 2026-12-09T04:45:08.369622+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | CAP/USD | 0.084409 | 25.898 | 34.455 | +1.23% | -0.56% | 0.43x | 10.2 | 2026-12-09T04:45:08.369622+00:00 | Not calibrated | WEAK 13/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | APE/USD | 60.826 | 0.04317 | +1.36% | 1.04x |
| 2 | XBT/USD | 57.583 | 47469 | +0.28% | 0.77x |
| 3 | XLM/USD | 47.650 | 0.121748 | +0.52% | 0.48x |
| 4 | PAXG/USD | 42.199 | 3760.22 | +0.08% | 0.06x |
| 5 | AZTEC/USD | 38.038 | 0.008716 | +0.70% | 1.29x |
| 6 | XAUT/USD | 37.537 | 3762.1 | +0.06% | 0.93x |
| 7 | CAP/USD | 34.455 | 0.084409 | -0.56% | 0.43x |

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

- Persisted scans: 3498; predictions: 32784; observations: 2120495.
- Matured sampled outcomes across 1/6/24/48h: 92708; gap abstentions: 35437. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48230124332 · **Generation:** 3498 · **Legacy run:** 48230124332
**Main quote time:** 2026-12-09T04:45:12.501231+00:00 · **Legacy report time:** 2026-12-09T04:45:50.268999+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | APE/USD ⭐ | 0.04317 | 67.99 | +1.36% | 1.04x | MODERATE 69/100 | VERY_HIGH 79/100 | Watch |
| 2 | XBT/USD | 47469 | 56.69 | +0.28% | 0.77x | MODERATE 58/100 | HIGH 62/100 | Watch |
| 3 | XLM/USD | 0.121748 | 45.05 | +0.52% | 0.48x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 4 | AZTEC/USD ⭐ | 0.008716 | 44.51 | +0.70% | 1.29x | MODERATE 62/100 | VERY_HIGH 73/100 | Watch |
| 5 | XAUT/USD | 3762.1 | 37.13 | +0.06% | 0.93x | WEAK 39/100 | HIGH 67/100 | Watch |
| 6 | PAXG/USD | 3760.22 | 33.24 | +0.08% | 0.06x | WEAK 37/100 | VERY_HIGH 70/100 | Watch |
| 7 | CAP/USD | 0.084409 | 25.90 | -0.56% | 0.43x | WEAK 13/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | APE/USD ⭐ | 0.04307 | 76.13 | +1.36% | 1.04x | 8592 | STRONG 73/100 | VERY_HIGH 79/100 | Watch |
| 2 | AZTEC/USD ⭐ | 0.008716 | 48.86 | +0.70% | 1.29x | 2875 | MODERATE 64/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** APE/USD, AZTEC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
