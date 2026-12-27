# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T20:59:35.167775+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52169481106
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 88f5fd0e6abd35ffaa4ee8830a8ee9001a7a5508 (atomic ledger/results publication)
**Ledger generation:** 5606 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PUMP/USD | 0.003393 | 83.751 | 78.233 | +8.44% | +0.00% | 1.55x | 8.8 | 2026-12-27T20:59:27.237575+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 2 | SOL/USD | 60.4 | 71.795 | 59.779 | +0.80% | -0.48% | 2.44x | 1.7 | 2026-12-27T20:59:27.237575+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ETH/USD | 1588.77 | 71.577 | 59.693 | +0.67% | -0.62% | 3.53x | 0.1 | 2026-12-27T20:59:27.237575+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 4 | DGAI/USD | 0.72076 | 70.258 | 71.933 | +4.60% | +0.23% | 0.72x | 6.9 | 2026-12-27T20:59:27.237575+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | XBT/USD | 49720 | 68.738 | 60.981 | +0.86% | -0.56% | 2.06x | 0.0 | 2026-12-27T20:59:27.237575+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 6 | HYPE/USD | 69.91 | 67.512 | 54.509 | +0.60% | -0.40% | 4.52x | 1.4 | 2026-12-27T20:59:27.237575+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 7 | XMR/USD | 400.93 | 60.588 | 68.658 | +3.04% | -0.46% | 0.42x | 15.2 | 2026-12-27T20:59:27.237575+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 8 | NIGHT/USD | 0.03981 | 58.141 | 67.226 | +3.83% | -0.35% | 0.27x | 7.5 | 2026-12-27T20:59:27.237575+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | UNI/USD | 4.5959 | 43.179 | 46.775 | +1.14% | -0.77% | 1.02x | 6.5 | 2026-12-27T20:59:27.237575+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 10 | LIGHTER/USD | 2.68 | 36.754 | 35.256 | +0.37% | +0.07% | 1.11x | 3.7 | 2026-12-27T20:59:27.237575+00:00 | Not calibrated | WEAK 43/100 | HIGH 67/100 | Watch | WATCH |
| 11 | HBAR/USD | 0.04698 | 31.749 | 38.196 | +0.95% | -0.78% | 0.75x | 2.1 | 2026-12-27T20:59:27.237575+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PUMP/USD | 78.233 | 0.003393 | +0.00% | 1.55x |
| 2 | DGAI/USD | 71.933 | 0.72076 | +0.23% | 0.72x |
| 3 | XMR/USD | 68.658 | 400.93 | -0.46% | 0.42x |
| 4 | NIGHT/USD | 67.226 | 0.03981 | -0.35% | 0.27x |
| 5 | XBT/USD | 60.981 | 49720 | -0.56% | 2.06x |
| 6 | SOL/USD | 59.779 | 60.4 | -0.48% | 2.44x |
| 7 | ETH/USD | 59.693 | 1588.77 | -0.62% | 3.53x |
| 8 | HYPE/USD | 54.509 | 69.91 | -0.40% | 4.52x |
| 9 | UNI/USD | 46.775 | 4.5959 | -0.77% | 1.02x |
| 10 | HBAR/USD | 38.196 | 0.04698 | -0.78% | 0.75x |
| 11 | LIGHTER/USD | 35.256 | 2.68 | +0.07% | 1.11x |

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

- Persisted scans: 5606; predictions: 54143; observations: 3385319.
- Matured sampled outcomes across 1/6/24/48h: 164278; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52169481106 · **Generation:** 5606 · **Legacy run:** 52169481106
**Main quote time:** 2026-12-27T20:59:35.167775+00:00 · **Legacy report time:** 2026-12-27T21:00:08.840276+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD | 0.003393 | 83.75 | +0.00% | 1.55x | STRONG 77/100 | HIGH 55/100 | Watch |
| 2 | SOL/USD | 60.4 | 71.79 | -0.48% | 2.44x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 3 | ETH/USD | 1588.77 | 71.58 | -0.62% | 3.53x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 4 | DGAI/USD | 0.72076 | 70.26 | +0.23% | 0.72x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 5 | XBT/USD | 49720 | 68.74 | -0.56% | 2.06x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 6 | HYPE/USD | 69.91 | 67.51 | -0.40% | 4.52x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 7 | XMR/USD | 400.93 | 60.59 | -0.46% | 0.42x | WEAK 30/100 | VERY_HIGH 82/100 | Do nothing |
| 8 | NIGHT/USD | 0.03981 | 58.14 | -0.35% | 0.27x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | UNI/USD | 4.5959 | 43.18 | -0.77% | 1.02x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 10 | LIGHTER/USD | 2.68 | 36.75 | +0.07% | 1.11x | WEAK 43/100 | HIGH 67/100 | Watch |
| 11 | HBAR/USD | 0.04698 | 31.75 | -0.78% | 0.75x | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing |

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
