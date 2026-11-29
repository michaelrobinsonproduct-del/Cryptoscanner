# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T01:28:18.526996+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46211046712
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 9cabb6d76003dc1864eed68ee7f7a60a0cb74bc4 (atomic ledger/results publication)
**Ledger generation:** 2233 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 16.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05398 | 73.066 | 66.100 | +2.51% | +0.92% | 1.24x | 11.1 | 2026-11-29T01:28:14.424528+00:00 | Not calibrated | MODERATE 67/100 | HIGH 68/100 | Watch | WATCH |
| 2 | PEPE/USD | 3.41e-06 | 64.950 | 45.816 | +1.01% | +0.83% | 126.37x | 5.9 | 2026-11-29T01:28:14.424528+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 3 | LTC/USD | 43.96 | 64.804 | 50.502 | +0.43% | +0.09% | 2.38x | 2.3 | 2026-11-29T01:28:14.424528+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 4 | TRUMP/USD | 0.757 | 48.999 | 36.037 | +0.26% | +0.80% | 1.90x | 13.2 | 2026-11-29T01:28:14.424528+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 5 | SYRUP/USD | 0.06568 | 43.289 | 26.922 | +0.38% | +0.27% | 4.85x | 13.7 | 2026-11-29T01:28:14.424528+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 6 | ONDO/USD | 0.29184 | 37.231 | 46.123 | +1.95% | -0.99% | 0.61x | 5.8 | 2026-11-29T01:28:14.424528+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 7 | TON/USD | 0.958 | 23.817 | 28.847 | +0.31% | +0.31% | 0.34x | 10.4 | 2026-11-29T01:28:14.424528+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 81/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 66.100 | 0.05398 | +0.92% | 1.24x |
| 2 | LTC/USD | 50.502 | 43.96 | +0.09% | 2.38x |
| 3 | ONDO/USD | 46.123 | 0.29184 | -0.99% | 0.61x |
| 4 | PEPE/USD | 45.816 | 3.41e-06 | +0.83% | 126.37x |
| 5 | TRUMP/USD | 36.037 | 0.757 | +0.80% | 1.90x |
| 6 | TON/USD | 28.847 | 0.958 | +0.31% | 0.34x |
| 7 | SYRUP/USD | 26.922 | 0.06568 | +0.27% | 4.85x |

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

- Persisted scans: 2233; predictions: 19619; observations: 1352332.
- Matured sampled outcomes across 1/6/24/48h: 48538; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 159 (sampled only; not a success-rate estimate).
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

**Writer:** 46211046712 · **Generation:** 2233 · **Legacy run:** 46211046712
**Main quote time:** 2026-11-29T01:28:18.526996+00:00 · **Legacy report time:** 2026-11-29T01:29:19.180085+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.05398 | 73.07 | +0.92% | 1.24x | STRONG 77/100 | HIGH 68/100 | Watch |
| 2 | PEPE/USD ⭐ | 3.41e-06 | 64.95 | +0.83% | 126.37x | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 3 | LTC/USD ⭐ | 43.96 | 64.80 | +0.09% | 2.38x | STRONG 87/100 | HIGH 55/100 | Watch |
| 4 | TRUMP/USD ⭐ | 0.757 | 49.00 | +0.80% | 1.90x | STRONG 74/100 | HIGH 61/100 | Watch |
| 5 | SYRUP/USD ⭐ | 0.06568 | 43.29 | +0.27% | 4.85x | STRONG 82/100 | VERY_HIGH 73/100 | Watch |
| 6 | ONDO/USD | 0.29184 | 37.23 | -0.99% | 0.61x | WEAK 24/100 | VERY_HIGH 81/100 | Do nothing |
| 7 | TON/USD | 0.958 | 23.82 | +0.31% | 0.34x | WEAK 37/100 | VERY_HIGH 81/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.05398 | 81.59 | +0.92% | 1.24x | 17413 | STRONG 86/100 | HIGH 62/100 | Watch |
| 2 | LTC/USD ⭐ | 43.94 | 54.07 | +0.09% | 2.38x | 11040 | STRONG 82/100 | HIGH 55/100 | Watch |
| 3 | PEPE/USD ⭐ | 3.41e-06 | 51.59 | +0.83% | 126.37x | 5152 | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 4 | TRUMP/USD ⭐ | 0.757 | 37.64 | +0.80% | 1.90x | 7827 | MODERATE 69/100 | HIGH 61/100 | Watch |
| 5 | SYRUP/USD ⭐ | 0.06568 | 29.01 | +0.27% | 4.85x | 1794 | STRONG 75/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** NIGHT/USD, PEPE/USD, LTC/USD, TRUMP/USD, SYRUP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
