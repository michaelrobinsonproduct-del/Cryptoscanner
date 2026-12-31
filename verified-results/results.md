# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T10:46:00.498266+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52949671087
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ffcb79b598e150be5f39d6883173caaeedaedb5c (atomic ledger/results publication)
**Ledger generation:** 6043 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 70.76 | 119.229 | 99.293 | +6.94% | +0.99% | 3.90x | 1.4 | 2026-12-31T10:45:51.984272+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | STRK/USD | 0.08033 | 103.551 | 94.395 | +9.16% | -1.17% | 4.36x | 11.2 | 2026-12-31T10:45:51.984272+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 71/100 | Watch | WATCH |
| 3 | DASH/USD | 35.97 | 100.254 | 85.463 | +5.13% | -0.04% | 2.69x | 8.6 | 2026-12-31T10:45:51.984272+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 4 | NEAR/USD | 2.6523 | 96.249 | 79.565 | +4.05% | +0.34% | 4.23x | 7.5 | 2026-12-31T10:45:51.984272+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | ZEC/USD | 1055.89 | 93.275 | 95.546 | +8.48% | +0.45% | 0.55x | 8.9 | 2026-12-31T10:45:51.984272+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | CC/USD | 0.10309 | 93.123 | 94.000 | +5.92% | +0.57% | 0.63x | 4.9 | 2026-12-31T10:45:51.984272+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | XDG/USD | 0.0479288 | 83.425 | 67.364 | +1.91% | +0.21% | 4.70x | 0.5 | 2026-12-31T10:45:51.984272+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | DRV/USD | 0.32584 | 81.731 | 67.160 | +4.81% | -0.09% | 607.18x | 0.6 | 2026-12-31T10:45:51.984272+00:00 | Not calibrated | STRONG 71/100 | HIGH 66/100 | Watch | WATCH |
| 9 | SOL/USD | 60.81 | 75.999 | 59.513 | +0.76% | +0.30% | 2.57x | 1.6 | 2026-12-31T10:45:51.984272+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 10 | PUMP/USD | 0.003623 | 74.418 | 75.821 | +4.05% | +0.89% | 0.41x | 5.5 | 2026-12-31T10:45:51.984272+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | LINK/USD | 7.67333 | 72.165 | 56.704 | +0.54% | +0.09% | 14.85x | 4.2 | 2026-12-31T10:45:51.984272+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 12 | LTC/USD | 41.28 | 70.711 | 73.312 | +2.79% | -0.05% | 0.76x | 2.4 | 2026-12-31T10:45:51.984272+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 99.293 | 70.76 | +0.99% | 3.90x |
| 2 | ZEC/USD | 95.546 | 1055.89 | +0.45% | 0.55x |
| 3 | STRK/USD | 94.395 | 0.08033 | -1.17% | 4.36x |
| 4 | CC/USD | 94.000 | 0.10309 | +0.57% | 0.63x |
| 5 | DASH/USD | 85.463 | 35.97 | -0.04% | 2.69x |
| 6 | NEAR/USD | 79.565 | 2.6523 | +0.34% | 4.23x |
| 7 | PUMP/USD | 75.821 | 0.003623 | +0.89% | 0.41x |
| 8 | LTC/USD | 73.312 | 41.28 | -0.05% | 0.76x |
| 9 | XDG/USD | 67.364 | 0.0479288 | +0.21% | 4.70x |
| 10 | DRV/USD | 67.160 | 0.32584 | -0.09% | 607.18x |
| 11 | SOL/USD | 59.513 | 60.81 | +0.30% | 2.57x |
| 12 | LINK/USD | 56.704 | 7.67333 | +0.09% | 14.85x |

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

- Persisted scans: 6043; predictions: 58536; observations: 3649557.
- Matured sampled outcomes across 1/6/24/48h: 179896; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1243 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52949671087 · **Generation:** 6043 · **Legacy run:** 52949671087
**Main quote time:** 2026-12-31T10:46:00.498266+00:00 · **Legacy report time:** 2026-12-31T10:46:44.569347+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 70.76 | 119.23 | +0.99% | 3.90x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | STRK/USD | 0.08033 | 103.55 | -1.17% | 4.36x | STRONG 75/100 | VERY_HIGH 71/100 | Watch |
| 3 | DASH/USD | 35.97 | 100.25 | -0.04% | 2.69x | STRONG 80/100 | HIGH 61/100 | Watch |
| 4 | NEAR/USD ⭐ | 2.6523 | 96.25 | +0.34% | 4.23x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | ZEC/USD | 1055.89 | 93.28 | +0.45% | 0.55x | STRONG 77/100 | VERY_HIGH 70/100 | Watch |
| 6 | CC/USD | 0.10309 | 93.12 | +0.57% | 0.63x | STRONG 77/100 | VERY_HIGH 70/100 | Watch |
| 7 | XDG/USD ⭐ | 0.0479288 | 83.43 | +0.21% | 4.70x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | DRV/USD | 0.32584 | 81.73 | -0.09% | 607.18x | STRONG 71/100 | HIGH 66/100 | Watch |
| 9 | SOL/USD | 60.81 | 76.00 | +0.30% | 2.57x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 10 | PUMP/USD | 0.003623 | 74.42 | +0.89% | 0.41x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 11 | LINK/USD | 7.67333 | 72.17 | +0.09% | 14.85x | STRONG 81/100 | HIGH 55/100 | Watch |
| 12 | LTC/USD | 41.28 | 70.71 | -0.05% | 0.76x | WEAK 40/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 70.72 | 100.00 | +0.99% | 3.90x | 17553 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NEAR/USD ⭐ | 2.6458 | 99.73 | +0.34% | 4.23x | 29722 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ACU/USD | 0.1094 | 83.36 | +1.59% | 2.08x | 20613 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 4 | XDG/USD ⭐ | 0.0479288 | 81.97 | +0.21% | 4.70x | 7064 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** HYPE/USD, NEAR/USD, XDG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
