# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T16:50:05.093685+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47379352782
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 315062111d283c198f51470f8d79f38a5344f799 (atomic ledger/results publication)
**Ledger generation:** 3022 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 600; OHLC screened: 15.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XDC/USD | 0.02592 | 82.831 | 79.204 | +8.00% | -0.12% | 1.42x | 15.5 | 2026-12-04T16:50:01.027610+00:00 | Not calibrated | MODERATE 56/100 | HIGH 67/100 | Watch | WATCH |
| 2 | ARB/USD | 0.1225 | 69.578 | 47.961 | +2.08% | +1.32% | 2.83x | 16.3 | 2026-12-04T16:50:01.027610+00:00 | Not calibrated | STRONG 85/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.09529 | 64.323 | 61.161 | +1.40% | -0.67% | 1.65x | 7.3 | 2026-12-04T16:50:01.027610+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 4 | GBP/USD | 1.29979 | 51.806 | 56.524 | +0.25% | +0.03% | 0.51x | 0.5 | 2026-12-04T16:50:01.027610+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | XAUT/USD | 3741 | 50.266 | 51.013 | +0.91% | +0.30% | 0.78x | 0.5 | 2026-12-04T16:50:01.027610+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 6 | STABLE/USD | 0.02262 | 48.860 | 43.812 | +4.48% | +0.27% | 1.37x | 39.8 | 2026-12-04T16:50:01.027610+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 7 | PAXG/USD | 3739.89 | 47.622 | 54.067 | +0.84% | +0.34% | 0.19x | 1.9 | 2026-12-04T16:50:01.027610+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | MEGA/USD | 0.03756 | 47.373 | 35.638 | +1.98% | +0.43% | 1.96x | 18.6 | 2026-12-04T16:50:01.027610+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 9 | XPL/USD | 0.04605 | 34.175 | 34.765 | +0.74% | +0.85% | 0.51x | 6.5 | 2026-12-04T16:50:01.027610+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XDC/USD | 79.204 | 0.02592 | -0.12% | 1.42x |
| 2 | ALGO/USD | 61.161 | 0.09529 | -0.67% | 1.65x |
| 3 | GBP/USD | 56.524 | 1.29979 | +0.03% | 0.51x |
| 4 | PAXG/USD | 54.067 | 3739.89 | +0.34% | 0.19x |
| 5 | XAUT/USD | 51.013 | 3741 | +0.30% | 0.78x |
| 6 | ARB/USD | 47.961 | 0.1225 | +1.32% | 2.83x |
| 7 | STABLE/USD | 43.812 | 0.02262 | +0.27% | 1.37x |
| 8 | MEGA/USD | 35.638 | 0.03756 | +0.43% | 1.96x |
| 9 | XPL/USD | 34.765 | 0.04605 | +0.85% | 0.51x |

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

- Persisted scans: 3022; predictions: 27510; observations: 1832957.
- Matured sampled outcomes across 1/6/24/48h: 75782; gap abstentions: 30186. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 407 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47379352782 · **Generation:** 3022 · **Legacy run:** 47379352782
**Main quote time:** 2026-12-04T16:50:05.093685+00:00 · **Legacy report time:** 2026-12-04T16:50:37.677299+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XDC/USD | 0.02592 | 82.83 | -0.12% | 1.42x | MODERATE 56/100 | HIGH 67/100 | Watch |
| 2 | ARB/USD ⭐ | 0.1225 | 69.58 | +1.32% | 2.83x | STRONG 95/100 | HIGH 61/100 | Consider small entry |
| 3 | ALGO/USD | 0.09529 | 64.32 | -0.67% | 1.65x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 4 | GBP/USD | 1.29979 | 51.81 | +0.03% | 0.51x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 5 | XAUT/USD | 3741 | 50.27 | +0.30% | 0.78x | MODERATE 55/100 | HIGH 62/100 | Watch |
| 6 | STABLE/USD ⭐ | 0.02262 | 48.86 | +0.27% | 1.37x | MODERATE 64/100 | VERY_HIGH 72/100 | Watch |
| 7 | PAXG/USD | 3739.89 | 47.62 | +0.34% | 0.19x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 8 | MEGA/USD ⭐ | 0.03756 | 47.37 | +0.43% | 1.96x | STRONG 74/100 | VERY_HIGH 73/100 | Watch |
| 9 | XPL/USD | 0.04605 | 34.18 | +0.85% | 0.51x | MODERATE 47/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STABLE/USD ⭐ | 0.02262 | 73.70 | +0.27% | 1.37x | 5050 | STRONG 77/100 | VERY_HIGH 72/100 | Watch |
| 2 | ARB/USD ⭐ | 0.1228 | 68.22 | +1.32% | 2.83x | 2863 | STRONG 89/100 | HIGH 67/100 | Consider small entry |
| 3 | MEGA/USD ⭐ | 0.03756 | 39.61 | +0.43% | 1.96x | 1207 | STRONG 70/100 | VERY_HIGH 73/100 | Watch |
| 4 | LUNA/USD | 4.12e-05 | 31.47 | +0.49% | 1.35x | 1664 | MODERATE 46/100 | EXTREME 89/100 | Do nothing |

**Same-run overlap:** ARB/USD, STABLE/USD, MEGA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
