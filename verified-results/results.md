# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T14:10:06.140472+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46898434554
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 0d6248b5c22933b1608dcd267488430cf3c00108 (atomic ledger/results publication)
**Ledger generation:** 2737 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | RARE/USD | 0.01142 | 85.826 | 59.178 | +10.02% | +2.33% | 4.15x | 35.0 | 2026-12-02T14:09:57.994630+00:00 | Not calibrated | STRONG 83/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 2 | MON/USD | 0.00896 | 69.488 | 65.101 | +3.94% | +1.37% | 0.75x | 11.2 | 2026-12-02T14:09:57.994630+00:00 | Not calibrated | MODERATE 60/100 | HIGH 68/100 | Watch | WATCH |
| 3 | BLESS/USD | 0.016523 | 66.306 | 56.098 | +4.83% | +2.75% | 0.65x | 33.7 | 2026-12-02T14:09:57.994630+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 4 | TRX/USD | 0.292792 | 64.674 | 50.504 | +1.57% | -0.17% | 4.00x | 0.0 | 2026-12-02T14:09:57.994630+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 5 | ADA/USD | 0.148626 | 60.195 | 47.515 | +0.26% | -0.46% | 3.11x | 5.7 | 2026-12-02T14:09:57.994630+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 6 | QNT/USD | 148.92 | 59.202 | 61.904 | +3.85% | -0.53% | 1.00x | 7.4 | 2026-12-02T14:09:57.994630+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 7 | BILL/USD | 0.004453 | 58.676 | 57.261 | +4.43% | +0.23% | 1.03x | 9.0 | 2026-12-02T14:09:57.994630+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 8 | ZEUS/USD | 0.00538 | 57.425 | 63.978 | +6.75% | -1.98% | 1.33x | 37.1 | 2026-12-02T14:09:57.994630+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 9 | SPACE/USD | 0.006438 | 56.791 | 62.604 | +5.23% | +0.54% | 0.15x | 10.9 | 2026-12-02T14:09:57.994630+00:00 | Not calibrated | MODERATE 53/100 | EXTREME 88/100 | Do nothing | WATCH |
| 10 | ETH/USD | 1668.88 | 53.382 | 58.016 | +0.44% | -0.24% | 0.65x | 0.1 | 2026-12-02T14:09:57.994630+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | SENT/USD | 0.02688 | 52.835 | 59.458 | +4.82% | -2.43% | 1.56x | 11.2 | 2026-12-02T14:09:57.994630+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 83/100 | Do nothing | WATCH |
| 12 | TREAD/USD | 1.454 | 52.802 | 46.553 | +2.26% | -0.58% | 1.92x | 0.7 | 2026-12-02T14:09:57.994630+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 73/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 65.101 | 0.00896 | +1.37% | 0.75x |
| 2 | ZEUS/USD | 63.978 | 0.00538 | -1.98% | 1.33x |
| 3 | SPACE/USD | 62.604 | 0.006438 | +0.54% | 0.15x |
| 4 | QNT/USD | 61.904 | 148.92 | -0.53% | 1.00x |
| 5 | SENT/USD | 59.458 | 0.02688 | -2.43% | 1.56x |
| 6 | RARE/USD | 59.178 | 0.01142 | +2.33% | 4.15x |
| 7 | ETH/USD | 58.016 | 1668.88 | -0.24% | 0.65x |
| 8 | BILL/USD | 57.261 | 0.004453 | +0.23% | 1.03x |
| 9 | BLESS/USD | 56.098 | 0.016523 | +2.75% | 0.65x |
| 10 | TRX/USD | 50.504 | 0.292792 | -0.17% | 4.00x |
| 11 | ADA/USD | 47.515 | 0.148626 | -0.46% | 3.11x |
| 12 | TREAD/USD | 46.553 | 1.454 | -0.58% | 1.92x |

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

- Persisted scans: 2737; predictions: 24910; observations: 1659643.
- Matured sampled outcomes across 1/6/24/48h: 68326; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 318 (sampled only; not a success-rate estimate).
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

**Writer:** 46898434554 · **Generation:** 2737 · **Legacy run:** 46898434554
**Main quote time:** 2026-12-02T14:10:06.140472+00:00 · **Legacy report time:** 2026-12-02T14:11:20.576989+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | RARE/USD ⭐ | 0.01142 | 85.83 | +2.33% | 4.15x | STRONG 93/100 | VERY_HIGH 72/100 | Watch |
| 2 | MON/USD | 0.00896 | 69.49 | +1.37% | 0.75x | MODERATE 60/100 | HIGH 68/100 | Watch |
| 3 | BLESS/USD | 0.016523 | 66.31 | +2.75% | 0.65x | MODERATE 53/100 | VERY_HIGH 82/100 | Watch |
| 4 | TRX/USD | 0.292792 | 64.67 | -0.17% | 4.00x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 5 | ADA/USD | 0.148626 | 60.19 | -0.46% | 3.11x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 6 | QNT/USD | 148.92 | 59.20 | -0.53% | 1.00x | WEAK 35/100 | HIGH 68/100 | Watch |
| 7 | BILL/USD ⭐ | 0.004453 | 58.68 | +0.23% | 1.03x | STRONG 74/100 | VERY_HIGH 74/100 | Watch |
| 8 | ZEUS/USD | 0.00538 | 57.42 | -1.98% | 1.33x | WEAK 34/100 | VERY_HIGH 77/100 | Do nothing |
| 9 | SPACE/USD | 0.006438 | 56.79 | +0.54% | 0.15x | MODERATE 53/100 | EXTREME 88/100 | Do nothing |
| 10 | ETH/USD | 1668.88 | 53.38 | -0.24% | 0.65x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | SENT/USD | 0.02688 | 52.84 | -2.43% | 1.56x | WEAK 41/100 | VERY_HIGH 83/100 | Do nothing |
| 12 | TREAD/USD | 1.454 | 52.80 | -0.58% | 1.92x | MODERATE 46/100 | VERY_HIGH 73/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | RARE/USD ⭐ | 0.01153 | 86.02 | +2.33% | 4.15x | 7551 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | BILL/USD ⭐ | 0.004437 | 65.59 | +0.23% | 1.03x | 1963 | STRONG 73/100 | VERY_HIGH 80/100 | Watch |

**Same-run overlap:** RARE/USD, BILL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
