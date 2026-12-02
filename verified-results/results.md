# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T10:13:03.208074+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46858292398
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 22c05def300be09cd9fdb773ddfe1249559ac3b9 (atomic ledger/results publication)
**Ledger generation:** 2714 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XDG/USD | 0.0589021 | 68.541 | 54.733 | +0.38% | -0.24% | 7.40x | 0.1 | 2026-12-02T10:12:56.803572+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 2 | PIEVERSE/USD | 3.0387 | 67.802 | 75.910 | +7.06% | -0.90% | 0.64x | 19.4 | 2026-12-02T10:12:56.803572+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 3 | TRX/USD | 0.292902 | 64.987 | 50.443 | +1.61% | -0.09% | 3.56x | 0.0 | 2026-12-02T10:12:56.803572+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 4 | QNT/USD | 148.63 | 58.542 | 63.872 | +3.65% | -0.41% | 0.67x | 0.7 | 2026-12-02T10:12:56.803572+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 5 | PONS/USD | 0.1196 | 51.363 | 46.099 | +3.37% | +0.42% | 1.32x | 16.7 | 2026-12-02T10:12:56.803572+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 6 | PEAQ/USD | 0.02348 | 41.128 | 31.661 | +0.43% | +0.08% | 1.90x | 4.2 | 2026-12-02T10:12:56.803572+00:00 | Not calibrated | MODERATE 56/100 | HIGH 67/100 | Watch | WATCH |
| 7 | XAUT/USD | 3617.1 | 36.734 | 38.095 | +0.77% | +0.02% | 0.85x | 0.3 | 2026-12-02T10:12:56.803572+00:00 | Not calibrated | WEAK 38/100 | HIGH 67/100 | Watch | WATCH |
| 8 | SENT/USD | 0.025875 | 35.393 | 33.704 | +0.90% | +0.23% | 1.05x | 7.0 | 2026-12-02T10:12:56.803572+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 9 | CT/USD | 0.1391 | 31.853 | 44.318 | +3.42% | -1.20% | 0.36x | 21.6 | 2026-12-02T10:12:56.803572+00:00 | Not calibrated | WEAK 11/100 | EXTREME 100/100 | Do nothing | WATCH |
| 10 | CC/USD | 0.07525 | 28.371 | 33.176 | +0.32% | -0.17% | 0.61x | 6.6 | 2026-12-02T10:12:56.803572+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PIEVERSE/USD | 75.910 | 3.0387 | -0.90% | 0.64x |
| 2 | QNT/USD | 63.872 | 148.63 | -0.41% | 0.67x |
| 3 | XDG/USD | 54.733 | 0.0589021 | -0.24% | 7.40x |
| 4 | TRX/USD | 50.443 | 0.292902 | -0.09% | 3.56x |
| 5 | PONS/USD | 46.099 | 0.1196 | +0.42% | 1.32x |
| 6 | CT/USD | 44.318 | 0.1391 | -1.20% | 0.36x |
| 7 | XAUT/USD | 38.095 | 3617.1 | +0.02% | 0.85x |
| 8 | SENT/USD | 33.704 | 0.025875 | +0.23% | 1.05x |
| 9 | CC/USD | 33.176 | 0.07525 | -0.17% | 0.61x |
| 10 | PEAQ/USD | 31.661 | 0.02348 | +0.08% | 1.90x |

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

- Persisted scans: 2714; predictions: 24655; observations: 1645590.
- Matured sampled outcomes across 1/6/24/48h: 67265; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 298 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 14; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46858292398 · **Generation:** 2714 · **Legacy run:** 46858292398
**Main quote time:** 2026-12-02T10:13:03.208074+00:00 · **Legacy report time:** 2026-12-02T10:14:05.209147+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD | 0.0589021 | 68.54 | -0.24% | 7.40x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 2 | PIEVERSE/USD | 3.0387 | 67.80 | -0.90% | 0.64x | WEAK 34/100 | VERY_HIGH 82/100 | Do nothing |
| 3 | TRX/USD | 0.292902 | 64.99 | -0.09% | 3.56x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 4 | QNT/USD | 148.63 | 58.54 | -0.41% | 0.67x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 5 | PONS/USD ⭐ | 0.1196 | 51.36 | +0.42% | 1.32x | STRONG 76/100 | VERY_HIGH 73/100 | Watch |
| 6 | PEAQ/USD | 0.02348 | 41.13 | +0.08% | 1.90x | MODERATE 56/100 | HIGH 67/100 | Watch |
| 7 | XAUT/USD | 3617.1 | 36.73 | +0.02% | 0.85x | WEAK 38/100 | HIGH 67/100 | Watch |
| 8 | SENT/USD | 0.025875 | 35.39 | +0.23% | 1.05x | MODERATE 53/100 | VERY_HIGH 74/100 | Watch |
| 9 | CT/USD | 0.1391 | 31.85 | -1.20% | 0.36x | WEAK 11/100 | EXTREME 100/100 | Do nothing |
| 10 | CC/USD | 0.07525 | 28.37 | -0.17% | 0.61x | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00959 | 85.65 | +1.15% | 2.20x | 10813 | STRONG 93/100 | HIGH 61/100 | Consider small entry |
| 2 | PONS/USD ⭐ | 0.1197 | 61.93 | +0.42% | 1.32x | 2089 | STRONG 86/100 | HIGH 67/100 | Watch |

**Same-run overlap:** PONS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
