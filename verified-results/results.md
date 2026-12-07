# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T12:58:32.886646+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47824901190
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 66f8cba3d841ccab4d3576348cdcb5591b3288d2 (atomic ledger/results publication)
**Ledger generation:** 3391 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 315.2 | 102.528 | 90.378 | +5.69% | -0.57% | 4.60x | 8.9 | 2026-12-07T12:58:26.071615+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ETH/USD | 1460.72 | 82.040 | 69.654 | +2.10% | -0.20% | 2.34x | 0.1 | 2026-12-07T12:58:26.071615+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XBT/USD | 46769.8 | 74.113 | 60.784 | +0.83% | -0.33% | 2.77x | 0.0 | 2026-12-07T12:58:26.071615+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 4 | TRX/USD | 0.265634 | 73.307 | 58.824 | +0.69% | -0.10% | 2.80x | 1.4 | 2026-12-07T12:58:26.071615+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XRP/USD | 0.78722 | 73.097 | 70.954 | +2.34% | -0.74% | 1.58x | 0.9 | 2026-12-07T12:58:26.071615+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 6 | PEPE/USD | 3.628e-06 | 70.581 | 77.359 | +3.39% | -0.79% | 0.72x | 2.8 | 2026-12-07T12:58:26.071615+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | XLM/USD | 0.121843 | 69.689 | 59.515 | +1.83% | -0.58% | 2.31x | 8.7 | 2026-12-07T12:58:26.071615+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 8 | ADA/USD | 0.129618 | 68.008 | 56.252 | +0.56% | -0.65% | 3.22x | 5.4 | 2026-12-07T12:58:26.071615+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0491565 | 67.479 | 54.839 | +0.32% | -0.47% | 6.92x | 4.9 | 2026-12-07T12:58:26.071615+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 10 | SOL/USD | 61.37 | 58.846 | 56.704 | +0.36% | -0.50% | 1.46x | 1.6 | 2026-12-07T12:58:26.071615+00:00 | Not calibrated | MODERATE 49/100 | HIGH 61/100 | Watch | WATCH |
| 11 | A/USD | 0.05499 | 57.431 | 57.621 | +5.77% | -0.70% | 1.33x | 27.4 | 2026-12-07T12:58:26.071615+00:00 | Not calibrated | WEAK 39/100 | EXTREME 85/100 | Do nothing | WATCH |
| 12 | VVV/USD | 23.795 | 52.973 | 54.304 | +1.40% | -0.83% | 1.28x | 8.0 | 2026-12-07T12:58:26.071615+00:00 | Not calibrated | WEAK 36/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 90.378 | 315.2 | -0.57% | 4.60x |
| 2 | PEPE/USD | 77.359 | 3.628e-06 | -0.79% | 0.72x |
| 3 | XRP/USD | 70.954 | 0.78722 | -0.74% | 1.58x |
| 4 | ETH/USD | 69.654 | 1460.72 | -0.20% | 2.34x |
| 5 | XBT/USD | 60.784 | 46769.8 | -0.33% | 2.77x |
| 6 | XLM/USD | 59.515 | 0.121843 | -0.58% | 2.31x |
| 7 | TRX/USD | 58.824 | 0.265634 | -0.10% | 2.80x |
| 8 | A/USD | 57.621 | 0.05499 | -0.70% | 1.33x |
| 9 | SOL/USD | 56.704 | 61.37 | -0.50% | 1.46x |
| 10 | ADA/USD | 56.252 | 0.129618 | -0.65% | 3.22x |
| 11 | XDG/USD | 54.839 | 0.0491565 | -0.47% | 6.92x |
| 12 | VVV/USD | 54.304 | 23.795 | -0.83% | 1.28x |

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

- Persisted scans: 3391; predictions: 31616; observations: 2056792.
- Matured sampled outcomes across 1/6/24/48h: 89885; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 615 (sampled only; not a success-rate estimate).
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

**Writer:** 47824901190 · **Generation:** 3391 · **Legacy run:** 47824901190
**Main quote time:** 2026-12-07T12:58:32.886646+00:00 · **Legacy report time:** 2026-12-07T12:59:14.785768+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 315.2 | 102.53 | -0.57% | 4.60x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | ETH/USD | 1460.72 | 82.04 | -0.20% | 2.34x | STRONG 71/100 | HIGH 61/100 | Watch |
| 3 | XBT/USD | 46769.8 | 74.11 | -0.33% | 2.77x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 4 | TRX/USD | 0.265634 | 73.31 | -0.10% | 2.80x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 5 | XRP/USD | 0.78722 | 73.10 | -0.74% | 1.58x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 6 | PEPE/USD | 3.628e-06 | 70.58 | -0.79% | 0.72x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 7 | XLM/USD | 0.121843 | 69.69 | -0.58% | 2.31x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 8 | ADA/USD | 0.129618 | 68.01 | -0.65% | 3.22x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 9 | XDG/USD | 0.0491565 | 67.48 | -0.47% | 6.92x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 10 | SOL/USD | 61.37 | 58.85 | -0.50% | 1.46x | MODERATE 49/100 | HIGH 61/100 | Watch |
| 11 | A/USD | 0.05499 | 57.43 | -0.70% | 1.33x | WEAK 39/100 | EXTREME 85/100 | Do nothing |
| 12 | VVV/USD | 23.795 | 52.97 | -0.83% | 1.28x | WEAK 36/100 | HIGH 61/100 | Watch |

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
