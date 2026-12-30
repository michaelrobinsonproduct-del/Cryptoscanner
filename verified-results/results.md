# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T12:09:45.511466+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52746171083
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 60a272f331d9bd52ded5181090a8df658e15b09c (atomic ledger/results publication)
**Ledger generation:** 5938 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PENGU/USD | 0.003542 | 104.444 | 94.011 | +8.09% | -0.28% | 2.18x | 5.6 | 2026-12-30T12:09:39.599818+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.04365 | 101.211 | 98.855 | +6.96% | -1.13% | 1.80x | 2.3 | 2026-12-30T12:09:39.599818+00:00 | Not calibrated | STRONG 70/100 | HIGH 65/100 | Watch | WATCH |
| 3 | CC/USD | 0.09734 | 97.775 | 94.094 | +8.66% | -0.37% | 1.55x | 7.2 | 2026-12-30T12:09:39.599818+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ZEC/USD | 944.73 | 96.350 | 98.095 | +9.24% | -0.34% | 1.00x | 3.8 | 2026-12-30T12:09:39.599818+00:00 | Not calibrated | MODERATE 53/100 | HIGH 68/100 | Watch | WATCH |
| 5 | ALGO/USD | 0.11901 | 94.481 | 83.024 | +4.73% | -0.71% | 10.90x | 10.1 | 2026-12-30T12:09:39.599818+00:00 | Not calibrated | STRONG 72/100 | HIGH 67/100 | Watch | WATCH |
| 6 | NEAR/USD | 2.4565 | 94.361 | 97.557 | +7.76% | -0.03% | 0.70x | 4.9 | 2026-12-30T12:09:39.599818+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | DASH/USD | 32.542 | 86.859 | 88.946 | +11.43% | +0.51% | 0.54x | 4.6 | 2026-12-30T12:09:39.599818+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | OP/USD | 0.06615 | 81.207 | 71.698 | +8.16% | +1.19% | 1.35x | 10.6 | 2026-12-30T12:09:39.599818+00:00 | Not calibrated | STRONG 81/100 | HIGH 66/100 | Watch | WATCH |
| 9 | ENA/USD | 0.1256 | 74.879 | 79.100 | +7.53% | +0.00% | 0.58x | 8.0 | 2026-12-30T12:09:39.599818+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XPL/USD | 0.02533 | 68.547 | 74.038 | +7.06% | -0.90% | 0.90x | 3.9 | 2026-12-30T12:09:39.599818+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 11 | ETH/USD | 1579.8 | 66.872 | 74.840 | +2.84% | -0.27% | 0.34x | 0.1 | 2026-12-30T12:09:39.599818+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | SOL/USD | 60.34 | 66.322 | 66.448 | +1.75% | -0.21% | 1.09x | 1.7 | 2026-12-30T12:09:39.599818+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 98.855 | 0.04365 | -1.13% | 1.80x |
| 2 | ZEC/USD | 98.095 | 944.73 | -0.34% | 1.00x |
| 3 | NEAR/USD | 97.557 | 2.4565 | -0.03% | 0.70x |
| 4 | CC/USD | 94.094 | 0.09734 | -0.37% | 1.55x |
| 5 | PENGU/USD | 94.011 | 0.003542 | -0.28% | 2.18x |
| 6 | DASH/USD | 88.946 | 32.542 | +0.51% | 0.54x |
| 7 | ALGO/USD | 83.024 | 0.11901 | -0.71% | 10.90x |
| 8 | ENA/USD | 79.100 | 0.1256 | +0.00% | 0.58x |
| 9 | ETH/USD | 74.840 | 1579.8 | -0.27% | 0.34x |
| 10 | XPL/USD | 74.038 | 0.02533 | -0.90% | 0.90x |
| 11 | OP/USD | 71.698 | 0.06615 | +1.19% | 1.35x |
| 12 | SOL/USD | 66.448 | 60.34 | -0.21% | 1.09x |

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

- Persisted scans: 5938; predictions: 57286; observations: 3586032.
- Matured sampled outcomes across 1/6/24/48h: 174644; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1171 (sampled only; not a success-rate estimate).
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

**Writer:** 52746171083 · **Generation:** 5938 · **Legacy run:** 52746171083
**Main quote time:** 2026-12-30T12:09:45.511466+00:00 · **Legacy report time:** 2026-12-30T12:10:19.677913+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PENGU/USD | 0.003542 | 104.44 | -0.28% | 2.18x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | NIGHT/USD | 0.04365 | 101.21 | -1.13% | 1.80x | STRONG 70/100 | HIGH 65/100 | Watch |
| 3 | CC/USD | 0.09734 | 97.77 | -0.37% | 1.55x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 4 | ZEC/USD | 944.73 | 96.35 | -0.34% | 1.00x | MODERATE 53/100 | HIGH 68/100 | Watch |
| 5 | ALGO/USD | 0.11901 | 94.48 | -0.71% | 10.90x | STRONG 72/100 | HIGH 67/100 | Watch |
| 6 | NEAR/USD | 2.4565 | 94.36 | -0.03% | 0.70x | MODERATE 52/100 | VERY_HIGH 76/100 | Watch |
| 7 | DASH/USD | 32.542 | 86.86 | +0.51% | 0.54x | STRONG 73/100 | VERY_HIGH 70/100 | Watch |
| 8 | OP/USD | 0.06615 | 81.21 | +1.19% | 1.35x | STRONG 81/100 | HIGH 66/100 | Watch |
| 9 | ENA/USD | 0.1256 | 74.88 | +0.00% | 0.58x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 10 | XPL/USD | 0.02533 | 68.55 | -0.90% | 0.90x | WEAK 39/100 | VERY_HIGH 80/100 | Watch |
| 11 | ETH/USD | 1579.8 | 66.87 | -0.27% | 0.34x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 12 | SOL/USD | 60.34 | 66.32 | -0.21% | 1.09x | WEAK 43/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD | 0.00359 | 91.51 | +1.14% | 4.53x | 5985 | STRONG 96/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
