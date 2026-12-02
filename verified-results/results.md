# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T10:24:00.345739+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46859993860
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 44315d4dc5800813aa8af615bdf6a8873dfeecb3 (atomic ledger/results publication)
**Ledger generation:** 2715 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00942 | 67.186 | 76.728 | +9.28% | -3.84% | 1.97x | 21.3 | 2026-12-02T10:23:51.965744+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 2 | TRX/USD | 0.292794 | 62.182 | 50.178 | +1.57% | -0.12% | 2.26x | 0.0 | 2026-12-02T10:23:51.965744+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 3 | QNT/USD | 148.09 | 51.529 | 59.159 | +3.27% | +0.01% | 0.23x | 4.7 | 2026-12-02T10:23:51.965744+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | XDG/USD | 0.0588973 | 51.439 | 54.574 | +0.37% | -0.24% | 0.81x | 0.3 | 2026-12-02T10:23:51.965744+00:00 | Not calibrated | WEAK 31/100 | HIGH 68/100 | Do nothing | WATCH |
| 5 | PIEVERSE/USD | 2.992 | 45.387 | 64.859 | +5.42% | -2.00% | 0.05x | 27.1 | 2026-12-02T10:23:51.965744+00:00 | Not calibrated | WEAK 18/100 | EXTREME 92/100 | Do nothing | WATCH |
| 6 | PONS/USD | 0.1193 | 43.505 | 48.435 | +3.11% | -0.33% | 0.67x | 8.4 | 2026-12-02T10:23:51.965744+00:00 | Not calibrated | WEAK 27/100 | EXTREME 88/100 | Do nothing | WATCH |
| 7 | XAUT/USD | 3616.8 | 31.204 | 38.039 | +0.77% | -0.02% | 0.33x | 0.3 | 2026-12-02T10:23:51.965744+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 76.728 | 0.00942 | -3.84% | 1.97x |
| 2 | PIEVERSE/USD | 64.859 | 2.992 | -2.00% | 0.05x |
| 3 | QNT/USD | 59.159 | 148.09 | +0.01% | 0.23x |
| 4 | XDG/USD | 54.574 | 0.0588973 | -0.24% | 0.81x |
| 5 | TRX/USD | 50.178 | 0.292794 | -0.12% | 2.26x |
| 6 | PONS/USD | 48.435 | 0.1193 | -0.33% | 0.67x |
| 7 | XAUT/USD | 38.039 | 3616.8 | -0.02% | 0.33x |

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

- Persisted scans: 2715; predictions: 24662; observations: 1646201.
- Matured sampled outcomes across 1/6/24/48h: 67311; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 299 (sampled only; not a success-rate estimate).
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

**Writer:** 46859993860 · **Generation:** 2715 · **Legacy run:** 46859993860
**Main quote time:** 2026-12-02T10:24:00.345739+00:00 · **Legacy report time:** 2026-12-02T10:25:14.647124+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00942 | 67.19 | -3.84% | 1.97x | WEAK 44/100 | VERY_HIGH 77/100 | Do nothing |
| 2 | TRX/USD | 0.292794 | 62.18 | -0.12% | 2.26x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 3 | QNT/USD | 148.09 | 51.53 | +0.01% | 0.23x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 4 | XDG/USD | 0.0588973 | 51.44 | -0.24% | 0.81x | WEAK 31/100 | HIGH 68/100 | Do nothing |
| 5 | PIEVERSE/USD | 2.992 | 45.39 | -2.00% | 0.05x | WEAK 18/100 | EXTREME 92/100 | Do nothing |
| 6 | PONS/USD | 0.1193 | 43.50 | -0.33% | 0.67x | WEAK 27/100 | EXTREME 88/100 | Do nothing |
| 7 | XAUT/USD | 3616.8 | 31.20 | -0.02% | 0.33x | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
