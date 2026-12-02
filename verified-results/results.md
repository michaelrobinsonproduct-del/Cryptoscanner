# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T17:26:19.757919+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46932840255
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 34234c3680ed5a6cedfa257c1f1dc88568b0782a (atomic ledger/results publication)
**Ledger generation:** 2757 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | BILL/USD | 0.004737 | 68.295 | 71.100 | +11.09% | -1.52% | 1.48x | 10.5 | 2026-12-02T17:26:11.637264+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 83/100 | Do nothing | WATCH |
| 2 | SENT/USD | 0.026803 | 66.750 | 61.568 | +4.52% | -0.13% | 1.58x | 3.0 | 2026-12-02T17:26:11.637264+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | TRX/USD | 0.290878 | 60.176 | 45.463 | +0.90% | -0.06% | 4.24x | 1.4 | 2026-12-02T17:26:11.637264+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 4 | TAO/USD | 182.5989 | 60.071 | 48.778 | +0.53% | -0.33% | 2.29x | 8.7 | 2026-12-02T17:26:11.637264+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 5 | RARE/USD | 0.01104 | 59.587 | 67.421 | +6.36% | +0.00% | 0.22x | 18.1 | 2026-12-02T17:26:11.637264+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 6 | SPACE/USD | 0.006779 | 57.303 | 72.266 | +10.80% | -2.70% | 0.86x | 8.9 | 2026-12-02T17:26:11.637264+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 7 | XAUT/USD | 3631.3 | 56.256 | 41.284 | +1.17% | -0.01% | 5.04x | 0.3 | 2026-12-02T17:26:11.637264+00:00 | Not calibrated | MODERATE 58/100 | HIGH 66/100 | Watch | WATCH |
| 8 | USELESS/USD | 0.09697 | 55.848 | 58.786 | +4.87% | -1.06% | 1.24x | 23.7 | 2026-12-02T17:26:11.637264+00:00 | Not calibrated | WEAK 28/100 | EXTREME 89/100 | Do nothing | WATCH |
| 9 | CC/USD | 0.07738 | 54.293 | 52.453 | +3.16% | -0.10% | 1.24x | 10.3 | 2026-12-02T17:26:11.637264+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 10 | MON/USD | 0.00889 | 47.536 | 54.713 | +3.13% | +0.00% | 0.28x | 22.5 | 2026-12-02T17:26:11.637264+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 11 | QNT/USD | 147.23 | 47.147 | 54.878 | +2.67% | -0.40% | 0.43x | 6.1 | 2026-12-02T17:26:11.637264+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | LINK/USD | 8.92796 | 43.552 | 46.975 | +0.25% | -0.06% | 0.69x | 4.1 | 2026-12-02T17:26:11.637264+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SPACE/USD | 72.266 | 0.006779 | -2.70% | 0.86x |
| 2 | BILL/USD | 71.100 | 0.004737 | -1.52% | 1.48x |
| 3 | RARE/USD | 67.421 | 0.01104 | +0.00% | 0.22x |
| 4 | SENT/USD | 61.568 | 0.026803 | -0.13% | 1.58x |
| 5 | USELESS/USD | 58.786 | 0.09697 | -1.06% | 1.24x |
| 6 | QNT/USD | 54.878 | 147.23 | -0.40% | 0.43x |
| 7 | MON/USD | 54.713 | 0.00889 | +0.00% | 0.28x |
| 8 | CC/USD | 52.453 | 0.07738 | -0.10% | 1.24x |
| 9 | TAO/USD | 48.778 | 182.5989 | -0.33% | 2.29x |
| 10 | LINK/USD | 46.975 | 8.92796 | -0.06% | 0.69x |
| 11 | TRX/USD | 45.463 | 0.290878 | -0.06% | 4.24x |
| 12 | XAUT/USD | 41.284 | 3631.3 | -0.01% | 5.04x |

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

- Persisted scans: 2757; predictions: 25150; observations: 1671859.
- Matured sampled outcomes across 1/6/24/48h: 69171; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 327 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46932840255 · **Generation:** 2757 · **Legacy run:** 46932840255
**Main quote time:** 2026-12-02T17:26:19.757919+00:00 · **Legacy report time:** 2026-12-02T17:27:21.539367+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | BILL/USD | 0.004737 | 68.30 | -1.52% | 1.48x | MODERATE 49/100 | VERY_HIGH 83/100 | Do nothing |
| 2 | SENT/USD | 0.026803 | 66.75 | -0.13% | 1.58x | MODERATE 53/100 | VERY_HIGH 73/100 | Watch |
| 3 | TRX/USD | 0.290878 | 60.18 | -0.06% | 4.24x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 4 | TAO/USD | 182.5989 | 60.07 | -0.33% | 2.29x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 5 | RARE/USD | 0.01104 | 59.59 | +0.00% | 0.22x | MODERATE 45/100 | VERY_HIGH 81/100 | Watch |
| 6 | SPACE/USD | 0.006779 | 57.30 | -2.70% | 0.86x | WEAK 34/100 | VERY_HIGH 77/100 | Do nothing |
| 7 | XAUT/USD | 3631.3 | 56.26 | -0.01% | 5.04x | MODERATE 58/100 | HIGH 66/100 | Watch |
| 8 | USELESS/USD | 0.09697 | 55.85 | -1.06% | 1.24x | WEAK 28/100 | EXTREME 89/100 | Do nothing |
| 9 | CC/USD | 0.07738 | 54.29 | -0.10% | 1.24x | WEAK 32/100 | VERY_HIGH 79/100 | Do nothing |
| 10 | MON/USD | 0.00889 | 47.54 | +0.00% | 0.28x | WEAK 34/100 | VERY_HIGH 82/100 | Do nothing |
| 11 | QNT/USD | 147.23 | 47.15 | -0.40% | 0.43x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | LINK/USD | 8.92796 | 43.55 | -0.06% | 0.69x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |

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
