# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T20:25:54.737990+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51842541762
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a079d528bde00255cee9957bbe9c04ea8c1637ff (atomic ledger/results publication)
**Ledger generation:** 5408 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | BAT/USD | 0.06955 | 85.743 | 69.591 | +11.05% | +0.23% | 18.35x | 18.8 | 2026-12-25T20:25:47.940509+00:00 | Not calibrated | STRONG 93/100 | HIGH 66/100 | Consider small entry | WATCH |
| 2 | DGAI/USD | 0.70646 | 75.325 | 76.839 | +7.33% | -0.57% | 1.13x | 23.4 | 2026-12-25T20:25:47.940509+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 3 | XRP/USD | 0.81413 | 72.972 | 58.126 | +0.46% | -0.03% | 3.46x | 0.1 | 2026-12-25T20:25:47.940509+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XMR/USD | 398.31 | 68.682 | 76.639 | +3.68% | -0.47% | 0.44x | 8.3 | 2026-12-25T20:25:47.940509+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | NIGHT/USD | 0.03766 | 62.230 | 62.847 | +3.72% | -0.19% | 1.03x | 2.7 | 2026-12-25T20:25:47.940509+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 6 | CAP/USD | 0.106262 | 62.148 | 69.159 | +10.86% | -0.06% | 0.33x | 27.6 | 2026-12-25T20:25:47.940509+00:00 | Not calibrated | WEAK 26/100 | EXTREME 88/100 | Do nothing | WATCH |
| 7 | CC/USD | 0.0858 | 57.980 | 66.258 | +4.00% | -0.37% | 0.36x | 1.2 | 2026-12-25T20:25:47.940509+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | ETH/USD | 1575.37 | 56.809 | 61.679 | +0.96% | -0.03% | 0.53x | 0.1 | 2026-12-25T20:25:47.940509+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | XBT/USD | 49367 | 49.658 | 57.609 | +0.37% | -0.13% | 0.27x | 0.0 | 2026-12-25T20:25:47.940509+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | QNT/USD | 119.56 | 48.233 | 34.193 | +0.34% | -0.19% | 5.24x | 6.7 | 2026-12-25T20:25:47.940509+00:00 | Not calibrated | MODERATE 54/100 | HIGH 66/100 | Watch | WATCH |
| 11 | SAPIEN/USD | 0.0466 | 46.638 | 59.542 | +4.27% | -0.64% | 0.03x | 2.1 | 2026-12-25T20:25:47.940509+00:00 | Not calibrated | WEAK 28/100 | EXTREME 88/100 | Do nothing | WATCH |
| 12 | USELESS/USD | 0.12384 | 43.488 | 54.122 | +4.44% | -2.03% | 0.95x | 20.2 | 2026-12-25T20:25:47.940509+00:00 | Not calibrated | WEAK 17/100 | EXTREME 89/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | DGAI/USD | 76.839 | 0.70646 | -0.57% | 1.13x |
| 2 | XMR/USD | 76.639 | 398.31 | -0.47% | 0.44x |
| 3 | BAT/USD | 69.591 | 0.06955 | +0.23% | 18.35x |
| 4 | CAP/USD | 69.159 | 0.106262 | -0.06% | 0.33x |
| 5 | CC/USD | 66.258 | 0.0858 | -0.37% | 0.36x |
| 6 | NIGHT/USD | 62.847 | 0.03766 | -0.19% | 1.03x |
| 7 | ETH/USD | 61.679 | 1575.37 | -0.03% | 0.53x |
| 8 | SAPIEN/USD | 59.542 | 0.0466 | -0.64% | 0.03x |
| 9 | XRP/USD | 58.126 | 0.81413 | -0.03% | 3.46x |
| 10 | XBT/USD | 57.609 | 49367 | -0.13% | 0.27x |
| 11 | USELESS/USD | 54.122 | 0.12384 | -2.03% | 0.95x |
| 12 | QNT/USD | 34.193 | 119.56 | -0.19% | 5.24x |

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

- Persisted scans: 5408; predictions: 52570; observations: 3265834.
- Matured sampled outcomes across 1/6/24/48h: 156873; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1132 (sampled only; not a success-rate estimate).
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

**Writer:** 51842541762 · **Generation:** 5408 · **Legacy run:** 51842541762
**Main quote time:** 2026-12-25T20:25:54.737990+00:00 · **Legacy report time:** 2026-12-25T20:26:18.801289+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | BAT/USD ⭐ | 0.06955 | 85.74 | +0.23% | 18.35x | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 2 | DGAI/USD | 0.70646 | 75.33 | -0.57% | 1.13x | WEAK 38/100 | VERY_HIGH 80/100 | Watch |
| 3 | XRP/USD | 0.81413 | 72.97 | -0.03% | 3.46x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 4 | XMR/USD | 398.31 | 68.68 | -0.47% | 0.44x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 5 | NIGHT/USD | 0.03766 | 62.23 | -0.19% | 1.03x | WEAK 41/100 | HIGH 68/100 | Watch |
| 6 | CAP/USD | 0.106262 | 62.15 | -0.06% | 0.33x | WEAK 26/100 | EXTREME 88/100 | Do nothing |
| 7 | CC/USD | 0.0858 | 57.98 | -0.37% | 0.36x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | ETH/USD | 1575.37 | 56.81 | -0.03% | 0.53x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | XBT/USD | 49367 | 49.66 | -0.13% | 0.27x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | QNT/USD | 119.56 | 48.23 | -0.19% | 5.24x | MODERATE 54/100 | HIGH 66/100 | Watch |
| 11 | SAPIEN/USD | 0.0466 | 46.64 | -0.64% | 0.03x | WEAK 28/100 | EXTREME 88/100 | Do nothing |
| 12 | USELESS/USD | 0.12384 | 43.49 | -2.03% | 0.95x | WEAK 17/100 | EXTREME 89/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | BAT/USD ⭐ | 0.06955 | 81.07 | +0.23% | 18.35x | 4853 | STRONG 96/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** BAT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
