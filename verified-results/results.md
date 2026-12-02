# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T15:43:07.476659+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46917281714
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 22328534760f6f5fd5b210dc18a95053d1d62a54 (atomic ledger/results publication)
**Ledger generation:** 2746 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | QNT/USD | 148.41 | 64.531 | 60.865 | +3.49% | +0.68% | 1.03x | 5.4 | 2026-12-02T15:43:00.698035+00:00 | Not calibrated | MODERATE 67/100 | HIGH 62/100 | Watch | WATCH |
| 2 | PNUT/USD | 0.02867 | 61.121 | 49.405 | +3.65% | -0.66% | 4.39x | 14.0 | 2026-12-02T15:43:00.698035+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 3 | SENT/USD | 0.026948 | 59.379 | 66.894 | +5.08% | +0.09% | 0.20x | 0.4 | 2026-12-02T15:43:00.698035+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 4 | MON/USD | 0.00882 | 56.260 | 54.196 | +2.32% | +0.00% | 1.21x | 11.4 | 2026-12-02T15:43:00.698035+00:00 | Not calibrated | MODERATE 48/100 | HIGH 68/100 | Watch | WATCH |
| 5 | CC/USD | 0.07762 | 54.574 | 56.746 | +3.48% | +0.26% | 0.65x | 6.4 | 2026-12-02T15:43:00.698035+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 6 | BILL/USD | 0.004462 | 54.404 | 58.878 | +4.64% | -0.62% | 0.86x | 9.0 | 2026-12-02T15:43:00.698035+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 7 | ICP/USD | 1.958 | 52.758 | 36.735 | +0.82% | +0.20% | 3.28x | 10.2 | 2026-12-02T15:43:00.698035+00:00 | Not calibrated | STRONG 76/100 | HIGH 66/100 | Watch | WATCH |
| 8 | FIL/USD | 0.5294 | 45.768 | 48.000 | +2.56% | -0.64% | 1.10x | 3.8 | 2026-12-02T15:43:00.698035+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 9 | ATOM/USD | 1.177 | 45.558 | 30.260 | +0.27% | +0.06% | 2.62x | 12.8 | 2026-12-02T15:43:00.698035+00:00 | Not calibrated | MODERATE 63/100 | HIGH 66/100 | Watch | WATCH |
| 10 | XAUT/USD | 3634.8 | 44.617 | 41.879 | +1.27% | -0.03% | 1.29x | 0.6 | 2026-12-02T15:43:00.698035+00:00 | Not calibrated | WEAK 32/100 | HIGH 66/100 | Do nothing | WATCH |
| 11 | TRX/USD | 0.292229 | 44.018 | 48.186 | +1.37% | +0.06% | 0.55x | 1.3 | 2026-12-02T15:43:00.698035+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | WIF/USD | 0.138 | 35.074 | 33.442 | +0.88% | -0.58% | 1.45x | 7.2 | 2026-12-02T15:43:00.698035+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 73/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SENT/USD | 66.894 | 0.026948 | +0.09% | 0.20x |
| 2 | QNT/USD | 60.865 | 148.41 | +0.68% | 1.03x |
| 3 | BILL/USD | 58.878 | 0.004462 | -0.62% | 0.86x |
| 4 | CC/USD | 56.746 | 0.07762 | +0.26% | 0.65x |
| 5 | MON/USD | 54.196 | 0.00882 | +0.00% | 1.21x |
| 6 | PNUT/USD | 49.405 | 0.02867 | -0.66% | 4.39x |
| 7 | TRX/USD | 48.186 | 0.292229 | +0.06% | 0.55x |
| 8 | FIL/USD | 48.000 | 0.5294 | -0.64% | 1.10x |
| 9 | XAUT/USD | 41.879 | 3634.8 | -0.03% | 1.29x |
| 10 | ICP/USD | 36.735 | 1.958 | +0.20% | 3.28x |
| 11 | WIF/USD | 33.442 | 0.138 | -0.58% | 1.45x |
| 12 | ATOM/USD | 30.260 | 1.177 | +0.06% | 2.62x |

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

- Persisted scans: 2746; predictions: 25018; observations: 1665142.
- Matured sampled outcomes across 1/6/24/48h: 68746; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 327 (sampled only; not a success-rate estimate).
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

**Writer:** 46917281714 · **Generation:** 2746 · **Legacy run:** 46917281714
**Main quote time:** 2026-12-02T15:43:07.476659+00:00 · **Legacy report time:** 2026-12-02T15:44:07.813461+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | QNT/USD ⭐ | 148.41 | 64.53 | +0.68% | 1.03x | STRONG 77/100 | HIGH 62/100 | Watch |
| 2 | PNUT/USD | 0.02867 | 61.12 | -0.66% | 4.39x | MODERATE 56/100 | VERY_HIGH 79/100 | Watch |
| 3 | SENT/USD | 0.026948 | 59.38 | +0.09% | 0.20x | MODERATE 50/100 | VERY_HIGH 82/100 | Watch |
| 4 | MON/USD | 0.00882 | 56.26 | +0.00% | 1.21x | MODERATE 48/100 | HIGH 68/100 | Watch |
| 5 | CC/USD | 0.07762 | 54.57 | +0.26% | 0.65x | MODERATE 57/100 | VERY_HIGH 75/100 | Watch |
| 6 | BILL/USD | 0.004462 | 54.40 | -0.62% | 0.86x | WEAK 32/100 | VERY_HIGH 80/100 | Do nothing |
| 7 | ICP/USD | 1.958 | 52.76 | +0.20% | 3.28x | STRONG 76/100 | HIGH 66/100 | Watch |
| 8 | FIL/USD | 0.5294 | 45.77 | -0.64% | 1.10x | WEAK 33/100 | VERY_HIGH 73/100 | Do nothing |
| 9 | ATOM/USD | 1.177 | 45.56 | +0.06% | 2.62x | MODERATE 63/100 | HIGH 66/100 | Watch |
| 10 | XAUT/USD | 3634.8 | 44.62 | -0.03% | 1.29x | WEAK 32/100 | HIGH 66/100 | Do nothing |
| 11 | TRX/USD | 0.292229 | 44.02 | +0.06% | 0.55x | WEAK 42/100 | VERY_HIGH 70/100 | Watch |
| 12 | WIF/USD | 0.138 | 35.07 | -0.58% | 1.45x | WEAK 38/100 | VERY_HIGH 73/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | QNT/USD ⭐ | 148.4 | 71.45 | +0.68% | 1.03x | 6186 | STRONG 81/100 | HIGH 62/100 | Watch |

**Same-run overlap:** QNT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
