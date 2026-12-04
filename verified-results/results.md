# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T04:54:34.648035+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47269377601
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 31ca75edc1d72e0e4a46b7ada1b5378c446b7980 (atomic ledger/results publication)
**Ledger generation:** 2953 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 11.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.0952 | 57.129 | 59.430 | +1.31% | +0.14% | 0.70x | 9.5 | 2026-12-04T04:54:30.878849+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | CT/USD | 0.1459 | 56.798 | 45.351 | +2.89% | -0.21% | 2.25x | 13.7 | 2026-12-04T04:54:30.878849+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | FLR/USD | 0.004447 | 48.482 | 31.677 | +0.50% | +0.36% | 3.10x | 11.2 | 2026-12-04T04:54:30.878849+00:00 | Not calibrated | STRONG 74/100 | HIGH 66/100 | Watch | WATCH |
| 4 | PEARL/USD | 1.5731 | 47.675 | 50.909 | +1.09% | +0.02% | 0.67x | 8.9 | 2026-12-04T04:54:30.878849+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | TRIA/USD | 0.002552 | 39.985 | 24.985 | +1.71% | +0.00% | 4.42x | 35.4 | 2026-12-04T04:54:30.878849+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 6 | WIF/USD | 0.1357 | 26.265 | 28.529 | +0.52% | +0.15% | 0.70x | 14.8 | 2026-12-04T04:54:30.878849+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 59.430 | 0.0952 | +0.14% | 0.70x |
| 2 | PEARL/USD | 50.909 | 1.5731 | +0.02% | 0.67x |
| 3 | CT/USD | 45.351 | 0.1459 | -0.21% | 2.25x |
| 4 | FLR/USD | 31.677 | 0.004447 | +0.36% | 3.10x |
| 5 | WIF/USD | 28.529 | 0.1357 | +0.15% | 0.70x |
| 6 | TRIA/USD | 24.985 | 0.002552 | +0.00% | 4.42x |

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

- Persisted scans: 2953; predictions: 27030; observations: 1791338.
- Matured sampled outcomes across 1/6/24/48h: 74392; gap abstentions: 29306. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 398 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47269377601 · **Generation:** 2953 · **Legacy run:** 47269377601
**Main quote time:** 2026-12-04T04:54:34.648035+00:00 · **Legacy report time:** 2026-12-04T04:55:34.091183+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.0952 | 57.13 | +0.14% | 0.70x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 2 | CT/USD | 0.1459 | 56.80 | -0.21% | 2.25x | MODERATE 53/100 | VERY_HIGH 72/100 | Watch |
| 3 | FLR/USD | 0.004447 | 48.48 | +0.36% | 3.10x | STRONG 74/100 | HIGH 66/100 | Watch |
| 4 | PEARL/USD | 1.5731 | 47.67 | +0.02% | 0.67x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |
| 5 | TRIA/USD | 0.002552 | 39.99 | +0.00% | 4.42x | MODERATE 50/100 | VERY_HIGH 79/100 | Watch |
| 6 | WIF/USD | 0.1357 | 26.27 | +0.15% | 0.70x | WEAK 28/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
