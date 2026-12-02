# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T10:43:59.634965+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46863392685
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** cd066d6b3a15a558698a5a3f2016dfc02c55abe4 (atomic ledger/results publication)
**Ledger generation:** 2717 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 34s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PIEVERSE/USD | 3.1631 | 94.900 | 73.507 | +11.44% | +6.16% | 0.64x | 25.4 | 2026-12-02T10:43:25.173435+00:00 | Not calibrated | MODERATE 67/100 | EXTREME 92/100 | Do nothing | WATCH |
| 2 | MON/USD | 0.00946 | 71.734 | 82.331 | +9.74% | -1.27% | 0.57x | 10.6 | 2026-12-02T10:43:25.173435+00:00 | Not calibrated | WEAK 36/100 | EXTREME 86/100 | Do nothing | WATCH |
| 3 | QNT/USD | 148.59 | 59.557 | 61.692 | +3.62% | +0.31% | 0.63x | 4.7 | 2026-12-02T10:43:25.173435+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | XAUT/USD | 3620.8 | 54.560 | 38.869 | +0.88% | +0.14% | 7.24x | 0.3 | 2026-12-02T10:43:25.173435+00:00 | Not calibrated | STRONG 72/100 | HIGH 60/100 | Watch | WATCH |
| 5 | SUSHI/USD | 0.1512 | 48.579 | 48.726 | +3.00% | +0.40% | 0.79x | 6.6 | 2026-12-02T10:43:25.173435+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 6 | SENT/USD | 0.02588 | 48.422 | 35.848 | +0.92% | -0.49% | 2.52x | 3.1 | 2026-12-02T10:43:25.173435+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | TRX/USD | 0.293242 | 45.158 | 50.805 | +1.72% | +0.13% | 0.37x | 1.1 | 2026-12-02T10:43:25.173435+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 82.331 | 0.00946 | -1.27% | 0.57x |
| 2 | PIEVERSE/USD | 73.507 | 3.1631 | +6.16% | 0.64x |
| 3 | QNT/USD | 61.692 | 148.59 | +0.31% | 0.63x |
| 4 | TRX/USD | 50.805 | 0.293242 | +0.13% | 0.37x |
| 5 | SUSHI/USD | 48.726 | 0.1512 | +0.40% | 0.79x |
| 6 | XAUT/USD | 38.869 | 3620.8 | +0.14% | 7.24x |
| 7 | SENT/USD | 35.848 | 0.02588 | -0.49% | 2.52x |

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

- Persisted scans: 2717; predictions: 24678; observations: 1647423.
- Matured sampled outcomes across 1/6/24/48h: 67403; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 302 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 17; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46863392685 · **Generation:** 2717 · **Legacy run:** 46863392685
**Main quote time:** 2026-12-02T10:43:59.634965+00:00 · **Legacy report time:** 2026-12-02T10:45:00.372003+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PIEVERSE/USD | 3.1631 | 94.90 | +6.16% | 0.64x | MODERATE 67/100 | EXTREME 92/100 | Do nothing |
| 2 | MON/USD | 0.00946 | 71.73 | -1.27% | 0.57x | WEAK 36/100 | EXTREME 86/100 | Do nothing |
| 3 | QNT/USD | 148.59 | 59.56 | +0.31% | 0.63x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 4 | XAUT/USD | 3620.8 | 54.56 | +0.14% | 7.24x | STRONG 72/100 | HIGH 60/100 | Watch |
| 5 | SUSHI/USD | 0.1512 | 48.58 | +0.40% | 0.79x | MODERATE 54/100 | VERY_HIGH 74/100 | Watch |
| 6 | SENT/USD | 0.02588 | 48.42 | -0.49% | 2.52x | MODERATE 54/100 | VERY_HIGH 73/100 | Watch |
| 7 | TRX/USD | 0.293242 | 45.16 | +0.13% | 0.37x | WEAK 43/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FIGHT/USD | 0.02771 | 90.71 | +1.99% | 1.42x | 11357 | STRONG 75/100 | VERY_HIGH 77/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
