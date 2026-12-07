# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T04:02:36.581040+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47746082476
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 05e34ca4bd1f9ec8e336f94e149f371174fa4c49 (atomic ledger/results publication)
**Ledger generation:** 3338 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1466.19 | 75.803 | 72.330 | +2.48% | +0.19% | 1.25x | 0.1 | 2026-12-07T04:02:29.797395+00:00 | Not calibrated | MODERATE 63/100 | HIGH 55/100 | Watch | WATCH |
| 2 | XBT/USD | 47156.2 | 63.544 | 66.615 | +1.66% | +0.25% | 0.57x | 0.0 | 2026-12-07T04:02:29.797395+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | NIGHT/USD | 0.04652 | 63.389 | 61.730 | +2.51% | +0.54% | 0.90x | 2.1 | 2026-12-07T04:02:29.797395+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 4 | LTC/USD | 35.21 | 61.619 | 64.278 | +1.53% | -0.03% | 0.75x | 2.8 | 2026-12-07T04:02:29.797395+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | QNT/USD | 122.36 | 61.031 | 60.992 | +1.95% | -0.01% | 1.01x | 9.0 | 2026-12-07T04:02:29.797395+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 6 | SUI/USD | 0.5912 | 58.154 | 58.798 | +0.78% | +0.00% | 0.94x | 3.4 | 2026-12-07T04:02:29.797395+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |
| 7 | XMR/USD | 307.37 | 56.322 | 65.064 | +3.06% | -0.57% | 0.41x | 22.8 | 2026-12-07T04:02:29.797395+00:00 | Not calibrated | WEAK 23/100 | EXTREME 88/100 | Do nothing | WATCH |
| 8 | XDG/USD | 0.0493638 | 54.769 | 59.918 | +0.75% | +0.11% | 0.43x | 0.6 | 2026-12-07T04:02:29.797395+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | LINK/USD | 7.62142 | 54.197 | 60.041 | +1.01% | -0.03% | 0.43x | 4.1 | 2026-12-07T04:02:29.797395+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | XRP/USD | 0.77692 | 53.590 | 61.382 | +1.00% | -0.01% | 0.22x | 1.3 | 2026-12-07T04:02:29.797395+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | SOL/USD | 61.4 | 51.108 | 57.047 | +0.41% | +0.11% | 0.35x | 1.6 | 2026-12-07T04:02:29.797395+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | AVAX/USD | 5.727 | 48.465 | 47.798 | +1.22% | +0.26% | 0.94x | 5.2 | 2026-12-07T04:02:29.797395+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 72.330 | 1466.19 | +0.19% | 1.25x |
| 2 | XBT/USD | 66.615 | 47156.2 | +0.25% | 0.57x |
| 3 | XMR/USD | 65.064 | 307.37 | -0.57% | 0.41x |
| 4 | LTC/USD | 64.278 | 35.21 | -0.03% | 0.75x |
| 5 | NIGHT/USD | 61.730 | 0.04652 | +0.54% | 0.90x |
| 6 | XRP/USD | 61.382 | 0.77692 | -0.01% | 0.22x |
| 7 | QNT/USD | 60.992 | 122.36 | -0.01% | 1.01x |
| 8 | LINK/USD | 60.041 | 7.62142 | -0.03% | 0.43x |
| 9 | XDG/USD | 59.918 | 0.0493638 | +0.11% | 0.43x |
| 10 | SUI/USD | 58.798 | 0.5912 | +0.00% | 0.94x |
| 11 | SOL/USD | 57.047 | 61.4 | +0.11% | 0.35x |
| 12 | AVAX/USD | 47.798 | 5.727 | +0.26% | 0.94x |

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

- Persisted scans: 3338; predictions: 30980; observations: 2024568.
- Matured sampled outcomes across 1/6/24/48h: 87474; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 611 (sampled only; not a success-rate estimate).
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

**Writer:** 47746082476 · **Generation:** 3338 · **Legacy run:** 47746082476
**Main quote time:** 2026-12-07T04:02:36.581040+00:00 · **Legacy report time:** 2026-12-07T04:03:08.963201+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1466.19 | 75.80 | +0.19% | 1.25x | STRONG 73/100 | HIGH 55/100 | Watch |
| 2 | XBT/USD | 47156.2 | 63.54 | +0.25% | 0.57x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 3 | NIGHT/USD | 0.04652 | 63.39 | +0.54% | 0.90x | MODERATE 62/100 | HIGH 62/100 | Watch |
| 4 | LTC/USD | 35.21 | 61.62 | -0.03% | 0.75x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 5 | QNT/USD | 122.36 | 61.03 | -0.01% | 1.01x | WEAK 41/100 | HIGH 68/100 | Watch |
| 6 | SUI/USD | 0.5912 | 58.15 | +0.00% | 0.94x | MODERATE 49/100 | HIGH 62/100 | Watch |
| 7 | XMR/USD | 307.37 | 56.32 | -0.57% | 0.41x | WEAK 23/100 | EXTREME 88/100 | Do nothing |
| 8 | XDG/USD | 0.0493638 | 54.77 | +0.11% | 0.43x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 9 | LINK/USD | 7.62142 | 54.20 | -0.03% | 0.43x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | XRP/USD | 0.77692 | 53.59 | -0.01% | 0.22x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | SOL/USD | 61.4 | 51.11 | +0.11% | 0.35x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 12 | AVAX/USD | 5.727 | 48.47 | +0.26% | 0.94x | MODERATE 54/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1466.11 | 79.46 | +0.19% | 1.25x | 55792 | STRONG 75/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
