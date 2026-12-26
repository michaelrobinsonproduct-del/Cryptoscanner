# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-26T14:26:46.219485+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51960209515
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6df5fffc9d6994f299d29db3562a696dd5e782b7 (atomic ledger/results publication)
**Ledger generation:** 5481 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 14.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CAP/USD | 0.107821 | 72.618 | 58.990 | +2.90% | -0.27% | 3.08x | 1.4 | 2026-12-26T14:26:41.997772+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 2 | TAO/USD | 178.6041 | 68.946 | 69.807 | +2.81% | -0.31% | 1.07x | 9.7 | 2026-12-26T14:26:41.997772+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 3 | FUN/USD | 0.00915 | 62.924 | 64.804 | +6.40% | +0.00% | 0.81x | 21.9 | 2026-12-26T14:26:41.997772+00:00 | Not calibrated | WEAK 41/100 | EXTREME 86/100 | Do nothing | WATCH |
| 4 | PIEVERSE/USD | 4.3563 | 56.563 | 64.044 | +8.48% | -0.97% | 0.74x | 25.7 | 2026-12-26T14:26:41.997772+00:00 | Not calibrated | WEAK 23/100 | EXTREME 93/100 | Do nothing | WATCH |
| 5 | AI/USD | 0.01214 | 56.531 | 39.885 | +1.85% | +0.33% | 3.99x | 8.2 | 2026-12-26T14:26:41.997772+00:00 | Not calibrated | STRONG 83/100 | HIGH 67/100 | Watch | WATCH |
| 6 | CC/USD | 0.09045 | 52.059 | 48.050 | +1.96% | +0.12% | 1.34x | 7.7 | 2026-12-26T14:26:41.997772+00:00 | Not calibrated | MODERATE 61/100 | HIGH 55/100 | Watch | WATCH |
| 7 | VVV/USD | 33.079 | 35.872 | 43.966 | +1.96% | -0.42% | 0.40x | 9.4 | 2026-12-26T14:26:41.997772+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 8 | DGAI/USD | 0.70843 | 28.963 | 32.465 | +0.45% | -0.20% | 0.75x | 28.8 | 2026-12-26T14:26:41.997772+00:00 | Not calibrated | WEAK 9/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 9 | DCR/USD | 7.638 | 21.251 | 30.431 | +0.43% | -0.20% | 0.18x | 6.6 | 2026-12-26T14:26:41.997772+00:00 | Not calibrated | WEAK 16/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 69.807 | 178.6041 | -0.31% | 1.07x |
| 2 | FUN/USD | 64.804 | 0.00915 | +0.00% | 0.81x |
| 3 | PIEVERSE/USD | 64.044 | 4.3563 | -0.97% | 0.74x |
| 4 | CAP/USD | 58.990 | 0.107821 | -0.27% | 3.08x |
| 5 | CC/USD | 48.050 | 0.09045 | +0.12% | 1.34x |
| 6 | VVV/USD | 43.966 | 33.079 | -0.42% | 0.40x |
| 7 | AI/USD | 39.885 | 0.01214 | +0.33% | 3.99x |
| 8 | DGAI/USD | 32.465 | 0.70843 | -0.20% | 0.75x |
| 9 | DCR/USD | 30.431 | 7.638 | -0.20% | 0.18x |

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

- Persisted scans: 5481; predictions: 53086; observations: 3309851.
- Matured sampled outcomes across 1/6/24/48h: 159901; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1133 (sampled only; not a success-rate estimate).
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

**Writer:** 51960209515 · **Generation:** 5481 · **Legacy run:** 51960209515
**Main quote time:** 2026-12-26T14:26:46.219485+00:00 · **Legacy report time:** 2026-12-26T14:27:14.470038+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD | 0.107821 | 72.62 | -0.27% | 3.08x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 2 | TAO/USD | 178.6041 | 68.95 | -0.31% | 1.07x | WEAK 44/100 | HIGH 68/100 | Watch |
| 3 | FUN/USD | 0.00915 | 62.92 | +0.00% | 0.81x | WEAK 41/100 | EXTREME 86/100 | Do nothing |
| 4 | PIEVERSE/USD | 4.3563 | 56.56 | -0.97% | 0.74x | WEAK 23/100 | EXTREME 93/100 | Do nothing |
| 5 | AI/USD ⭐ | 0.01214 | 56.53 | +0.33% | 3.99x | STRONG 93/100 | HIGH 67/100 | Consider small entry |
| 6 | CC/USD ⭐ | 0.09045 | 52.06 | +0.12% | 1.34x | STRONG 71/100 | HIGH 55/100 | Watch |
| 7 | VVV/USD | 33.079 | 35.87 | -0.42% | 0.40x | WEAK 23/100 | VERY_HIGH 81/100 | Do nothing |
| 8 | DGAI/USD | 0.70843 | 28.96 | -0.20% | 0.75x | WEAK 9/100 | VERY_HIGH 80/100 | Do nothing |
| 9 | DCR/USD | 7.638 | 21.25 | -0.20% | 0.18x | WEAK 16/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | AI/USD ⭐ | 0.01214 | 53.79 | +0.33% | 3.99x | 2711 | STRONG 92/100 | HIGH 67/100 | Consider small entry |
| 2 | CC/USD ⭐ | 0.09045 | 52.18 | +0.12% | 1.34x | 10188 | STRONG 71/100 | HIGH 55/100 | Watch |

**Same-run overlap:** AI/USD, CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
