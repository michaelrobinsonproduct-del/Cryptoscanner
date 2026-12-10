# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T21:25:52.983723+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48650053038
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c9fcdcff7f492ca3bec7514f4ce14a7f8b4f2a67 (atomic ledger/results publication)
**Ledger generation:** 3722 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 595; OHLC screened: 14.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10307 | 111.323 | 94.937 | +9.57% | +1.20% | 2.04x | 6.8 | 2026-12-10T21:25:47.900060+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | CAP/USD | 0.100399 | 84.083 | 83.514 | +7.80% | -0.19% | 1.15x | 4.1 | 2026-12-10T21:25:47.900060+00:00 | Not calibrated | MODERATE 52/100 | HIGH 68/100 | Watch | WATCH |
| 3 | GRASS/USD | 0.3057 | 72.791 | 72.629 | +7.94% | +0.76% | 0.64x | 16.4 | 2026-12-10T21:25:47.900060+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 4 | APE/USD | 0.05159 | 56.280 | 66.513 | +6.07% | -0.87% | 0.41x | 17.5 | 2026-12-10T21:25:47.900060+00:00 | Not calibrated | WEAK 28/100 | EXTREME 87/100 | Do nothing | WATCH |
| 5 | LTC/USD | 36.11 | 50.586 | 56.324 | +0.58% | -0.25% | 0.55x | 5.5 | 2026-12-10T21:25:47.900060+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | FET/USD | 0.0891 | 44.100 | 48.274 | +2.53% | +0.00% | 0.58x | 22.5 | 2026-12-10T21:25:47.900060+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 82/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 94.937 | 0.10307 | +1.20% | 2.04x |
| 2 | CAP/USD | 83.514 | 0.100399 | -0.19% | 1.15x |
| 3 | GRASS/USD | 72.629 | 0.3057 | +0.76% | 0.64x |
| 4 | APE/USD | 66.513 | 0.05159 | -0.87% | 0.41x |
| 5 | LTC/USD | 56.324 | 36.11 | -0.25% | 0.55x |
| 6 | FET/USD | 48.274 | 0.0891 | +0.00% | 0.58x |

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

- Persisted scans: 3722; predictions: 35012; observations: 2253703.
- Matured sampled outcomes across 1/6/24/48h: 99086; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 652 (sampled only; not a success-rate estimate).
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

**Writer:** 48650053038 · **Generation:** 3722 · **Legacy run:** 48650053038
**Main quote time:** 2026-12-10T21:25:52.983723+00:00 · **Legacy report time:** 2026-12-10T21:26:35.536036+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10307 | 111.32 | +1.20% | 2.04x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | CAP/USD | 0.100399 | 84.08 | -0.19% | 1.15x | MODERATE 52/100 | HIGH 68/100 | Watch |
| 3 | GRASS/USD | 0.3057 | 72.79 | +0.76% | 0.64x | MODERATE 61/100 | VERY_HIGH 81/100 | Watch |
| 4 | APE/USD | 0.05159 | 56.28 | -0.87% | 0.41x | WEAK 28/100 | EXTREME 87/100 | Do nothing |
| 5 | LTC/USD | 36.11 | 50.59 | -0.25% | 0.55x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | FET/USD | 0.0891 | 44.10 | +0.00% | 0.58x | WEAK 32/100 | VERY_HIGH 82/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10313 | 91.79 | +1.20% | 2.04x | 11151 | STRONG 100/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** ALGO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
