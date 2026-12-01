# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T16:02:45.437295+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46685756494
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 81a00a69d7fa40584a107d702e45942496ff12d7 (atomic ledger/results publication)
**Ledger generation:** 2607 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PUMP/USD | 0.002949 | 108.039 | 86.368 | +5.21% | +1.33% | 2.79x | 10.2 | 2026-12-01T16:02:38.432204+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | SKY/USD | 0.05331 | 86.547 | 75.567 | +6.98% | +0.53% | 1.83x | 11.3 | 2026-12-01T16:02:38.432204+00:00 | Not calibrated | STRONG 83/100 | HIGH 66/100 | Consider small entry | WATCH |
| 3 | NEAR/USD | 3.2447 | 78.159 | 76.452 | +3.42% | +0.61% | 0.86x | 4.9 | 2026-12-01T16:02:38.432204+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 4 | XTEN/USD | 0.147 | 77.786 | 79.550 | +10.61% | -0.88% | 1.27x | 40.9 | 2026-12-01T16:02:38.432204+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 83/100 | Do nothing | WATCH |
| 5 | ENA/USD | 0.109 | 77.375 | 76.286 | +5.01% | +0.46% | 0.88x | 18.4 | 2026-12-01T16:02:38.432204+00:00 | Not calibrated | MODERATE 64/100 | HIGH 68/100 | Watch | WATCH |
| 6 | ADA/USD | 0.150929 | 74.864 | 66.323 | +2.55% | +0.48% | 1.62x | 5.3 | 2026-12-01T16:02:38.432204+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | XLM/USD | 0.126592 | 70.697 | 66.507 | +2.00% | +0.33% | 1.26x | 3.6 | 2026-12-01T16:02:38.432204+00:00 | Not calibrated | STRONG 70/100 | HIGH 55/100 | Watch | WATCH |
| 8 | XBT/USD | 60993.6 | 69.704 | 72.106 | +2.44% | +0.29% | 0.62x | 0.0 | 2026-12-01T16:02:38.432204+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | SUI/USD | 0.6805 | 68.451 | 66.085 | +1.69% | +0.49% | 0.99x | 1.5 | 2026-12-01T16:02:38.432204+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 10 | XRP/USD | 0.95637 | 64.166 | 65.552 | +1.54% | +0.28% | 0.72x | 0.4 | 2026-12-01T16:02:38.432204+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | VVV/USD | 25.071 | 63.797 | 72.793 | +2.86% | -0.06% | 0.13x | 4.4 | 2026-12-01T16:02:38.432204+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | ETH/USD | 1698.08 | 61.928 | 69.530 | +2.08% | +0.11% | 0.18x | 0.1 | 2026-12-01T16:02:38.432204+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PUMP/USD | 86.368 | 0.002949 | +1.33% | 2.79x |
| 2 | XTEN/USD | 79.550 | 0.147 | -0.88% | 1.27x |
| 3 | NEAR/USD | 76.452 | 3.2447 | +0.61% | 0.86x |
| 4 | ENA/USD | 76.286 | 0.109 | +0.46% | 0.88x |
| 5 | SKY/USD | 75.567 | 0.05331 | +0.53% | 1.83x |
| 6 | VVV/USD | 72.793 | 25.071 | -0.06% | 0.13x |
| 7 | XBT/USD | 72.106 | 60993.6 | +0.29% | 0.62x |
| 8 | ETH/USD | 69.530 | 1698.08 | +0.11% | 0.18x |
| 9 | XLM/USD | 66.507 | 0.126592 | +0.33% | 1.26x |
| 10 | ADA/USD | 66.323 | 0.150929 | +0.48% | 1.62x |
| 11 | SUI/USD | 66.085 | 0.6805 | +0.49% | 0.99x |
| 12 | XRP/USD | 65.552 | 0.95637 | +0.28% | 0.72x |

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

- Persisted scans: 2607; predictions: 23480; observations: 1580214.
- Matured sampled outcomes across 1/6/24/48h: 62460; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 204 (sampled only; not a success-rate estimate).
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

**Writer:** 46685756494 · **Generation:** 2607 · **Legacy run:** 46685756494
**Main quote time:** 2026-12-01T16:02:45.437295+00:00 · **Legacy report time:** 2026-12-01T16:03:54.140317+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD ⭐ | 0.002949 | 108.04 | +1.33% | 2.79x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | SKY/USD ⭐ | 0.05331 | 86.55 | +0.53% | 1.83x | STRONG 93/100 | HIGH 66/100 | Consider small entry |
| 3 | NEAR/USD | 3.2447 | 78.16 | +0.61% | 0.86x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 4 | XTEN/USD | 0.147 | 77.79 | -0.88% | 1.27x | WEAK 34/100 | VERY_HIGH 83/100 | Do nothing |
| 5 | ENA/USD | 0.109 | 77.37 | +0.46% | 0.88x | MODERATE 64/100 | HIGH 68/100 | Watch |
| 6 | ADA/USD ⭐ | 0.150929 | 74.86 | +0.48% | 1.62x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 7 | XLM/USD | 0.126592 | 70.70 | +0.33% | 1.26x | STRONG 70/100 | HIGH 55/100 | Watch |
| 8 | XBT/USD | 60993.6 | 69.70 | +0.29% | 0.62x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 9 | SUI/USD | 0.6805 | 68.45 | +0.49% | 0.99x | MODERATE 64/100 | HIGH 62/100 | Watch |
| 10 | XRP/USD | 0.95637 | 64.17 | +0.28% | 0.72x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 11 | VVV/USD | 25.071 | 63.80 | -0.06% | 0.13x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 12 | ETH/USD | 1698.08 | 61.93 | +0.11% | 0.18x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD ⭐ | 0.002953 | 96.17 | +1.33% | 2.79x | 8296 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | CC/USD | 0.07768 | 84.24 | +0.57% | 1.98x | 4039 | STRONG 87/100 | HIGH 60/100 | Consider small entry |
| 3 | SKY/USD ⭐ | 0.05333 | 78.63 | +0.53% | 1.83x | 6478 | STRONG 89/100 | HIGH 66/100 | Consider small entry |
| 4 | ADA/USD ⭐ | 0.151369 | 77.70 | +0.48% | 1.62x | 8183 | STRONG 94/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** PUMP/USD, SKY/USD, ADA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
