# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-28T18:27:11.353757+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52357557970
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 07d32be70cd4cb7eebf98e82760b569b3d8b454e (atomic ledger/results publication)
**Ledger generation:** 5697 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 12.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 35.102 | 92.055 | 99.003 | +9.06% | -0.36% | 0.48x | 2.0 | 2026-12-28T18:27:06.999416+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | FIGHT/USD | 0.02045 | 82.297 | 59.279 | +6.01% | +3.18% | 1.71x | 29.4 | 2026-12-28T18:27:06.999416+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | RIVER/USD | 1.4076 | 78.708 | 68.585 | +5.76% | -0.67% | 2.35x | 8.5 | 2026-12-28T18:27:06.999416+00:00 | Not calibrated | MODERATE 69/100 | HIGH 66/100 | Watch | WATCH |
| 4 | ALGO/USD | 0.104 | 60.254 | 48.176 | +1.75% | -0.58% | 3.32x | 12.5 | 2026-12-28T18:27:06.999416+00:00 | Not calibrated | MODERATE 55/100 | HIGH 67/100 | Watch | WATCH |
| 5 | MON/USD | 0.009 | 49.275 | 48.205 | +2.51% | +0.89% | 0.66x | 11.1 | 2026-12-28T18:27:06.999416+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 6 | DGAI/USD | 0.71788 | 37.693 | 36.224 | +0.70% | +0.27% | 1.01x | 24.1 | 2026-12-28T18:27:06.999416+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 74/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 99.003 | 35.102 | -0.36% | 0.48x |
| 2 | RIVER/USD | 68.585 | 1.4076 | -0.67% | 2.35x |
| 3 | FIGHT/USD | 59.279 | 0.02045 | +3.18% | 1.71x |
| 4 | MON/USD | 48.205 | 0.009 | +0.89% | 0.66x |
| 5 | ALGO/USD | 48.176 | 0.104 | -0.58% | 3.32x |
| 6 | DGAI/USD | 36.224 | 0.71788 | +0.27% | 1.01x |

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

- Persisted scans: 5697; predictions: 54627; observations: 3440316.
- Matured sampled outcomes across 1/6/24/48h: 166786; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1135 (sampled only; not a success-rate estimate).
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

**Writer:** 52357557970 · **Generation:** 5697 · **Legacy run:** 52357557970
**Main quote time:** 2026-12-28T18:27:11.353757+00:00 · **Legacy report time:** 2026-12-28T18:27:44.324027+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 35.102 | 92.05 | -0.36% | 0.48x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 2 | FIGHT/USD | 0.02045 | 82.30 | +3.18% | 1.71x | STRONG 76/100 | VERY_HIGH 82/100 | Watch |
| 3 | RIVER/USD | 1.4076 | 78.71 | -0.67% | 2.35x | MODERATE 69/100 | HIGH 66/100 | Watch |
| 4 | ALGO/USD | 0.104 | 60.25 | -0.58% | 3.32x | MODERATE 55/100 | HIGH 67/100 | Watch |
| 5 | MON/USD | 0.009 | 49.27 | +0.89% | 0.66x | MODERATE 50/100 | VERY_HIGH 81/100 | Watch |
| 6 | DGAI/USD ⭐ | 0.71788 | 37.69 | +0.27% | 1.01x | MODERATE 54/100 | VERY_HIGH 74/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD ⭐ | 0.71787 | 39.25 | +0.27% | 1.01x | 42157 | MODERATE 55/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
