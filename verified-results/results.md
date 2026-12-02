# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T10:03:46.240864+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46856583589
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 2bc5aed78879507d0cf5460ae926378c61af2da9 (atomic ledger/results publication)
**Ledger generation:** 2713 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XDG/USD | 0.0589966 | 70.309 | 54.995 | +0.54% | +0.06% | 3.28x | 1.8 | 2026-12-02T10:03:38.086484+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 2 | TRX/USD | 0.293271 | 67.072 | 50.973 | +1.73% | +0.22% | 2.67x | 0.8 | 2026-12-02T10:03:38.086484+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 3 | PIEVERSE/USD | 3.1073 | 66.860 | 68.732 | +9.48% | +0.32% | 0.65x | 34.2 | 2026-12-02T10:03:38.086484+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 4 | PONS/USD | 0.1202 | 59.919 | 53.941 | +3.89% | +0.59% | 1.30x | 8.3 | 2026-12-02T10:03:38.086484+00:00 | Not calibrated | STRONG 75/100 | HIGH 67/100 | Watch | WATCH |
| 5 | CT/USD | 0.1395 | 59.712 | 46.475 | +3.72% | -0.35% | 2.99x | 21.5 | 2026-12-02T10:03:38.086484+00:00 | Not calibrated | MODERATE 50/100 | EXTREME 85/100 | Do nothing | WATCH |
| 6 | QNT/USD | 148.5 | 55.728 | 59.849 | +3.56% | -0.74% | 0.96x | 7.4 | 2026-12-02T10:03:38.086484+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 7 | XAUT/USD | 3617.5 | 49.282 | 38.173 | +0.79% | -0.07% | 2.15x | 0.3 | 2026-12-02T10:03:38.086484+00:00 | Not calibrated | MODERATE 55/100 | HIGH 66/100 | Watch | WATCH |
| 8 | SENT/USD | 0.026027 | 43.129 | 37.877 | +1.49% | +0.95% | 1.05x | 6.9 | 2026-12-02T10:03:38.086484+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 9 | CC/USD | 0.07548 | 29.546 | 34.667 | +0.63% | -0.19% | 0.58x | 8.0 | 2026-12-02T10:03:38.086484+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PIEVERSE/USD | 68.732 | 3.1073 | +0.32% | 0.65x |
| 2 | QNT/USD | 59.849 | 148.5 | -0.74% | 0.96x |
| 3 | XDG/USD | 54.995 | 0.0589966 | +0.06% | 3.28x |
| 4 | PONS/USD | 53.941 | 0.1202 | +0.59% | 1.30x |
| 5 | TRX/USD | 50.973 | 0.293271 | +0.22% | 2.67x |
| 6 | CT/USD | 46.475 | 0.1395 | -0.35% | 2.99x |
| 7 | XAUT/USD | 38.173 | 3617.5 | -0.07% | 2.15x |
| 8 | SENT/USD | 37.877 | 0.026027 | +0.95% | 1.05x |
| 9 | CC/USD | 34.667 | 0.07548 | -0.19% | 0.58x |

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

- Persisted scans: 2713; predictions: 24645; observations: 1644979.
- Matured sampled outcomes across 1/6/24/48h: 67217; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 297 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 15; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46856583589 · **Generation:** 2713 · **Legacy run:** 46856583589
**Main quote time:** 2026-12-02T10:03:46.240864+00:00 · **Legacy report time:** 2026-12-02T10:04:46.152019+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD ⭐ | 0.0589966 | 70.31 | +0.06% | 3.28x | STRONG 90/100 | HIGH 55/100 | Watch |
| 2 | TRX/USD ⭐ | 0.293271 | 67.07 | +0.22% | 2.67x | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 3 | PIEVERSE/USD | 3.1073 | 66.86 | +0.32% | 0.65x | MODERATE 53/100 | VERY_HIGH 82/100 | Watch |
| 4 | PONS/USD ⭐ | 0.1202 | 59.92 | +0.59% | 1.30x | STRONG 85/100 | HIGH 67/100 | Watch |
| 5 | CT/USD | 0.1395 | 59.71 | -0.35% | 2.99x | MODERATE 50/100 | EXTREME 85/100 | Do nothing |
| 6 | QNT/USD | 148.5 | 55.73 | -0.74% | 0.96x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 7 | XAUT/USD | 3617.5 | 49.28 | -0.07% | 2.15x | MODERATE 55/100 | HIGH 66/100 | Watch |
| 8 | SENT/USD | 0.026027 | 43.13 | +0.95% | 1.05x | MODERATE 57/100 | VERY_HIGH 74/100 | Watch |
| 9 | CC/USD | 0.07548 | 29.55 | -0.19% | 0.58x | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PONS/USD ⭐ | 0.1203 | 68.62 | +0.59% | 1.30x | 2089 | STRONG 89/100 | HIGH 67/100 | Watch |
| 2 | TRX/USD ⭐ | 0.293151 | 67.31 | +0.22% | 2.67x | 4956 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 3 | XDG/USD ⭐ | 0.0590259 | 63.07 | +0.06% | 3.28x | 6656 | STRONG 87/100 | HIGH 55/100 | Watch |
| 4 | SUI/USD | 0.6681 | 47.66 | +0.20% | 1.17x | 5179 | MODERATE 49/100 | HIGH 62/100 | Watch |

**Same-run overlap:** XDG/USD, TRX/USD, PONS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
