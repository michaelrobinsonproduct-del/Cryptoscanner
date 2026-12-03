# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T15:08:24.125374+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47134153308
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 836f1f414b5d0f6ca8efd0445c08576388acf3f2 (atomic ledger/results publication)
**Ledger generation:** 2875 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 850.35 | 108.456 | 94.885 | +10.45% | +2.21% | 1.25x | 10.2 | 2026-12-03T15:08:16.365211+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | NEAR/USD | 3.4136 | 100.468 | 95.606 | +8.66% | +1.15% | 0.91x | 8.8 | 2026-12-03T15:08:16.365211+00:00 | Not calibrated | STRONG 80/100 | HIGH 62/100 | Watch | WATCH |
| 3 | INJ/USD | 6.288 | 97.939 | 77.573 | +4.38% | +1.51% | 2.28x | 3.2 | 2026-12-03T15:08:16.365211+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | NIGHT/USD | 0.04927 | 88.099 | 66.590 | +3.33% | +1.87% | 2.22x | 12.2 | 2026-12-03T15:08:16.365211+00:00 | Not calibrated | STRONG 94/100 | HIGH 61/100 | Consider small entry | WATCH |
| 5 | TRUMP/USD | 0.8452 | 79.097 | 70.495 | +8.97% | +1.85% | 0.94x | 29.7 | 2026-12-03T15:08:16.365211+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 6 | PAXG/USD | 3745.19 | 78.118 | 76.312 | +3.19% | +0.06% | 1.15x | 2.1 | 2026-12-03T15:08:16.365211+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 7 | BAT/USD | 0.07519 | 71.508 | 68.644 | +6.16% | +0.67% | 0.95x | 13.3 | 2026-12-03T15:08:16.365211+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | HBAR/USD | 0.05092 | 64.580 | 52.660 | +1.88% | +1.13% | 1.63x | 7.8 | 2026-12-03T15:08:16.365211+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 9 | CT/USD | 0.1447 | 63.756 | 66.246 | +7.58% | +0.49% | 0.51x | 20.8 | 2026-12-03T15:08:16.365211+00:00 | Not calibrated | MODERATE 52/100 | EXTREME 94/100 | Do nothing | WATCH |
| 10 | MORPHO/USD | 1.61055 | 60.331 | 47.949 | +4.32% | +1.47% | 1.50x | 34.2 | 2026-12-03T15:08:16.365211+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 11 | XAUT/USD | 3742.7 | 56.074 | 60.771 | +3.05% | +0.02% | 0.52x | 0.8 | 2026-12-03T15:08:16.365211+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XPL/USD | 0.0474 | 54.110 | 60.374 | +4.29% | +0.45% | 0.15x | 6.3 | 2026-12-03T15:08:16.365211+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 95.606 | 3.4136 | +1.15% | 0.91x |
| 2 | ZEC/USD | 94.885 | 850.35 | +2.21% | 1.25x |
| 3 | INJ/USD | 77.573 | 6.288 | +1.51% | 2.28x |
| 4 | PAXG/USD | 76.312 | 3745.19 | +0.06% | 1.15x |
| 5 | TRUMP/USD | 70.495 | 0.8452 | +1.85% | 0.94x |
| 6 | BAT/USD | 68.644 | 0.07519 | +0.67% | 0.95x |
| 7 | NIGHT/USD | 66.590 | 0.04927 | +1.87% | 2.22x |
| 8 | CT/USD | 66.246 | 0.1447 | +0.49% | 0.51x |
| 9 | XAUT/USD | 60.771 | 3742.7 | +0.02% | 0.52x |
| 10 | XPL/USD | 60.374 | 0.0474 | +0.45% | 0.15x |
| 11 | HBAR/USD | 52.660 | 0.05092 | +1.13% | 1.63x |
| 12 | MORPHO/USD | 47.949 | 1.61055 | +1.47% | 1.50x |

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

- Persisted scans: 2875; predictions: 26203; observations: 1743836.
- Matured sampled outcomes across 1/6/24/48h: 72829; gap abstentions: 27507. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 398 (sampled only; not a success-rate estimate).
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

**Writer:** 47134153308 · **Generation:** 2875 · **Legacy run:** 47134153308
**Main quote time:** 2026-12-03T15:08:24.125374+00:00 · **Legacy report time:** 2026-12-03T15:09:05.931416+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 850.35 | 108.46 | +2.21% | 1.25x | STRONG 90/100 | HIGH 61/100 | Watch |
| 2 | NEAR/USD | 3.4136 | 100.47 | +1.15% | 0.91x | STRONG 80/100 | HIGH 62/100 | Watch |
| 3 | INJ/USD ⭐ | 6.288 | 97.94 | +1.51% | 2.28x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | NIGHT/USD ⭐ | 0.04927 | 88.10 | +1.87% | 2.22x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 5 | TRUMP/USD | 0.8452 | 79.10 | +1.85% | 0.94x | MODERATE 60/100 | VERY_HIGH 74/100 | Watch |
| 6 | PAXG/USD ⭐ | 3745.19 | 78.12 | +0.06% | 1.15x | STRONG 74/100 | HIGH 62/100 | Watch |
| 7 | BAT/USD | 0.07519 | 71.51 | +0.67% | 0.95x | MODERATE 61/100 | VERY_HIGH 73/100 | Watch |
| 8 | HBAR/USD ⭐ | 0.05092 | 64.58 | +1.13% | 1.63x | STRONG 87/100 | HIGH 55/100 | Consider small entry |
| 9 | CT/USD | 0.1447 | 63.76 | +0.49% | 0.51x | MODERATE 52/100 | EXTREME 94/100 | Do nothing |
| 10 | MORPHO/USD ⭐ | 1.61055 | 60.33 | +1.47% | 1.50x | STRONG 75/100 | VERY_HIGH 72/100 | Watch |
| 11 | XAUT/USD | 3742.7 | 56.07 | +0.02% | 0.52x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 12 | XPL/USD | 0.0474 | 54.11 | +0.45% | 0.15x | MODERATE 57/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 854.63 | 92.64 | +2.21% | 1.25x | 68286 | STRONG 86/100 | HIGH 61/100 | Watch |
| 2 | PEARL/USD | 1.5606 | 92.34 | +3.84% | 2.20x | 16126 | STRONG 86/100 | EXTREME 87/100 | Do nothing |
| 3 | INJ/USD ⭐ | 6.304 | 90.79 | +1.51% | 2.28x | 11775 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | NIGHT/USD ⭐ | 0.04943 | 88.15 | +1.87% | 2.22x | 19138 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | PAXG/USD ⭐ | 3748.23 | 83.43 | +0.06% | 1.15x | 6242 | STRONG 77/100 | HIGH 62/100 | Watch |
| 6 | MORPHO/USD ⭐ | 1.61014 | 79.34 | +1.47% | 1.50x | 4115 | STRONG 90/100 | HIGH 66/100 | Consider small entry |
| 7 | HBAR/USD ⭐ | 0.05116 | 67.59 | +1.13% | 1.63x | 12582 | STRONG 89/100 | HIGH 55/100 | Consider small entry |
| 8 | Q/USD | 0.02477 | 65.87 | +0.88% | 1.21x | 1677 | MODERATE 53/100 | EXTREME 96/100 | Do nothing |
| 9 | SPK/USD | 0.013734 | 52.45 | +0.32% | 1.63x | 2158 | MODERATE 61/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** ZEC/USD, INJ/USD, NIGHT/USD, PAXG/USD, HBAR/USD, MORPHO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
