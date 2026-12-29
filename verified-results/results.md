# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T16:23:53.895462+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52562243014
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ea934c1c86f1b76c36ef0e1c1d93cf3264b77ba5 (atomic ledger/results publication)
**Ledger generation:** 5824 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 877.27 | 111.247 | 91.894 | +7.37% | +1.61% | 2.13x | 16.2 | 2026-12-29T16:23:46.845664+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | STRK/USD | 0.06054 | 106.358 | 77.908 | +11.08% | +3.70% | 2.00x | 23.2 | 2026-12-29T16:23:46.845664+00:00 | Not calibrated | STRONG 85/100 | VERY_HIGH 77/100 | Watch | WATCH |
| 3 | CC/USD | 0.0968 | 97.705 | 85.014 | +9.38% | +0.91% | 1.82x | 12.4 | 2026-12-29T16:23:46.845664+00:00 | Not calibrated | STRONG 89/100 | HIGH 61/100 | Consider small entry | WATCH |
| 4 | ALGO/USD | 0.11015 | 88.507 | 66.888 | +3.32% | +2.02% | 2.15x | 8.2 | 2026-12-29T16:23:46.845664+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | PENGU/USD | 0.00343 | 75.385 | 79.681 | +8.17% | -1.60% | 1.37x | 8.7 | 2026-12-29T16:23:46.845664+00:00 | Not calibrated | MODERATE 58/100 | HIGH 65/100 | Do nothing | WATCH |
| 6 | NEAR/USD | 2.2534 | 70.912 | 65.990 | +2.14% | +0.40% | 1.29x | 8.0 | 2026-12-29T16:23:46.845664+00:00 | Not calibrated | STRONG 70/100 | HIGH 55/100 | Watch | WATCH |
| 7 | PIEVERSE/USD | 4.9666 | 65.047 | 61.340 | +6.92% | +0.79% | 0.97x | 32.0 | 2026-12-29T16:23:46.845664+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 8 | DASH/USD | 29.688 | 64.159 | 50.469 | +3.05% | +1.08% | 1.83x | 8.4 | 2026-12-29T16:23:46.845664+00:00 | Not calibrated | STRONG 77/100 | HIGH 60/100 | Watch | WATCH |
| 9 | CAP/USD | 0.104955 | 62.185 | 60.019 | +5.18% | +0.25% | 1.09x | 18.7 | 2026-12-29T16:23:46.845664+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 10 | XMR/USD | 399.02 | 59.615 | 53.176 | +1.48% | +0.12% | 1.58x | 8.5 | 2026-12-29T16:23:46.845664+00:00 | Not calibrated | MODERATE 65/100 | HIGH 55/100 | Watch | WATCH |
| 11 | LTC/USD | 40.08 | 58.737 | 57.076 | +0.65% | +0.18% | 1.08x | 5.0 | 2026-12-29T16:23:46.845664+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |
| 12 | FIL/USD | 0.438 | 55.304 | 59.038 | +4.58% | +0.09% | 0.58x | 9.1 | 2026-12-29T16:23:46.845664+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 82/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 91.894 | 877.27 | +1.61% | 2.13x |
| 2 | CC/USD | 85.014 | 0.0968 | +0.91% | 1.82x |
| 3 | PENGU/USD | 79.681 | 0.00343 | -1.60% | 1.37x |
| 4 | STRK/USD | 77.908 | 0.06054 | +3.70% | 2.00x |
| 5 | ALGO/USD | 66.888 | 0.11015 | +2.02% | 2.15x |
| 6 | NEAR/USD | 65.990 | 2.2534 | +0.40% | 1.29x |
| 7 | PIEVERSE/USD | 61.340 | 4.9666 | +0.79% | 0.97x |
| 8 | CAP/USD | 60.019 | 0.104955 | +0.25% | 1.09x |
| 9 | FIL/USD | 59.038 | 0.438 | +0.09% | 0.58x |
| 10 | LTC/USD | 57.076 | 40.08 | +0.18% | 1.08x |
| 11 | XMR/USD | 53.176 | 399.02 | +0.12% | 1.58x |
| 12 | DASH/USD | 50.469 | 29.688 | +1.08% | 1.83x |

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

- Persisted scans: 5824; predictions: 55959; observations: 3517130.
- Matured sampled outcomes across 1/6/24/48h: 170357; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1146 (sampled only; not a success-rate estimate).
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

**Writer:** 52562243014 · **Generation:** 5824 · **Legacy run:** 52562243014
**Main quote time:** 2026-12-29T16:23:53.895462+00:00 · **Legacy report time:** 2026-12-29T16:24:34.428253+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 877.27 | 111.25 | +1.61% | 2.13x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | STRK/USD ⭐ | 0.06054 | 106.36 | +3.70% | 2.00x | STRONG 95/100 | VERY_HIGH 77/100 | Watch |
| 3 | CC/USD ⭐ | 0.0968 | 97.70 | +0.91% | 1.82x | STRONG 99/100 | HIGH 61/100 | Consider small entry |
| 4 | ALGO/USD ⭐ | 0.11015 | 88.51 | +2.02% | 2.15x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | PENGU/USD | 0.00343 | 75.39 | -1.60% | 1.37x | MODERATE 58/100 | HIGH 65/100 | Do nothing |
| 6 | NEAR/USD ⭐ | 2.2534 | 70.91 | +0.40% | 1.29x | STRONG 80/100 | HIGH 55/100 | Watch |
| 7 | PIEVERSE/USD | 4.9666 | 65.05 | +0.79% | 0.97x | MODERATE 53/100 | VERY_HIGH 79/100 | Watch |
| 8 | DASH/USD | 29.688 | 64.16 | +1.08% | 1.83x | STRONG 77/100 | HIGH 60/100 | Watch |
| 9 | CAP/USD ⭐ | 0.104955 | 62.19 | +0.25% | 1.09x | STRONG 71/100 | VERY_HIGH 73/100 | Watch |
| 10 | XMR/USD | 399.02 | 59.61 | +0.12% | 1.58x | MODERATE 65/100 | HIGH 55/100 | Watch |
| 11 | LTC/USD | 40.08 | 58.74 | +0.18% | 1.08x | MODERATE 54/100 | HIGH 62/100 | Watch |
| 12 | FIL/USD | 0.438 | 55.30 | +0.09% | 0.58x | MODERATE 48/100 | VERY_HIGH 82/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 873.83 | 94.35 | +1.61% | 2.13x | 33483 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | STRK/USD ⭐ | 0.06009 | 90.63 | +3.70% | 2.00x | 8847 | STRONG 90/100 | VERY_HIGH 77/100 | Watch |
| 3 | CAP/USD ⭐ | 0.104917 | 87.79 | +0.25% | 1.09x | 4806 | STRONG 89/100 | HIGH 67/100 | Watch |
| 4 | CC/USD ⭐ | 0.0967 | 85.70 | +0.91% | 1.82x | 13489 | STRONG 88/100 | HIGH 67/100 | Consider small entry |
| 5 | ALGO/USD ⭐ | 0.10997 | 81.11 | +2.02% | 2.15x | 8304 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 6 | NEAR/USD ⭐ | 2.26 | 76.55 | +0.40% | 1.29x | 12055 | STRONG 83/100 | HIGH 55/100 | Watch |
| 7 | AKE/USD | 0.00038311 | 69.18 | +0.50% | 10.22x | 5825 | STRONG 80/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** ZEC/USD, STRK/USD, CC/USD, ALGO/USD, NEAR/USD, CAP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
