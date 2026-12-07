# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T03:42:57.692410+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47743890265
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 763bb0d2e9f5a3f47e7ec3186a6aca3cccea754a (atomic ledger/results publication)
**Ledger generation:** 3336 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 35.17 | 64.930 | 62.048 | +1.41% | -0.34% | 1.46x | 5.7 | 2026-12-07T03:42:52.013167+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ETH/USD | 1464.61 | 64.056 | 71.557 | +2.37% | -0.36% | 0.43x | 0.1 | 2026-12-07T03:42:52.013167+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | XMR/USD | 306.01 | 62.107 | 67.538 | +2.61% | -0.58% | 0.75x | 11.4 | 2026-12-07T03:42:52.013167+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 4 | NIGHT/USD | 0.04643 | 61.484 | 59.265 | +2.31% | -0.45% | 1.45x | 4.3 | 2026-12-07T03:42:52.013167+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XBT/USD | 46995.2 | 59.883 | 64.186 | +1.31% | -0.10% | 0.62x | 0.0 | 2026-12-07T03:42:52.013167+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | UNI/USD | 4.0872 | 58.394 | 58.065 | +2.07% | +0.22% | 0.92x | 5.1 | 2026-12-07T03:42:52.013167+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 7 | PEPE/USD | 3.524e-06 | 54.797 | 55.155 | +0.43% | -0.42% | 1.18x | 5.7 | 2026-12-07T03:42:52.013167+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 8 | XRP/USD | 0.77643 | 54.654 | 61.193 | +0.94% | -0.10% | 0.39x | 0.8 | 2026-12-07T03:42:52.013167+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | QNT/USD | 122.2 | 53.066 | 61.896 | +1.82% | -0.40% | 0.32x | 5.7 | 2026-12-07T03:42:52.013167+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | SUI/USD | 0.5899 | 52.669 | 57.244 | +0.56% | -0.17% | 0.63x | 3.4 | 2026-12-07T03:42:52.013167+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | LINK/USD | 7.61616 | 50.814 | 59.007 | +0.94% | -0.17% | 0.27x | 5.2 | 2026-12-07T03:42:52.013167+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | XDG/USD | 0.0492548 | 50.327 | 58.664 | +0.52% | -0.50% | 0.42x | 0.0 | 2026-12-07T03:42:52.013167+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 71.557 | 1464.61 | -0.36% | 0.43x |
| 2 | XMR/USD | 67.538 | 306.01 | -0.58% | 0.75x |
| 3 | XBT/USD | 64.186 | 46995.2 | -0.10% | 0.62x |
| 4 | LTC/USD | 62.048 | 35.17 | -0.34% | 1.46x |
| 5 | QNT/USD | 61.896 | 122.2 | -0.40% | 0.32x |
| 6 | XRP/USD | 61.193 | 0.77643 | -0.10% | 0.39x |
| 7 | NIGHT/USD | 59.265 | 0.04643 | -0.45% | 1.45x |
| 8 | LINK/USD | 59.007 | 7.61616 | -0.17% | 0.27x |
| 9 | XDG/USD | 58.664 | 0.0492548 | -0.50% | 0.42x |
| 10 | UNI/USD | 58.065 | 4.0872 | +0.22% | 0.92x |
| 11 | SUI/USD | 57.244 | 0.5899 | -0.17% | 0.63x |
| 12 | PEPE/USD | 55.155 | 3.524e-06 | -0.42% | 1.18x |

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

- Persisted scans: 3336; predictions: 30956; observations: 2023352.
- Matured sampled outcomes across 1/6/24/48h: 87390; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 609 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47743890265 · **Generation:** 3336 · **Legacy run:** 47743890265
**Main quote time:** 2026-12-07T03:42:57.692410+00:00 · **Legacy report time:** 2026-12-07T03:43:36.130633+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD | 35.17 | 64.93 | -0.34% | 1.46x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 2 | ETH/USD | 1464.61 | 64.06 | -0.36% | 0.43x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 3 | XMR/USD | 306.01 | 62.11 | -0.58% | 0.75x | WEAK 31/100 | VERY_HIGH 82/100 | Do nothing |
| 4 | NIGHT/USD | 0.04643 | 61.48 | -0.45% | 1.45x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 5 | XBT/USD | 46995.2 | 59.88 | -0.10% | 0.62x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 6 | UNI/USD | 4.0872 | 58.39 | +0.22% | 0.92x | MODERATE 59/100 | HIGH 62/100 | Watch |
| 7 | PEPE/USD | 3.524e-06 | 54.80 | -0.42% | 1.18x | WEAK 37/100 | HIGH 68/100 | Watch |
| 8 | XRP/USD | 0.77643 | 54.65 | -0.10% | 0.39x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | QNT/USD | 122.2 | 53.07 | -0.40% | 0.32x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | SUI/USD | 0.5899 | 52.67 | -0.17% | 0.63x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | LINK/USD | 7.61616 | 50.81 | -0.17% | 0.27x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | XDG/USD | 0.0492548 | 50.33 | -0.50% | 0.42x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |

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
