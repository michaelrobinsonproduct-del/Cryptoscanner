# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T16:19:23.949649+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49586580468
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 78bc6d5bfdab43d59145814d27ae4bc9de3fb3b2 (atomic ledger/results publication)
**Ledger generation:** 4266 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 594; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09859 | 89.070 | 96.451 | +8.34% | -0.72% | 0.62x | 7.1 | 2026-12-15T16:19:15.518988+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | STRK/USD | 0.04457 | 81.731 | 72.843 | +5.29% | +1.45% | 1.16x | 20.2 | 2026-12-15T16:19:15.518988+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 3 | VVV/USD | 22.284 | 76.806 | 66.477 | +3.55% | +2.18% | 0.94x | 12.1 | 2026-12-15T16:19:15.518988+00:00 | Not calibrated | MODERATE 63/100 | HIGH 68/100 | Watch | WATCH |
| 4 | SAPIEN/USD | 0.04063 | 72.773 | 65.669 | +5.75% | +0.69% | 1.36x | 12.3 | 2026-12-15T16:19:15.518988+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | HYPE/USD | 61.31 | 70.890 | 57.033 | +0.64% | -0.23% | 2.75x | 4.9 | 2026-12-15T16:19:15.518988+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 6 | PEARL/USD | 1.5633 | 67.876 | 74.540 | +7.50% | -0.68% | 0.67x | 13.5 | 2026-12-15T16:19:15.518988+00:00 | Not calibrated | WEAK 34/100 | EXTREME 87/100 | Do nothing | WATCH |
| 7 | CC/USD | 0.07272 | 59.558 | 64.646 | +3.96% | -0.21% | 0.59x | 4.1 | 2026-12-15T16:19:15.518988+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | XAUT/USD | 3685.8 | 57.086 | 42.711 | +1.06% | -0.12% | 3.20x | 0.3 | 2026-12-15T16:19:15.518988+00:00 | Not calibrated | MODERATE 59/100 | HIGH 66/100 | Watch | WATCH |
| 9 | ADA/USD | 0.120542 | 56.724 | 61.694 | +2.41% | +0.07% | 0.47x | 5.1 | 2026-12-15T16:19:15.518988+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | QNT/USD | 114.25 | 56.622 | 62.865 | +2.75% | +0.04% | 0.35x | 7.9 | 2026-12-15T16:19:15.518988+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | VELO/USD | 0.002007 | 56.515 | 66.451 | +11.19% | -0.15% | 0.08x | 20.0 | 2026-12-15T16:19:15.518988+00:00 | Not calibrated | WEAK 28/100 | EXTREME 94/100 | Do nothing | WATCH |
| 12 | MON/USD | 0.00758 | 54.422 | 63.262 | +4.26% | -1.16% | 0.70x | 13.2 | 2026-12-15T16:19:15.518988+00:00 | Not calibrated | WEAK 27/100 | EXTREME 86/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 96.451 | 0.09859 | -0.72% | 0.62x |
| 2 | PEARL/USD | 74.540 | 1.5633 | -0.68% | 0.67x |
| 3 | STRK/USD | 72.843 | 0.04457 | +1.45% | 1.16x |
| 4 | VVV/USD | 66.477 | 22.284 | +2.18% | 0.94x |
| 5 | VELO/USD | 66.451 | 0.002007 | -0.15% | 0.08x |
| 6 | SAPIEN/USD | 65.669 | 0.04063 | +0.69% | 1.36x |
| 7 | CC/USD | 64.646 | 0.07272 | -0.21% | 0.59x |
| 8 | MON/USD | 63.262 | 0.00758 | -1.16% | 0.70x |
| 9 | QNT/USD | 62.865 | 114.25 | +0.04% | 0.35x |
| 10 | ADA/USD | 61.694 | 0.120542 | +0.07% | 0.47x |
| 11 | HYPE/USD | 57.033 | 61.31 | -0.23% | 2.75x |
| 12 | XAUT/USD | 42.711 | 3685.8 | -0.12% | 3.20x |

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

- Persisted scans: 4266; predictions: 41104; observations: 2580025.
- Matured sampled outcomes across 1/6/24/48h: 121877; gap abstentions: 37847. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49586580468 · **Generation:** 4266 · **Legacy run:** 49586580468
**Main quote time:** 2026-12-15T16:19:23.949649+00:00 · **Legacy report time:** 2026-12-15T16:19:50.959455+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.09859 | 89.07 | -0.72% | 0.62x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 2 | STRK/USD ⭐ | 0.04457 | 81.73 | +1.45% | 1.16x | STRONG 76/100 | VERY_HIGH 74/100 | Watch |
| 3 | VVV/USD | 22.284 | 76.81 | +2.18% | 0.94x | MODERATE 63/100 | HIGH 68/100 | Watch |
| 4 | SAPIEN/USD ⭐ | 0.04063 | 72.77 | +0.69% | 1.36x | STRONG 86/100 | VERY_HIGH 73/100 | Watch |
| 5 | HYPE/USD | 61.31 | 70.89 | -0.23% | 2.75x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 6 | PEARL/USD | 1.5633 | 67.88 | -0.68% | 0.67x | WEAK 34/100 | EXTREME 87/100 | Do nothing |
| 7 | CC/USD | 0.07272 | 59.56 | -0.21% | 0.59x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 8 | XAUT/USD | 3685.8 | 57.09 | -0.12% | 3.20x | MODERATE 59/100 | HIGH 66/100 | Watch |
| 9 | ADA/USD | 0.120542 | 56.72 | +0.07% | 0.47x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 10 | QNT/USD | 114.25 | 56.62 | +0.04% | 0.35x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 11 | VELO/USD | 0.002007 | 56.51 | -0.15% | 0.08x | WEAK 28/100 | EXTREME 94/100 | Do nothing |
| 12 | MON/USD | 0.00758 | 54.42 | -1.16% | 0.70x | WEAK 27/100 | EXTREME 86/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.04466 | 84.57 | +1.45% | 1.16x | 10040 | STRONG 82/100 | HIGH 68/100 | Watch |
| 2 | SAPIEN/USD ⭐ | 0.04063 | 74.47 | +0.69% | 1.36x | 4601 | STRONG 87/100 | VERY_HIGH 73/100 | Watch |
| 3 | LIGHTER/USD | 2.068 | 69.29 | +0.19% | 2.29x | 1878 | STRONG 70/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** STRK/USD, SAPIEN/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
