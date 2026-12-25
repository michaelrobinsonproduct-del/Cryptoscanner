# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T00:25:39.167469+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51692942670
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 8df1406b47fc9ee720ce0bce98c40076227434d6 (atomic ledger/results publication)
**Ledger generation:** 5326 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PUMP/USD | 0.003216 | 71.758 | 52.841 | +1.00% | +0.78% | 9.20x | 3.1 | 2026-12-25T00:25:31.798285+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | NIGHT/USD | 0.03642 | 56.774 | 49.273 | +0.30% | +0.30% | 1.60x | 2.7 | 2026-12-25T00:25:31.798285+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 3 | XMR/USD | 386.44 | 54.100 | 52.682 | +0.59% | +0.29% | 1.00x | 12.9 | 2026-12-25T00:25:31.798285+00:00 | Not calibrated | MODERATE 52/100 | HIGH 68/100 | Watch | WATCH |
| 4 | QNT/USD | 119.66 | 53.772 | 42.324 | +0.43% | +0.43% | 1.93x | 8.4 | 2026-12-25T00:25:31.798285+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 5 | DGAI/USD | 0.66911 | 47.722 | 44.484 | +1.65% | +0.65% | 1.00x | 18.5 | 2026-12-25T00:25:31.798285+00:00 | Not calibrated | MODERATE 49/100 | HIGH 68/100 | Watch | WATCH |
| 6 | LIGHTER/USD | 2.634 | 46.966 | 46.176 | +1.97% | +1.20% | 0.48x | 7.6 | 2026-12-25T00:25:31.798285+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 7 | ENA/USD | 0.1318 | 46.020 | 52.759 | +0.76% | +0.46% | 0.10x | 15.2 | 2026-12-25T00:25:31.798285+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PUMP/USD | 52.841 | 0.003216 | +0.78% | 9.20x |
| 2 | ENA/USD | 52.759 | 0.1318 | +0.46% | 0.10x |
| 3 | XMR/USD | 52.682 | 386.44 | +0.29% | 1.00x |
| 4 | NIGHT/USD | 49.273 | 0.03642 | +0.30% | 1.60x |
| 5 | LIGHTER/USD | 46.176 | 2.634 | +1.20% | 0.48x |
| 6 | DGAI/USD | 44.484 | 0.66911 | +0.65% | 1.00x |
| 7 | QNT/USD | 42.324 | 119.66 | +0.43% | 1.93x |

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

- Persisted scans: 5326; predictions: 51636; observations: 3216389.
- Matured sampled outcomes across 1/6/24/48h: 153385; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1131 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 17; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51692942670 · **Generation:** 5326 · **Legacy run:** 51692942670
**Main quote time:** 2026-12-25T00:25:39.167469+00:00 · **Legacy report time:** 2026-12-25T00:26:03.189110+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD ⭐ | 0.003216 | 71.76 | +0.78% | 9.20x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NIGHT/USD ⭐ | 0.03642 | 56.77 | +0.30% | 1.60x | STRONG 83/100 | HIGH 55/100 | Consider small entry |
| 3 | XMR/USD | 386.44 | 54.10 | +0.29% | 1.00x | MODERATE 52/100 | HIGH 68/100 | Watch |
| 4 | QNT/USD ⭐ | 119.66 | 53.77 | +0.43% | 1.93x | STRONG 82/100 | HIGH 55/100 | Consider small entry |
| 5 | DGAI/USD | 0.66911 | 47.72 | +0.65% | 1.00x | MODERATE 49/100 | HIGH 68/100 | Watch |
| 6 | LIGHTER/USD | 2.634 | 46.97 | +1.20% | 0.48x | MODERATE 53/100 | VERY_HIGH 75/100 | Watch |
| 7 | ENA/USD | 0.1318 | 46.02 | +0.46% | 0.10x | MODERATE 48/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZBCN/USD | 0.001453 | 72.33 | +2.39% | 24.39x | 2398 | STRONG 76/100 | EXTREME 89/100 | Do nothing |
| 2 | PUMP/USD ⭐ | 0.003216 | 63.62 | +0.78% | 9.20x | 7718 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 3 | NIGHT/USD ⭐ | 0.03642 | 49.56 | +0.30% | 1.60x | 19013 | STRONG 80/100 | HIGH 55/100 | Consider small entry |
| 4 | QNT/USD ⭐ | 119.66 | 40.25 | +0.43% | 1.93x | 4068 | STRONG 75/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** PUMP/USD, NIGHT/USD, QNT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
