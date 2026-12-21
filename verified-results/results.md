# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T17:08:03.579520+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50853445980
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 69e59fe9a696193b25d12aae470f850b7386266d (atomic ledger/results publication)
**Ledger generation:** 4902 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 12.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | GEN/USD | 0.02785 | 68.569 | 60.409 | +9.56% | +1.76% | 0.93x | 36.1 | 2026-12-21T17:07:59.087831+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 2 | FUN/USD | 0.00835 | 60.136 | 53.620 | +4.11% | +0.48% | 1.41x | 12.0 | 2026-12-21T17:07:59.087831+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | AUD/USD | 0.64828 | 54.165 | 39.250 | +0.29% | -0.02% | 3.01x | 2.0 | 2026-12-21T17:07:59.087831+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ENSO/USD | 0.3227 | 54.064 | 53.801 | +3.46% | +0.50% | 0.78x | 3.1 | 2026-12-21T17:07:59.087831+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 5 | SKY/USD | 0.04518 | 34.046 | 38.301 | +1.35% | -0.33% | 0.74x | 6.7 | 2026-12-21T17:07:59.087831+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 6 | AKE/USD | 0.00040225 | 18.218 | 25.757 | +1.58% | -0.62% | 0.55x | 32.8 | 2026-12-21T17:07:59.087831+00:00 | Not calibrated | WEAK 4/100 | EXTREME 100/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | GEN/USD | 60.409 | 0.02785 | +1.76% | 0.93x |
| 2 | ENSO/USD | 53.801 | 0.3227 | +0.50% | 0.78x |
| 3 | FUN/USD | 53.620 | 0.00835 | +0.48% | 1.41x |
| 4 | AUD/USD | 39.250 | 0.64828 | -0.02% | 3.01x |
| 5 | SKY/USD | 38.301 | 0.04518 | -0.33% | 0.74x |
| 6 | AKE/USD | 25.757 | 0.00040225 | -0.62% | 0.55x |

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

- Persisted scans: 4902; predictions: 47922; observations: 2961928.
- Matured sampled outcomes across 1/6/24/48h: 141213; gap abstentions: 47807. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50853445980 · **Generation:** 4902 · **Legacy run:** 50853445980
**Main quote time:** 2026-12-21T17:08:03.579520+00:00 · **Legacy report time:** 2026-12-21T17:08:46.968155+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | GEN/USD | 0.02785 | 68.57 | +1.76% | 0.93x | MODERATE 49/100 | VERY_HIGH 79/100 | Watch |
| 2 | FUN/USD ⭐ | 0.00835 | 60.14 | +0.48% | 1.41x | STRONG 80/100 | VERY_HIGH 73/100 | Watch |
| 3 | AUD/USD | 0.64828 | 54.17 | -0.02% | 3.01x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 4 | ENSO/USD | 0.3227 | 54.06 | +0.50% | 0.78x | MODERATE 57/100 | VERY_HIGH 74/100 | Watch |
| 5 | SKY/USD | 0.04518 | 34.05 | -0.33% | 0.74x | WEAK 22/100 | VERY_HIGH 81/100 | Do nothing |
| 6 | AKE/USD | 0.00040225 | 18.22 | -0.62% | 0.55x | WEAK 4/100 | EXTREME 100/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FUN/USD ⭐ | 0.00835 | 72.86 | +0.48% | 1.41x | 2555 | STRONG 86/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** FUN/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
