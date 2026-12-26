# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-26T18:56:25.327853+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51992453498
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 81c623fce228c7f69f78fb3ad9770b7719abe124 (atomic ledger/results publication)
**Ledger generation:** 5500 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 17.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 180.898 | 92.012 | 78.616 | +4.13% | -0.32% | 7.03x | 10.6 | 2026-12-26T18:56:20.624938+00:00 | Not calibrated | STRONG 71/100 | HIGH 67/100 | Watch | WATCH |
| 2 | ANTS/USD | 0.5476 | 58.733 | 56.193 | +10.27% | -2.49% | 2.83x | 42.0 | 2026-12-26T18:56:20.624938+00:00 | Not calibrated | WEAK 44/100 | EXTREME 92/100 | Do nothing | WATCH |
| 3 | HYPE/USD | 70.15 | 51.872 | 56.389 | +0.30% | -0.10% | 0.60x | 1.4 | 2026-12-26T18:56:20.624938+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 4 | CAP/USD | 0.107934 | 47.779 | 54.903 | +3.01% | -0.18% | 0.38x | 5.0 | 2026-12-26T18:56:20.624938+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 5 | FUN/USD | 0.009 | 46.380 | 52.557 | +4.65% | +0.00% | 0.38x | 22.2 | 2026-12-26T18:56:20.624938+00:00 | Not calibrated | WEAK 33/100 | EXTREME 94/100 | Do nothing | WATCH |
| 6 | VVV/USD | 33.275 | 43.236 | 52.295 | +2.56% | -0.31% | 0.25x | 6.0 | 2026-12-26T18:56:20.624938+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | CC/USD | 0.08944 | 31.985 | 37.665 | +0.82% | +0.02% | 0.42x | 10.1 | 2026-12-26T18:56:20.624938+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | TON/USD | 0.737 | 21.783 | 27.347 | +0.41% | +0.00% | 0.44x | 13.6 | 2026-12-26T18:56:20.624938+00:00 | Not calibrated | WEAK 26/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 78.616 | 180.898 | -0.32% | 7.03x |
| 2 | HYPE/USD | 56.389 | 70.15 | -0.10% | 0.60x |
| 3 | ANTS/USD | 56.193 | 0.5476 | -2.49% | 2.83x |
| 4 | CAP/USD | 54.903 | 0.107934 | -0.18% | 0.38x |
| 5 | FUN/USD | 52.557 | 0.009 | +0.00% | 0.38x |
| 6 | VVV/USD | 52.295 | 33.275 | -0.31% | 0.25x |
| 7 | CC/USD | 37.665 | 0.08944 | +0.02% | 0.42x |
| 8 | TON/USD | 27.347 | 0.737 | +0.00% | 0.44x |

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

- Persisted scans: 5500; predictions: 53220; observations: 3321308.
- Matured sampled outcomes across 1/6/24/48h: 160591; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1133 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51992453498 · **Generation:** 5500 · **Legacy run:** 51992453498
**Main quote time:** 2026-12-26T18:56:25.327853+00:00 · **Legacy report time:** 2026-12-26T18:56:51.099152+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 180.898 | 92.01 | -0.32% | 7.03x | STRONG 71/100 | HIGH 67/100 | Watch |
| 2 | ANTS/USD | 0.5476 | 58.73 | -2.49% | 2.83x | WEAK 44/100 | EXTREME 92/100 | Do nothing |
| 3 | HYPE/USD | 70.15 | 51.87 | -0.10% | 0.60x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 4 | CAP/USD | 0.107934 | 47.78 | -0.18% | 0.38x | WEAK 29/100 | VERY_HIGH 81/100 | Do nothing |
| 5 | FUN/USD | 0.009 | 46.38 | +0.00% | 0.38x | WEAK 33/100 | EXTREME 94/100 | Do nothing |
| 6 | VVV/USD | 33.275 | 43.24 | -0.31% | 0.25x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | CC/USD | 0.08944 | 31.99 | +0.02% | 0.42x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | TON/USD | 0.737 | 21.78 | +0.00% | 0.44x | WEAK 26/100 | EXTREME 88/100 | Do nothing |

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
