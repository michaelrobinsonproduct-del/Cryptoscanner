# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T21:37:33.806467+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49398511424
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6db932538d789907dc036b099f64859057e7d530 (atomic ledger/results publication)
**Ledger generation:** 4162 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 20.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00737 | 84.364 | 78.992 | +9.02% | +0.00% | 1.54x | 13.6 | 2026-12-14T21:37:25.977235+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 2 | STRK/USD | 0.04148 | 81.221 | 76.656 | +7.99% | +1.41% | 0.75x | 21.7 | 2026-12-14T21:37:25.977235+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 3 | SAPIEN/USD | 0.03845 | 75.152 | 71.929 | +6.89% | +0.84% | 0.90x | 10.4 | 2026-12-14T21:37:25.977235+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | HYPE/USD | 61.96 | 65.760 | 59.195 | +0.83% | +0.13% | 1.59x | 3.2 | 2026-12-14T21:37:25.977235+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |
| 5 | CC/USD | 0.07125 | 40.345 | 43.030 | +1.60% | +0.69% | 0.39x | 7.0 | 2026-12-14T21:37:25.977235+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 6 | XDC/USD | 0.02469 | 39.868 | 46.729 | +3.18% | +0.24% | 0.19x | 16.2 | 2026-12-14T21:37:25.977235+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 7 | TRX/USD | 0.277893 | 36.174 | 41.295 | +0.61% | +0.03% | 0.48x | 1.2 | 2026-12-14T21:37:25.977235+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 78.992 | 0.00737 | +0.00% | 1.54x |
| 2 | STRK/USD | 76.656 | 0.04148 | +1.41% | 0.75x |
| 3 | SAPIEN/USD | 71.929 | 0.03845 | +0.84% | 0.90x |
| 4 | HYPE/USD | 59.195 | 61.96 | +0.13% | 1.59x |
| 5 | XDC/USD | 46.729 | 0.02469 | +0.24% | 0.19x |
| 6 | CC/USD | 43.030 | 0.07125 | +0.69% | 0.39x |
| 7 | TRX/USD | 41.295 | 0.277893 | +0.03% | 0.48x |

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

- Persisted scans: 4162; predictions: 40047; observations: 2517870.
- Matured sampled outcomes across 1/6/24/48h: 119210; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49398511424 · **Generation:** 4162 · **Legacy run:** 49398511424
**Main quote time:** 2026-12-14T21:37:33.806467+00:00 · **Legacy report time:** 2026-12-14T21:37:59.430854+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00737 | 84.36 | +0.00% | 1.54x | STRONG 72/100 | HIGH 61/100 | Watch |
| 2 | STRK/USD | 0.04148 | 81.22 | +1.41% | 0.75x | MODERATE 61/100 | VERY_HIGH 74/100 | Watch |
| 3 | SAPIEN/USD | 0.03845 | 75.15 | +0.84% | 0.90x | MODERATE 63/100 | VERY_HIGH 73/100 | Watch |
| 4 | HYPE/USD ⭐ | 61.96 | 65.76 | +0.13% | 1.59x | STRONG 78/100 | HIGH 55/100 | Watch |
| 5 | CC/USD | 0.07125 | 40.34 | +0.69% | 0.39x | MODERATE 50/100 | VERY_HIGH 75/100 | Watch |
| 6 | XDC/USD | 0.02469 | 39.87 | +0.24% | 0.19x | MODERATE 45/100 | VERY_HIGH 81/100 | Watch |
| 7 | TRX/USD | 0.277893 | 36.17 | +0.03% | 0.48x | WEAK 38/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 61.96 | 58.25 | +0.13% | 1.59x | 13582 | STRONG 74/100 | HIGH 55/100 | Watch |

**Same-run overlap:** HYPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
