# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T08:06:15.012706+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51751520705
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** dc7c67185f5212f83c475313d032c35d22b52814 (atomic ledger/results publication)
**Ledger generation:** 5358 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | BAT/USD | 0.06804 | 83.473 | 68.252 | +8.64% | +0.04% | 62.43x | 19.1 | 2026-12-25T08:06:08.714484+00:00 | Not calibrated | STRONG 82/100 | HIGH 66/100 | Watch | WATCH |
| 2 | XBT/USD | 49946.2 | 82.389 | 65.852 | +1.55% | +0.31% | 3.92x | 0.0 | 2026-12-25T08:06:08.714484+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | SUI/USD | 0.5939 | 81.485 | 66.037 | +1.82% | +0.83% | 2.13x | 3.4 | 2026-12-25T08:06:08.714484+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | NIGHT/USD | 0.03893 | 80.631 | 90.899 | +7.22% | -0.69% | 0.32x | 5.1 | 2026-12-25T08:06:08.714484+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | ETH/USD | 1580.19 | 78.984 | 63.842 | +1.27% | +0.39% | 2.32x | 0.1 | 2026-12-25T08:06:08.714484+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | SOL/USD | 61.89 | 78.579 | 62.200 | +1.14% | +0.28% | 6.53x | 1.6 | 2026-12-25T08:06:08.714484+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | TRUMP/USD | 0.7958 | 72.323 | 55.154 | +3.65% | +1.39% | 2.02x | 3.8 | 2026-12-25T08:06:08.714484+00:00 | Not calibrated | STRONG 91/100 | HIGH 67/100 | Consider small entry | WATCH |
| 8 | XRP/USD | 0.82008 | 70.501 | 63.265 | +1.19% | +0.38% | 1.53x | 0.1 | 2026-12-25T08:06:08.714484+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | XLM/USD | 0.1211 | 69.837 | 56.079 | +1.03% | +0.41% | 2.17x | 3.4 | 2026-12-25T08:06:08.714484+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 10 | LINK/USD | 7.95586 | 69.249 | 54.841 | +0.42% | +0.59% | 2.15x | 4.4 | 2026-12-25T08:06:08.714484+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 11 | NEAR/USD | 2.28 | 68.450 | 63.815 | +1.57% | +0.40% | 1.26x | 4.4 | 2026-12-25T08:06:08.714484+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 12 | DGAI/USD | 0.6851 | 66.080 | 64.514 | +4.08% | +0.60% | 0.86x | 14.0 | 2026-12-25T08:06:08.714484+00:00 | Not calibrated | MODERATE 58/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 90.899 | 0.03893 | -0.69% | 0.32x |
| 2 | BAT/USD | 68.252 | 0.06804 | +0.04% | 62.43x |
| 3 | SUI/USD | 66.037 | 0.5939 | +0.83% | 2.13x |
| 4 | XBT/USD | 65.852 | 49946.2 | +0.31% | 3.92x |
| 5 | DGAI/USD | 64.514 | 0.6851 | +0.60% | 0.86x |
| 6 | ETH/USD | 63.842 | 1580.19 | +0.39% | 2.32x |
| 7 | NEAR/USD | 63.815 | 2.28 | +0.40% | 1.26x |
| 8 | XRP/USD | 63.265 | 0.82008 | +0.38% | 1.53x |
| 9 | SOL/USD | 62.200 | 61.89 | +0.28% | 6.53x |
| 10 | XLM/USD | 56.079 | 0.1211 | +0.41% | 2.17x |
| 11 | TRUMP/USD | 55.154 | 0.7958 | +1.39% | 2.02x |
| 12 | LINK/USD | 54.841 | 7.95586 | +0.59% | 2.15x |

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

- Persisted scans: 5358; predictions: 51994; observations: 3235684.
- Matured sampled outcomes across 1/6/24/48h: 154636; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1131 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51751520705 · **Generation:** 5358 · **Legacy run:** 51751520705
**Main quote time:** 2026-12-25T08:06:15.012706+00:00 · **Legacy report time:** 2026-12-25T08:06:45.021306+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | BAT/USD | 0.06804 | 83.47 | +0.04% | 62.43x | STRONG 82/100 | HIGH 66/100 | Watch |
| 2 | XBT/USD ⭐ | 49946.2 | 82.39 | +0.31% | 3.92x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | SUI/USD ⭐ | 0.5939 | 81.49 | +0.83% | 2.13x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | NIGHT/USD | 0.03893 | 80.63 | -0.69% | 0.32x | MODERATE 45/100 | VERY_HIGH 76/100 | Watch |
| 5 | ETH/USD ⭐ | 1580.19 | 78.98 | +0.39% | 2.32x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | SOL/USD ⭐ | 61.89 | 78.58 | +0.28% | 6.53x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | TRUMP/USD ⭐ | 0.7958 | 72.32 | +1.39% | 2.02x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 8 | XRP/USD ⭐ | 0.82008 | 70.50 | +0.38% | 1.53x | STRONG 90/100 | HIGH 55/100 | Consider small entry |
| 9 | XLM/USD ⭐ | 0.1211 | 69.84 | +0.41% | 2.17x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 10 | LINK/USD | 7.95586 | 69.25 | +0.59% | 2.15x | STRONG 90/100 | HIGH 55/100 | Watch |
| 11 | NEAR/USD | 2.28 | 68.45 | +0.40% | 1.26x | MODERATE 69/100 | HIGH 55/100 | Watch |
| 12 | DGAI/USD | 0.6851 | 66.08 | +0.60% | 0.86x | MODERATE 58/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 49935.6 | 79.24 | +0.31% | 3.92x | 173357 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | TRUMP/USD ⭐ | 0.7958 | 76.45 | +1.39% | 2.02x | 1627 | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 3 | SUI/USD ⭐ | 0.5933 | 76.21 | +0.83% | 2.13x | 8073 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | SOL/USD ⭐ | 61.86 | 70.73 | +0.28% | 6.53x | 33486 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | ETH/USD ⭐ | 1579.69 | 69.99 | +0.39% | 2.32x | 53790 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | XRP/USD ⭐ | 0.82006 | 66.34 | +0.38% | 1.53x | 51092 | STRONG 88/100 | HIGH 55/100 | Consider small entry |
| 7 | XLM/USD ⭐ | 0.120902 | 65.46 | +0.41% | 2.17x | 9499 | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 8 | XDG/USD | 0.0506472 | 65.07 | +0.75% | 1.99x | 19107 | STRONG 78/100 | HIGH 55/100 | Watch |

**Same-run overlap:** XBT/USD, SUI/USD, ETH/USD, SOL/USD, TRUMP/USD, XRP/USD, XLM/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
