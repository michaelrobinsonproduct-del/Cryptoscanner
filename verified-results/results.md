# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T11:27:04.214907+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52100671603
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c843e84eae29c55cdefb4a467821993f69ab132c (atomic ledger/results publication)
**Ledger generation:** 5567 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.06406 | 78.305 | 65.558 | +5.00% | -0.45% | 9.14x | 15.6 | 2026-12-27T11:26:55.901696+00:00 | Not calibrated | MODERATE 64/100 | HIGH 67/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.10932 | 75.268 | 58.478 | +2.98% | +0.36% | 86.34x | 7.3 | 2026-12-27T11:26:55.901696+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | UNI/USD | 4.6405 | 69.820 | 53.439 | +2.12% | +0.28% | 3.86x | 5.6 | 2026-12-27T11:26:55.901696+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.03909 | 68.230 | 51.819 | +1.96% | +0.28% | 5.35x | 2.6 | 2026-12-27T11:26:55.901696+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 5 | LTC/USD | 42.45 | 62.216 | 46.627 | +0.64% | +0.12% | 3.04x | 4.7 | 2026-12-27T11:26:55.901696+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 6 | SUI/USD | 0.575 | 60.097 | 46.977 | +0.84% | -0.17% | 2.40x | 1.7 | 2026-12-27T11:26:55.901696+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 7 | SOL/USD | 60.26 | 58.656 | 58.142 | +0.57% | -0.13% | 1.12x | 1.7 | 2026-12-27T11:26:55.901696+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 8 | ETH/USD | 1591.69 | 58.575 | 60.988 | +0.86% | -0.13% | 0.82x | 0.1 | 2026-12-27T11:26:55.901696+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 9 | XBT/USD | 49710 | 58.509 | 60.839 | +0.84% | -0.19% | 0.86x | 0.0 | 2026-12-27T11:26:55.901696+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 10 | CC/USD | 0.09066 | 45.811 | 34.046 | +0.42% | -0.65% | 7.34x | 5.5 | 2026-12-27T11:26:55.901696+00:00 | Not calibrated | MODERATE 53/100 | HIGH 66/100 | Watch | WATCH |
| 11 | BNB/USD | 468.9 | 38.513 | 35.013 | +0.49% | -0.13% | 1.42x | 1.9 | 2026-12-27T11:26:55.901696+00:00 | Not calibrated | WEAK 39/100 | HIGH 66/100 | Watch | WATCH |
| 12 | ICP/USD | 1.429 | 37.851 | 35.992 | +0.92% | -0.28% | 1.33x | 7.0 | 2026-12-27T11:26:55.901696+00:00 | Not calibrated | WEAK 39/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 65.558 | 0.06406 | -0.45% | 9.14x |
| 2 | ETH/USD | 60.988 | 1591.69 | -0.13% | 0.82x |
| 3 | XBT/USD | 60.839 | 49710 | -0.19% | 0.86x |
| 4 | ALGO/USD | 58.478 | 0.10932 | +0.36% | 86.34x |
| 5 | SOL/USD | 58.142 | 60.26 | -0.13% | 1.12x |
| 6 | UNI/USD | 53.439 | 4.6405 | +0.28% | 3.86x |
| 7 | NIGHT/USD | 51.819 | 0.03909 | +0.28% | 5.35x |
| 8 | SUI/USD | 46.977 | 0.575 | -0.17% | 2.40x |
| 9 | LTC/USD | 46.627 | 42.45 | +0.12% | 3.04x |
| 10 | ICP/USD | 35.992 | 1.429 | -0.28% | 1.33x |
| 11 | BNB/USD | 35.013 | 468.9 | -0.13% | 1.42x |
| 12 | CC/USD | 34.046 | 0.09066 | -0.65% | 7.34x |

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

- Persisted scans: 5567; predictions: 53680; observations: 3361763.
- Matured sampled outcomes across 1/6/24/48h: 162698; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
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

**Writer:** 52100671603 · **Generation:** 5567 · **Legacy run:** 52100671603
**Main quote time:** 2026-12-27T11:27:04.214907+00:00 · **Legacy report time:** 2026-12-27T11:27:31.111850+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.06406 | 78.30 | -0.45% | 9.14x | MODERATE 64/100 | HIGH 67/100 | Watch |
| 2 | ALGO/USD ⭐ | 0.10932 | 75.27 | +0.36% | 86.34x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | UNI/USD ⭐ | 4.6405 | 69.82 | +0.28% | 3.86x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | NIGHT/USD ⭐ | 0.03909 | 68.23 | +0.28% | 5.35x | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 5 | LTC/USD ⭐ | 42.45 | 62.22 | +0.12% | 3.04x | STRONG 86/100 | HIGH 55/100 | Watch |
| 6 | SUI/USD | 0.575 | 60.10 | -0.17% | 2.40x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 7 | SOL/USD | 60.26 | 58.66 | -0.13% | 1.12x | WEAK 39/100 | HIGH 68/100 | Watch |
| 8 | ETH/USD | 1591.69 | 58.57 | -0.13% | 0.82x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 9 | XBT/USD | 49710 | 58.51 | -0.19% | 0.86x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 10 | CC/USD | 0.09066 | 45.81 | -0.65% | 7.34x | MODERATE 53/100 | HIGH 66/100 | Watch |
| 11 | BNB/USD | 468.9 | 38.51 | -0.13% | 1.42x | WEAK 39/100 | HIGH 66/100 | Watch |
| 12 | ICP/USD | 1.429 | 37.85 | -0.28% | 1.33x | WEAK 39/100 | HIGH 66/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10932 | 77.60 | +0.36% | 86.34x | 4568 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NIGHT/USD ⭐ | 0.03904 | 68.27 | +0.28% | 5.35x | 24380 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 3 | UNI/USD ⭐ | 4.6405 | 66.93 | +0.28% | 3.86x | 4758 | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 4 | LTC/USD ⭐ | 42.46 | 57.31 | +0.12% | 3.04x | 8973 | STRONG 84/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ALGO/USD, UNI/USD, NIGHT/USD, LTC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
