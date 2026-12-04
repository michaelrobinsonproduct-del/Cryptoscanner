# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T17:30:00.446866+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47386684212
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 00d40468cd8a57399421a17dab77b475508c47f1 (atomic ledger/results publication)
**Ledger generation:** 3025 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 600; OHLC screened: 16.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | GBP/USD | 1.3002 | 71.482 | 56.745 | +0.28% | -0.00% | 2.48x | 0.5 | 2026-12-04T17:29:54.760629+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XDC/USD | 0.02584 | 69.759 | 77.237 | +7.67% | +0.12% | 0.19x | 19.3 | 2026-12-04T17:29:54.760629+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.09557 | 59.687 | 62.728 | +1.70% | +0.37% | 0.51x | 8.4 | 2026-12-04T17:29:54.760629+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | PAXG/USD | 3743.67 | 53.840 | 55.106 | +0.94% | +0.14% | 0.80x | 0.7 | 2026-12-04T17:29:54.760629+00:00 | Not calibrated | MODERATE 47/100 | HIGH 62/100 | Watch | WATCH |
| 5 | XAUT/USD | 3745.7 | 49.119 | 51.782 | +1.04% | +0.14% | 0.67x | 0.3 | 2026-12-04T17:29:54.760629+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | MEGA/USD | 0.03751 | 44.792 | 37.362 | +1.85% | -0.11% | 1.80x | 13.3 | 2026-12-04T17:29:54.760629+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 7 | ARB/USD | 0.1219 | 33.316 | 44.088 | +1.58% | -0.49% | 0.17x | 16.4 | 2026-12-04T17:29:54.760629+00:00 | Not calibrated | WEAK 17/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 8 | XPL/USD | 0.04586 | 31.206 | 31.859 | +0.33% | -0.74% | 1.30x | 6.5 | 2026-12-04T17:29:54.760629+00:00 | Not calibrated | WEAK 36/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XDC/USD | 77.237 | 0.02584 | +0.12% | 0.19x |
| 2 | ALGO/USD | 62.728 | 0.09557 | +0.37% | 0.51x |
| 3 | GBP/USD | 56.745 | 1.3002 | -0.00% | 2.48x |
| 4 | PAXG/USD | 55.106 | 3743.67 | +0.14% | 0.80x |
| 5 | XAUT/USD | 51.782 | 3745.7 | +0.14% | 0.67x |
| 6 | ARB/USD | 44.088 | 0.1219 | -0.49% | 0.17x |
| 7 | MEGA/USD | 37.362 | 0.03751 | -0.11% | 1.80x |
| 8 | XPL/USD | 31.859 | 0.04586 | -0.74% | 1.30x |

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

- Persisted scans: 3025; predictions: 27539; observations: 1834757.
- Matured sampled outcomes across 1/6/24/48h: 75881; gap abstentions: 30222. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 407 (sampled only; not a success-rate estimate).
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

**Writer:** 47386684212 · **Generation:** 3025 · **Legacy run:** 47386684212
**Main quote time:** 2026-12-04T17:30:00.446866+00:00 · **Legacy report time:** 2026-12-04T17:30:23.765644+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | GBP/USD | 1.3002 | 71.48 | -0.00% | 2.48x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 2 | XDC/USD | 0.02584 | 69.76 | +0.12% | 0.19x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 3 | ALGO/USD | 0.09557 | 59.69 | +0.37% | 0.51x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 4 | PAXG/USD ⭐ | 3743.67 | 53.84 | +0.14% | 0.80x | MODERATE 57/100 | HIGH 62/100 | Watch |
| 5 | XAUT/USD | 3745.7 | 49.12 | +0.14% | 0.67x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |
| 6 | MEGA/USD | 0.03751 | 44.79 | -0.11% | 1.80x | WEAK 37/100 | VERY_HIGH 79/100 | Watch |
| 7 | ARB/USD | 0.1219 | 33.32 | -0.49% | 0.17x | WEAK 17/100 | VERY_HIGH 82/100 | Do nothing |
| 8 | XPL/USD | 0.04586 | 31.21 | -0.74% | 1.30x | WEAK 36/100 | HIGH 66/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PIEVERSE/USD | 2.8017 | 68.77 | +0.40% | 1.06x | 2087 | MODERATE 59/100 | VERY_HIGH 79/100 | Watch |
| 2 | PAXG/USD ⭐ | 3744.25 | 55.04 | +0.12% | 1.28x | 5525 | MODERATE 63/100 | HIGH 55/100 | Watch |

**Same-run overlap:** PAXG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
