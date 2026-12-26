# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-26T22:51:52.921807+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52020009803
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** afaf759ad03f009f9d283994adb58a807de198a9 (atomic ledger/results publication)
**Ledger generation:** 5515 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 12.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 185.9397 | 99.752 | 95.786 | +7.03% | +1.60% | 0.60x | 8.4 | 2026-12-26T22:51:48.904537+00:00 | Not calibrated | STRONG 80/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | UNI/USD | 4.5145 | 60.346 | 42.149 | +0.98% | +0.64% | 5.09x | 5.5 | 2026-12-26T22:51:48.904537+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 3 | VVV/USD | 33.083 | 60.273 | 48.335 | +1.97% | +0.26% | 2.07x | 8.2 | 2026-12-26T22:51:48.904537+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 4 | CAP/USD | 0.107997 | 56.220 | 45.757 | +3.07% | +0.07% | 2.01x | 22.4 | 2026-12-26T22:51:48.904537+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 5 | NIGHT/USD | 0.0382 | 43.616 | 42.115 | +1.06% | +0.61% | 0.85x | 2.6 | 2026-12-26T22:51:48.904537+00:00 | Not calibrated | MODERATE 52/100 | HIGH 67/100 | Watch | WATCH |
| 6 | CC/USD | 0.08991 | 36.307 | 43.920 | +1.35% | -0.25% | 0.37x | 4.4 | 2026-12-26T22:51:48.904537+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | FUN/USD | 0.00884 | 29.757 | 33.832 | +2.79% | -0.23% | 0.71x | 33.9 | 2026-12-26T22:51:48.904537+00:00 | Not calibrated | WEAK 10/100 | EXTREME 100/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 95.786 | 185.9397 | +1.60% | 0.60x |
| 2 | VVV/USD | 48.335 | 33.083 | +0.26% | 2.07x |
| 3 | CAP/USD | 45.757 | 0.107997 | +0.07% | 2.01x |
| 4 | CC/USD | 43.920 | 0.08991 | -0.25% | 0.37x |
| 5 | UNI/USD | 42.149 | 4.5145 | +0.64% | 5.09x |
| 6 | NIGHT/USD | 42.115 | 0.0382 | +0.61% | 0.85x |
| 7 | FUN/USD | 33.832 | 0.00884 | -0.23% | 0.71x |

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

- Persisted scans: 5515; predictions: 53306; observations: 3330359.
- Matured sampled outcomes across 1/6/24/48h: 161187; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1133 (sampled only; not a success-rate estimate).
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

**Writer:** 52020009803 · **Generation:** 5515 · **Legacy run:** 52020009803
**Main quote time:** 2026-12-26T22:51:52.921807+00:00 · **Legacy report time:** 2026-12-26T22:52:21.595291+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 185.9397 | 99.75 | +1.60% | 0.60x | STRONG 80/100 | VERY_HIGH 70/100 | Watch |
| 2 | UNI/USD ⭐ | 4.5145 | 60.35 | +0.64% | 5.09x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 3 | VVV/USD ⭐ | 33.083 | 60.27 | +0.26% | 2.07x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 4 | CAP/USD ⭐ | 0.107997 | 56.22 | +0.07% | 2.01x | STRONG 73/100 | VERY_HIGH 72/100 | Watch |
| 5 | NIGHT/USD | 0.0382 | 43.62 | +0.61% | 0.85x | MODERATE 52/100 | HIGH 67/100 | Watch |
| 6 | CC/USD | 0.08991 | 36.31 | -0.25% | 0.37x | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | FUN/USD | 0.00884 | 29.76 | -0.23% | 0.71x | WEAK 10/100 | EXTREME 100/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD ⭐ | 0.108006 | 66.49 | +0.07% | 2.01x | 4773 | STRONG 83/100 | HIGH 66/100 | Watch |
| 2 | VVV/USD ⭐ | 33.083 | 55.85 | +0.26% | 2.07x | 3682 | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 3 | UNI/USD ⭐ | 4.5138 | 51.76 | +0.64% | 5.09x | 3496 | STRONG 91/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** UNI/USD, VVV/USD, CAP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
