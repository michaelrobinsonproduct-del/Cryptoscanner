# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T16:40:04.752692+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47377489501
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 79ec51dff63744ff542c65030aa084fee3435ad9 (atomic ledger/results publication)
**Ledger generation:** 3021 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 600; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XDC/USD | 0.02596 | 86.781 | 77.344 | +8.17% | +0.04% | 1.92x | 19.3 | 2026-12-04T16:40:00.250385+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ARB/USD | 0.121 | 62.751 | 43.164 | +0.83% | +0.92% | 3.07x | 8.3 | 2026-12-04T16:40:00.250385+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 3 | STABLE/USD | 0.02264 | 52.827 | 44.460 | +4.57% | -0.57% | 2.12x | 39.8 | 2026-12-04T16:40:00.250385+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 4 | ALGO/USD | 0.09517 | 50.546 | 56.042 | +1.28% | -1.81% | 1.35x | 15.8 | 2026-12-04T16:40:00.250385+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 5 | XAUT/USD | 3729.5 | 48.192 | 48.830 | +0.60% | -0.16% | 1.02x | 1.3 | 2026-12-04T16:40:00.250385+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 6 | PAXG/USD | 3726.59 | 45.802 | 51.234 | +0.48% | -0.16% | 0.54x | 2.3 | 2026-12-04T16:40:00.250385+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | MEGA/USD | 0.03756 | 41.764 | 35.627 | +1.98% | +0.27% | 1.48x | 18.7 | 2026-12-04T16:40:00.250385+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 73/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XDC/USD | 77.344 | 0.02596 | +0.04% | 1.92x |
| 2 | ALGO/USD | 56.042 | 0.09517 | -1.81% | 1.35x |
| 3 | PAXG/USD | 51.234 | 3726.59 | -0.16% | 0.54x |
| 4 | XAUT/USD | 48.830 | 3729.5 | -0.16% | 1.02x |
| 5 | STABLE/USD | 44.460 | 0.02264 | -0.57% | 2.12x |
| 6 | ARB/USD | 43.164 | 0.121 | +0.92% | 3.07x |
| 7 | MEGA/USD | 35.627 | 0.03756 | +0.27% | 1.48x |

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

- Persisted scans: 3021; predictions: 27501; observations: 1832357.
- Matured sampled outcomes across 1/6/24/48h: 75756; gap abstentions: 30174. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 407 (sampled only; not a success-rate estimate).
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

**Writer:** 47377489501 · **Generation:** 3021 · **Legacy run:** 47377489501
**Main quote time:** 2026-12-04T16:40:04.752692+00:00 · **Legacy report time:** 2026-12-04T16:40:28.477369+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XDC/USD | 0.02596 | 86.78 | +0.04% | 1.92x | STRONG 73/100 | HIGH 61/100 | Watch |
| 2 | ARB/USD ⭐ | 0.121 | 62.75 | +0.92% | 3.07x | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 3 | STABLE/USD | 0.02264 | 52.83 | -0.57% | 2.12x | WEAK 41/100 | VERY_HIGH 78/100 | Watch |
| 4 | ALGO/USD | 0.09517 | 50.55 | -1.81% | 1.35x | WEAK 40/100 | VERY_HIGH 71/100 | Do nothing |
| 5 | XAUT/USD | 3729.5 | 48.19 | -0.16% | 1.02x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 6 | PAXG/USD | 3726.59 | 45.80 | -0.16% | 0.54x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | MEGA/USD ⭐ | 0.03756 | 41.76 | +0.27% | 1.48x | STRONG 71/100 | VERY_HIGH 73/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ARB/USD ⭐ | 0.121 | 49.63 | +0.92% | 3.07x | 2879 | STRONG 85/100 | HIGH 61/100 | Consider small entry |
| 2 | MEGA/USD ⭐ | 0.03756 | 37.22 | +0.27% | 1.48x | 1208 | MODERATE 64/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** ARB/USD, MEGA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
