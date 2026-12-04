# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T14:40:15.826352+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47355401638
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 0e7aed2d7f593c8e55a92e2bca1991ab9949243f (atomic ledger/results publication)
**Ledger generation:** 3010 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 596; OHLC screened: 18.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10105 | 86.735 | 93.565 | +7.53% | -0.12% | 0.38x | 12.9 | 2026-12-04T14:40:09.466023+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 2 | XDC/USD | 0.02636 | 83.893 | 85.275 | +9.83% | +0.08% | 0.82x | 3.8 | 2026-12-04T14:40:09.466023+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 3 | STRK/USD | 0.03498 | 45.283 | 51.349 | +2.34% | -1.38% | 1.08x | 40.1 | 2026-12-04T14:40:09.466023+00:00 | Not calibrated | WEAK 18/100 | EXTREME 94/100 | Do nothing | WATCH |
| 4 | DCR/USD | 9.842 | 32.547 | 33.645 | +0.41% | -0.17% | 0.98x | 1.0 | 2026-12-04T14:40:09.466023+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 5 | S/USD | 0.02771 | 29.628 | 31.466 | +1.39% | -2.51% | 2.07x | 18.0 | 2026-12-04T14:40:09.466023+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 83/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 93.565 | 0.10105 | -0.12% | 0.38x |
| 2 | XDC/USD | 85.275 | 0.02636 | +0.08% | 0.82x |
| 3 | STRK/USD | 51.349 | 0.03498 | -1.38% | 1.08x |
| 4 | DCR/USD | 33.645 | 9.842 | -0.17% | 0.98x |
| 5 | S/USD | 31.466 | 0.02771 | -2.51% | 2.07x |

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

- Persisted scans: 3010; predictions: 27431; observations: 1825783.
- Matured sampled outcomes across 1/6/24/48h: 75447; gap abstentions: 30030. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 407 (sampled only; not a success-rate estimate).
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

**Writer:** 47355401638 · **Generation:** 3010 · **Legacy run:** 47355401638
**Main quote time:** 2026-12-04T14:40:15.826352+00:00 · **Legacy report time:** 2026-12-04T14:40:41.557448+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10105 | 86.74 | -0.12% | 0.38x | WEAK 43/100 | VERY_HIGH 82/100 | Watch |
| 2 | XDC/USD | 0.02636 | 83.89 | +0.08% | 0.82x | MODERATE 62/100 | HIGH 62/100 | Watch |
| 3 | STRK/USD | 0.03498 | 45.28 | -1.38% | 1.08x | WEAK 18/100 | EXTREME 94/100 | Do nothing |
| 4 | DCR/USD | 9.842 | 32.55 | -0.17% | 0.98x | WEAK 21/100 | VERY_HIGH 80/100 | Do nothing |
| 5 | S/USD | 0.02771 | 29.63 | -2.51% | 2.07x | WEAK 40/100 | VERY_HIGH 83/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | GBP/USD | 1.29876 | 53.59 | +0.08% | 1.02x | 31069 | MODERATE 52/100 | HIGH 62/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
