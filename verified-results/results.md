# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T11:33:08.584739+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51046110912
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 3aead4554759fc69d9f660ab7ca0d29415fd3431 (atomic ledger/results publication)
**Ledger generation:** 5011 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 579; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10424 | 95.488 | 92.795 | +8.14% | +0.87% | 0.84x | 14.4 | 2026-12-22T11:33:02.478382+00:00 | Not calibrated | STRONG 73/100 | HIGH 68/100 | Watch | WATCH |
| 2 | ONDO/USD | 0.15638 | 92.787 | 91.757 | +5.89% | -0.16% | 1.18x | 9.0 | 2026-12-22T11:33:02.478382+00:00 | Not calibrated | MODERATE 56/100 | HIGH 68/100 | Watch | WATCH |
| 3 | DGAI/USD | 0.74075 | 76.184 | 71.378 | +5.15% | +0.70% | 1.13x | 17.0 | 2026-12-22T11:33:02.478382+00:00 | Not calibrated | MODERATE 68/100 | HIGH 68/100 | Watch | WATCH |
| 4 | WLD/USD | 0.259 | 75.768 | 81.484 | +8.32% | -0.76% | 0.81x | 3.9 | 2026-12-22T11:33:02.478382+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 5 | CC/USD | 0.0839 | 74.924 | 66.109 | +4.54% | +1.17% | 1.30x | 7.1 | 2026-12-22T11:33:02.478382+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 6 | ZEC/USD | 615.7 | 74.550 | 61.124 | +1.06% | -0.31% | 11.38x | 2.6 | 2026-12-22T11:33:02.478382+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 7 | TRX/USD | 0.278953 | 60.931 | 50.914 | +0.54% | +0.02% | 1.99x | 0.1 | 2026-12-22T11:33:02.478382+00:00 | Not calibrated | MODERATE 65/100 | HIGH 55/100 | Watch | WATCH |
| 8 | LTC/USD | 42.27 | 59.867 | 59.398 | +1.46% | +0.21% | 0.94x | 2.4 | 2026-12-22T11:33:02.478382+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 9 | XBT/USD | 45461.9 | 57.756 | 62.209 | +1.03% | -0.11% | 0.61x | 0.0 | 2026-12-22T11:33:02.478382+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | BNB/USD | 444.47 | 56.169 | 41.821 | +0.79% | -0.13% | 10.92x | 2.0 | 2026-12-22T11:33:02.478382+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 11 | HYPE/USD | 66.09 | 53.403 | 64.124 | +1.41% | -0.23% | 0.04x | 1.5 | 2026-12-22T11:33:02.478382+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | BCH/USD | 177.68 | 49.299 | 40.392 | +0.70% | -0.05% | 1.92x | 2.3 | 2026-12-22T11:33:02.478382+00:00 | Not calibrated | MODERATE 45/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 92.795 | 0.10424 | +0.87% | 0.84x |
| 2 | ONDO/USD | 91.757 | 0.15638 | -0.16% | 1.18x |
| 3 | WLD/USD | 81.484 | 0.259 | -0.76% | 0.81x |
| 4 | DGAI/USD | 71.378 | 0.74075 | +0.70% | 1.13x |
| 5 | CC/USD | 66.109 | 0.0839 | +1.17% | 1.30x |
| 6 | HYPE/USD | 64.124 | 66.09 | -0.23% | 0.04x |
| 7 | XBT/USD | 62.209 | 45461.9 | -0.11% | 0.61x |
| 8 | ZEC/USD | 61.124 | 615.7 | -0.31% | 11.38x |
| 9 | LTC/USD | 59.398 | 42.27 | +0.21% | 0.94x |
| 10 | TRX/USD | 50.914 | 0.278953 | +0.02% | 1.99x |
| 11 | BNB/USD | 41.821 | 444.47 | -0.13% | 10.92x |
| 12 | BCH/USD | 40.392 | 177.68 | -0.05% | 1.92x |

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

- Persisted scans: 5011; predictions: 48787; observations: 3027566.
- Matured sampled outcomes across 1/6/24/48h: 142895; gap abstentions: 48845. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1000 (sampled only; not a success-rate estimate).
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

**Writer:** 51046110912 · **Generation:** 5011 · **Legacy run:** 51046110912
**Main quote time:** 2026-12-22T11:33:08.584739+00:00 · **Legacy report time:** 2026-12-22T11:33:44.777610+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10424 | 95.49 | +0.87% | 0.84x | STRONG 73/100 | HIGH 68/100 | Watch |
| 2 | ONDO/USD | 0.15638 | 92.79 | -0.16% | 1.18x | MODERATE 56/100 | HIGH 68/100 | Watch |
| 3 | DGAI/USD ⭐ | 0.74075 | 76.18 | +0.70% | 1.13x | STRONG 78/100 | HIGH 68/100 | Watch |
| 4 | WLD/USD | 0.259 | 75.77 | -0.76% | 0.81x | WEAK 43/100 | HIGH 68/100 | Watch |
| 5 | CC/USD ⭐ | 0.0839 | 74.92 | +1.17% | 1.30x | STRONG 82/100 | HIGH 55/100 | Watch |
| 6 | ZEC/USD | 615.7 | 74.55 | -0.31% | 11.38x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 7 | TRX/USD | 0.278953 | 60.93 | +0.02% | 1.99x | MODERATE 65/100 | HIGH 55/100 | Watch |
| 8 | LTC/USD | 42.27 | 59.87 | +0.21% | 0.94x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 9 | XBT/USD | 45461.9 | 57.76 | -0.11% | 0.61x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | BNB/USD | 444.47 | 56.17 | -0.13% | 10.92x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 11 | HYPE/USD | 66.09 | 53.40 | -0.23% | 0.04x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | BCH/USD | 177.68 | 49.30 | -0.05% | 1.92x | MODERATE 45/100 | HIGH 66/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.0839 | 84.96 | +1.17% | 1.30x | 6358 | STRONG 87/100 | HIGH 55/100 | Watch |
| 2 | DGAI/USD ⭐ | 0.74044 | 80.93 | +0.70% | 1.13x | 41814 | STRONG 75/100 | VERY_HIGH 74/100 | Watch |
| 3 | PEARL/USD | 1.438 | 56.06 | +0.15% | 1.11x | 5743 | MODERATE 53/100 | HIGH 67/100 | Watch |

**Same-run overlap:** DGAI/USD, CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
