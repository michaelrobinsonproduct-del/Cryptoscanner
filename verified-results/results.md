# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T07:33:51.067415+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47772214527
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 2d9caf3cd252cb462ad96c69fca67995ffd2d219 (atomic ledger/results publication)
**Ledger generation:** 3359 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 24.913 | 86.053 | 86.393 | +6.17% | -0.42% | 1.18x | 9.6 | 2026-12-07T07:33:43.048162+00:00 | Not calibrated | MODERATE 53/100 | HIGH 68/100 | Watch | WATCH |
| 2 | PEPE/USD | 3.696e-06 | 83.735 | 86.887 | +5.33% | +0.49% | 0.44x | 10.8 | 2026-12-07T07:33:43.048162+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | SUI/USD | 0.5971 | 82.028 | 66.692 | +1.79% | +0.07% | 13.49x | 1.7 | 2026-12-07T07:33:43.048162+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 4 | XMR/USD | 309.36 | 80.467 | 76.922 | +3.73% | +0.12% | 1.30x | 8.4 | 2026-12-07T07:33:43.048162+00:00 | Not calibrated | MODERATE 65/100 | HIGH 55/100 | Watch | WATCH |
| 5 | NIGHT/USD | 0.04668 | 79.837 | 64.408 | +2.86% | +0.09% | 3.53x | 2.1 | 2026-12-07T07:33:43.048162+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 6 | ETH/USD | 1489.55 | 79.587 | 83.760 | +4.11% | +0.09% | 0.54x | 0.1 | 2026-12-07T07:33:43.048162+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | XBT/USD | 48095.1 | 76.019 | 80.784 | +3.69% | +0.32% | 0.36x | 0.0 | 2026-12-07T07:33:43.048162+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | XRP/USD | 0.79402 | 72.409 | 77.524 | +3.23% | -0.11% | 0.54x | 0.1 | 2026-12-07T07:33:43.048162+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0501745 | 68.925 | 69.712 | +2.40% | -0.01% | 0.93x | 4.2 | 2026-12-07T07:33:43.048162+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 10 | TAO/USD | 158.252 | 64.317 | 63.584 | +1.99% | +0.35% | 0.90x | 10.7 | 2026-12-07T07:33:43.048162+00:00 | Not calibrated | MODERATE 57/100 | HIGH 68/100 | Watch | WATCH |
| 11 | LTC/USD | 35.14 | 62.828 | 62.862 | +1.33% | -0.45% | 1.22x | 2.8 | 2026-12-07T07:33:43.048162+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 12 | ADA/USD | 0.130136 | 58.446 | 60.115 | +0.97% | -0.04% | 0.85x | 3.3 | 2026-12-07T07:33:43.048162+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PEPE/USD | 86.887 | 3.696e-06 | +0.49% | 0.44x |
| 2 | VVV/USD | 86.393 | 24.913 | -0.42% | 1.18x |
| 3 | ETH/USD | 83.760 | 1489.55 | +0.09% | 0.54x |
| 4 | XBT/USD | 80.784 | 48095.1 | +0.32% | 0.36x |
| 5 | XRP/USD | 77.524 | 0.79402 | -0.11% | 0.54x |
| 6 | XMR/USD | 76.922 | 309.36 | +0.12% | 1.30x |
| 7 | XDG/USD | 69.712 | 0.0501745 | -0.01% | 0.93x |
| 8 | SUI/USD | 66.692 | 0.5971 | +0.07% | 13.49x |
| 9 | NIGHT/USD | 64.408 | 0.04668 | +0.09% | 3.53x |
| 10 | TAO/USD | 63.584 | 158.252 | +0.35% | 0.90x |
| 11 | LTC/USD | 62.862 | 35.14 | -0.45% | 1.22x |
| 12 | ADA/USD | 60.115 | 0.130136 | -0.04% | 0.85x |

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

- Persisted scans: 3359; predictions: 31232; observations: 2037336.
- Matured sampled outcomes across 1/6/24/48h: 88405; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 612 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47772214527 · **Generation:** 3359 · **Legacy run:** 47772214527
**Main quote time:** 2026-12-07T07:33:51.067415+00:00 · **Legacy report time:** 2026-12-07T07:34:32.343338+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 24.913 | 86.05 | -0.42% | 1.18x | MODERATE 53/100 | HIGH 68/100 | Watch |
| 2 | PEPE/USD | 3.696e-06 | 83.73 | +0.49% | 0.44x | MODERATE 67/100 | VERY_HIGH 76/100 | Watch |
| 3 | SUI/USD ⭐ | 0.5971 | 82.03 | +0.07% | 13.49x | STRONG 96/100 | HIGH 55/100 | Watch |
| 4 | XMR/USD ⭐ | 309.36 | 80.47 | +0.12% | 1.30x | STRONG 75/100 | HIGH 55/100 | Watch |
| 5 | NIGHT/USD ⭐ | 0.04668 | 79.84 | +0.09% | 3.53x | STRONG 95/100 | HIGH 55/100 | Watch |
| 6 | ETH/USD | 1489.55 | 79.59 | +0.09% | 0.54x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 7 | XBT/USD | 48095.1 | 76.02 | +0.32% | 0.36x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 8 | XRP/USD | 0.79402 | 72.41 | -0.11% | 0.54x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 9 | XDG/USD | 0.0501745 | 68.92 | -0.01% | 0.93x | WEAK 39/100 | HIGH 68/100 | Watch |
| 10 | TAO/USD | 158.252 | 64.32 | +0.35% | 0.90x | MODERATE 57/100 | HIGH 68/100 | Watch |
| 11 | LTC/USD | 35.14 | 62.83 | -0.45% | 1.22x | WEAK 41/100 | HIGH 68/100 | Watch |
| 12 | ADA/USD | 0.130136 | 58.45 | -0.04% | 0.85x | WEAK 34/100 | HIGH 68/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | USELESS/USD | 0.08425 | 90.30 | +5.05% | 144.64x | 4906 | STRONG 90/100 | VERY_HIGH 77/100 | Watch |
| 2 | NIGHT/USD ⭐ | 0.04668 | 84.60 | +0.09% | 3.53x | 21310 | STRONG 97/100 | HIGH 55/100 | Watch |
| 3 | XMR/USD ⭐ | 309.36 | 83.32 | +0.12% | 1.30x | 13792 | STRONG 77/100 | HIGH 55/100 | Watch |
| 4 | SUI/USD ⭐ | 0.597 | 74.77 | +0.07% | 13.49x | 11596 | STRONG 92/100 | HIGH 55/100 | Watch |

**Same-run overlap:** SUI/USD, XMR/USD, NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
