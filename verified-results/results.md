# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T23:58:41.067088+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49423976530
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5eb8dc39cfa8a42ad307e9c9d8158f64314e17b6 (atomic ledger/results publication)
**Ledger generation:** 4176 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 17.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00727 | 87.755 | 79.008 | +7.54% | +0.27% | 1.74x | 13.8 | 2026-12-14T23:58:34.414170+00:00 | Not calibrated | STRONG 84/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | STRK/USD | 0.04225 | 77.361 | 77.488 | +10.00% | +1.08% | 0.45x | 23.7 | 2026-12-14T23:58:34.414170+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | XDC/USD | 0.0246 | 44.337 | 46.188 | +2.80% | +0.37% | 0.63x | 12.2 | 2026-12-14T23:58:34.414170+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 4 | TRX/USD | 0.278363 | 38.253 | 42.955 | +0.78% | +0.11% | 0.48x | 1.5 | 2026-12-14T23:58:34.414170+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | CAP/USD | 0.128588 | 31.151 | 37.177 | +0.41% | -0.07% | 0.43x | 6.1 | 2026-12-14T23:58:34.414170+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 79.008 | 0.00727 | +0.27% | 1.74x |
| 2 | STRK/USD | 77.488 | 0.04225 | +1.08% | 0.45x |
| 3 | XDC/USD | 46.188 | 0.0246 | +0.37% | 0.63x |
| 4 | TRX/USD | 42.955 | 0.278363 | +0.11% | 0.48x |
| 5 | CAP/USD | 37.177 | 0.128588 | -0.07% | 0.43x |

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

- Persisted scans: 4176; predictions: 40129; observations: 2526298.
- Matured sampled outcomes across 1/6/24/48h: 119707; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49423976530 · **Generation:** 4176 · **Legacy run:** 49423976530
**Main quote time:** 2026-12-14T23:58:41.067088+00:00 · **Legacy report time:** 2026-12-14T23:59:09.769638+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00727 | 87.76 | +0.27% | 1.74x | STRONG 94/100 | HIGH 61/100 | Consider small entry |
| 2 | STRK/USD | 0.04225 | 77.36 | +1.08% | 0.45x | MODERATE 59/100 | VERY_HIGH 82/100 | Watch |
| 3 | XDC/USD | 0.0246 | 44.34 | +0.37% | 0.63x | MODERATE 47/100 | VERY_HIGH 81/100 | Watch |
| 4 | TRX/USD | 0.278363 | 38.25 | +0.11% | 0.48x | WEAK 39/100 | VERY_HIGH 70/100 | Watch |
| 5 | CAP/USD | 0.128588 | 31.15 | -0.07% | 0.43x | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00727 | 80.31 | +0.27% | 1.74x | 6555 | STRONG 90/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** MON/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
