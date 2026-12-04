# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T00:19:51.928560+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47234573989
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 58ed8da0dda9b04a6edf9c08667458434cebf966 (atomic ledger/results publication)
**Ledger generation:** 2927 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.03442 | 66.441 | 54.101 | +0.70% | +1.17% | 1.65x | 11.6 | 2026-12-04T00:19:43.948894+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XAUT/USD | 3716.8 | 62.884 | 50.961 | +0.26% | +0.18% | 2.10x | 0.3 | 2026-12-04T00:19:43.948894+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 3 | XMR/USD | 358.51 | 55.954 | 56.854 | +0.32% | +0.32% | 0.75x | 0.8 | 2026-12-04T00:19:43.948894+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 4 | XDG/USD | 0.0565675 | 49.497 | 57.190 | +0.41% | +0.36% | 0.05x | 1.3 | 2026-12-04T00:19:43.948894+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | LINK/USD | 8.61365 | 47.225 | 54.267 | +0.33% | +0.12% | 0.23x | 6.0 | 2026-12-04T00:19:43.948894+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | BILL/USD | 0.004425 | 34.677 | 34.587 | +0.55% | +0.39% | 0.82x | 11.3 | 2026-12-04T00:19:43.948894+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | TRUMP/USD | 0.8211 | 33.110 | 32.927 | +0.32% | +0.50% | 0.77x | 21.9 | 2026-12-04T00:19:43.948894+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 8 | PONS/USD | 0.1092 | 31.552 | 26.748 | +0.28% | +0.55% | 1.21x | 18.3 | 2026-12-04T00:19:43.948894+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 73/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XDG/USD | 57.190 | 0.0565675 | +0.36% | 0.05x |
| 2 | XMR/USD | 56.854 | 358.51 | +0.32% | 0.75x |
| 3 | LINK/USD | 54.267 | 8.61365 | +0.12% | 0.23x |
| 4 | STRK/USD | 54.101 | 0.03442 | +1.17% | 1.65x |
| 5 | XAUT/USD | 50.961 | 3716.8 | +0.18% | 2.10x |
| 6 | BILL/USD | 34.587 | 0.004425 | +0.39% | 0.82x |
| 7 | TRUMP/USD | 32.927 | 0.8211 | +0.50% | 0.77x |
| 8 | PONS/USD | 26.748 | 0.1092 | +0.55% | 1.21x |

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

- Persisted scans: 2927; predictions: 26801; observations: 1775504.
- Matured sampled outcomes across 1/6/24/48h: 73831; gap abstentions: 28762. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 398 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 16; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47234573989 · **Generation:** 2927 · **Legacy run:** 47234573989
**Main quote time:** 2026-12-04T00:19:51.928560+00:00 · **Legacy report time:** 2026-12-04T00:20:41.477261+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.03442 | 66.44 | +1.17% | 1.65x | STRONG 73/100 | HIGH 61/100 | Watch |
| 2 | XAUT/USD ⭐ | 3716.8 | 62.88 | +0.18% | 2.10x | STRONG 86/100 | HIGH 55/100 | Watch |
| 3 | XMR/USD | 358.51 | 55.95 | +0.32% | 0.75x | MODERATE 58/100 | HIGH 62/100 | Watch |
| 4 | XDG/USD | 0.0565675 | 49.50 | +0.36% | 0.05x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 5 | LINK/USD | 8.61365 | 47.23 | +0.12% | 0.23x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |
| 6 | BILL/USD | 0.004425 | 34.68 | +0.39% | 0.82x | WEAK 42/100 | VERY_HIGH 73/100 | Watch |
| 7 | TRUMP/USD | 0.8211 | 33.11 | +0.50% | 0.77x | WEAK 37/100 | VERY_HIGH 74/100 | Watch |
| 8 | PONS/USD | 0.1092 | 31.55 | +0.55% | 1.21x | MODERATE 46/100 | VERY_HIGH 73/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XAUT/USD ⭐ | 3716.8 | 57.04 | +0.16% | 2.36x | 6837 | STRONG 84/100 | HIGH 55/100 | Watch |
| 2 | LTC/USD | 40.19 | 54.33 | +0.07% | 1.95x | 20763 | MODERATE 62/100 | HIGH 55/100 | Watch |
| 3 | PEPE/USD | 3.32e-06 | 43.66 | +0.15% | 1.36x | 11468 | MODERATE 57/100 | HIGH 55/100 | Watch |

**Same-run overlap:** XAUT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
