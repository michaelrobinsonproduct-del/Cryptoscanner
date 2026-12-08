# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-08T17:49:07.641779+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48121909841
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 025f6790cb0335eb65f5f083de8a5da99aae904a (atomic ledger/results publication)
**Ledger generation:** 3434 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 589; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ENA/USD | 0.0963 | 92.576 | 77.028 | +9.31% | +1.38% | 1.86x | 20.8 | 2026-12-08T17:48:59.410441+00:00 | Not calibrated | STRONG 81/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | PEPE/USD | 3.716e-06 | 86.059 | 71.059 | +3.51% | +0.00% | 3.48x | 2.7 | 2026-12-08T17:48:59.410441+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 3 | XMR/USD | 334.8 | 84.509 | 92.388 | +6.00% | +0.06% | 0.18x | 9.3 | 2026-12-08T17:48:59.410441+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | AAVE/USD | 90.15 | 82.251 | 80.830 | +6.21% | +0.42% | 0.93x | 3.3 | 2026-12-08T17:48:59.410441+00:00 | Not calibrated | STRONG 71/100 | HIGH 62/100 | Watch | WATCH |
| 5 | SYRUP/USD | 0.07236 | 80.345 | 62.840 | +5.94% | +0.50% | 4.55x | 19.4 | 2026-12-08T17:48:59.410441+00:00 | Not calibrated | STRONG 90/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 6 | BILL/USD | 0.004076 | 66.612 | 68.077 | +8.03% | +0.39% | 0.66x | 17.2 | 2026-12-08T17:48:59.410441+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 7 | APE/USD | 0.04085 | 63.593 | 60.604 | +5.01% | +0.81% | 0.89x | 14.7 | 2026-12-08T17:48:59.410441+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | XRP/USD | 0.79275 | 62.959 | 59.978 | +0.76% | +0.10% | 1.25x | 0.6 | 2026-12-08T17:48:59.410441+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 9 | QNT/USD | 119.29 | 57.077 | 40.271 | +0.79% | +0.36% | 3.48x | 7.5 | 2026-12-08T17:48:59.410441+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 10 | HYPE/USD | 58.53 | 56.194 | 63.232 | +1.30% | +0.00% | 0.30x | 1.7 | 2026-12-08T17:48:59.410441+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | SOL/USD | 59.77 | 54.622 | 62.099 | +1.13% | +0.17% | 0.17x | 1.7 | 2026-12-08T17:48:59.410441+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | LTC/USD | 35.22 | 53.210 | 57.377 | +0.54% | -0.54% | 0.85x | 2.8 | 2026-12-08T17:48:59.410441+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 92.388 | 334.8 | +0.06% | 0.18x |
| 2 | AAVE/USD | 80.830 | 90.15 | +0.42% | 0.93x |
| 3 | ENA/USD | 77.028 | 0.0963 | +1.38% | 1.86x |
| 4 | PEPE/USD | 71.059 | 3.716e-06 | +0.00% | 3.48x |
| 5 | BILL/USD | 68.077 | 0.004076 | +0.39% | 0.66x |
| 6 | HYPE/USD | 63.232 | 58.53 | +0.00% | 0.30x |
| 7 | SYRUP/USD | 62.840 | 0.07236 | +0.50% | 4.55x |
| 8 | SOL/USD | 62.099 | 59.77 | +0.17% | 0.17x |
| 9 | APE/USD | 60.604 | 0.04085 | +0.81% | 0.89x |
| 10 | XRP/USD | 59.978 | 0.79275 | +0.10% | 1.25x |
| 11 | LTC/USD | 57.377 | 35.22 | -0.54% | 0.85x |
| 12 | QNT/USD | 40.271 | 119.29 | +0.36% | 3.48x |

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

- Persisted scans: 3434; predictions: 32128; observations: 2082560.
- Matured sampled outcomes across 1/6/24/48h: 91759; gap abstentions: 34494. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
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

**Writer:** 48121909841 · **Generation:** 3434 · **Legacy run:** 48121909841
**Main quote time:** 2026-12-08T17:49:07.641779+00:00 · **Legacy report time:** 2026-12-08T17:49:39.565719+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD ⭐ | 0.0963 | 92.58 | +1.38% | 1.86x | STRONG 91/100 | HIGH 67/100 | Consider small entry |
| 2 | PEPE/USD | 3.716e-06 | 86.06 | +0.00% | 3.48x | STRONG 88/100 | HIGH 55/100 | Watch |
| 3 | XMR/USD | 334.8 | 84.51 | +0.06% | 0.18x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 4 | AAVE/USD | 90.15 | 82.25 | +0.42% | 0.93x | STRONG 71/100 | HIGH 62/100 | Watch |
| 5 | SYRUP/USD | 0.07236 | 80.34 | +0.50% | 4.55x | STRONG 90/100 | VERY_HIGH 73/100 | Watch |
| 6 | BILL/USD | 0.004076 | 66.61 | +0.39% | 0.66x | MODERATE 58/100 | VERY_HIGH 81/100 | Watch |
| 7 | APE/USD | 0.04085 | 63.59 | +0.81% | 0.89x | MODERATE 57/100 | VERY_HIGH 73/100 | Watch |
| 8 | XRP/USD | 0.79275 | 62.96 | +0.10% | 1.25x | MODERATE 56/100 | HIGH 62/100 | Watch |
| 9 | QNT/USD | 119.29 | 57.08 | +0.36% | 3.48x | STRONG 84/100 | HIGH 55/100 | Watch |
| 10 | HYPE/USD | 58.53 | 56.19 | +0.00% | 0.30x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 11 | SOL/USD | 59.77 | 54.62 | +0.17% | 0.17x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 12 | LTC/USD | 35.22 | 53.21 | -0.54% | 0.85x | WEAK 32/100 | HIGH 68/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD ⭐ | 0.0961 | 85.04 | +1.38% | 1.86x | 3656 | STRONG 88/100 | HIGH 67/100 | Consider small entry |
| 2 | XDC/USD | 0.0256 | 82.48 | +0.20% | 13.02x | 4381 | STRONG 81/100 | HIGH 66/100 | Watch |
| 3 | KAS/USD | 0.02732 | 71.97 | +0.37% | 5.88x | 4318 | STRONG 86/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** ENA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
