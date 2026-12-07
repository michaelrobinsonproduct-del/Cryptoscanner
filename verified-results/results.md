# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T10:47:47.232751+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47803140478
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 1abb9dd4b787b4ed365583211cfdfe9c7ffd96cd (atomic ledger/results publication)
**Ledger generation:** 3378 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEPE/USD | 3.691e-06 | 103.263 | 88.596 | +5.19% | +0.30% | 2.32x | 5.4 | 2026-12-07T10:47:39.576295+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | VVV/USD | 24.686 | 96.841 | 81.475 | +5.20% | +0.07% | 3.80x | 8.9 | 2026-12-07T10:47:39.576295+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Watch | WATCH |
| 3 | XRP/USD | 0.80429 | 90.101 | 86.311 | +4.56% | -0.42% | 1.59x | 1.2 | 2026-12-07T10:47:39.576295+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XMR/USD | 316.77 | 82.750 | 93.935 | +6.22% | -0.71% | 0.24x | 9.2 | 2026-12-07T10:47:39.576295+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | XLM/USD | 0.123212 | 78.733 | 72.089 | +2.97% | -0.03% | 1.68x | 5.8 | 2026-12-07T10:47:39.576295+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 6 | ETH/USD | 1484.66 | 76.493 | 80.896 | +3.77% | -0.54% | 0.83x | 1.0 | 2026-12-07T10:47:39.576295+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 7 | LINK/USD | 7.64849 | 74.811 | 62.462 | +1.37% | -0.53% | 6.94x | 4.3 | 2026-12-07T10:47:39.576295+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 8 | XDG/USD | 0.0503184 | 73.216 | 73.830 | +2.70% | +0.08% | 0.90x | 0.1 | 2026-12-07T10:47:39.576295+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 9 | XBT/USD | 47596.6 | 73.147 | 73.261 | +2.61% | -0.61% | 1.29x | 0.0 | 2026-12-07T10:47:39.576295+00:00 | Not calibrated | MODERATE 47/100 | HIGH 61/100 | Watch | WATCH |
| 10 | SOL/USD | 62.08 | 70.381 | 64.840 | +1.52% | -0.54% | 1.83x | 1.6 | 2026-12-07T10:47:39.576295+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 11 | STX/USD | 0.2189 | 68.863 | 72.775 | +6.62% | -0.59% | 0.90x | 9.2 | 2026-12-07T10:47:39.576295+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 12 | ADA/USD | 0.131465 | 68.125 | 65.485 | +2.00% | -0.03% | 1.28x | 7.0 | 2026-12-07T10:47:39.576295+00:00 | Not calibrated | WEAK 44/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 93.935 | 316.77 | -0.71% | 0.24x |
| 2 | PEPE/USD | 88.596 | 3.691e-06 | +0.30% | 2.32x |
| 3 | XRP/USD | 86.311 | 0.80429 | -0.42% | 1.59x |
| 4 | VVV/USD | 81.475 | 24.686 | +0.07% | 3.80x |
| 5 | ETH/USD | 80.896 | 1484.66 | -0.54% | 0.83x |
| 6 | XDG/USD | 73.830 | 0.0503184 | +0.08% | 0.90x |
| 7 | XBT/USD | 73.261 | 47596.6 | -0.61% | 1.29x |
| 8 | STX/USD | 72.775 | 0.2189 | -0.59% | 0.90x |
| 9 | XLM/USD | 72.089 | 0.123212 | -0.03% | 1.68x |
| 10 | ADA/USD | 65.485 | 0.131465 | -0.03% | 1.28x |
| 11 | SOL/USD | 64.840 | 62.08 | -0.54% | 1.83x |
| 12 | LINK/USD | 62.462 | 7.64849 | -0.53% | 6.94x |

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

- Persisted scans: 3378; predictions: 31460; observations: 2048888.
- Matured sampled outcomes across 1/6/24/48h: 89285; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 612 (sampled only; not a success-rate estimate).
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

**Writer:** 47803140478 · **Generation:** 3378 · **Legacy run:** 47803140478
**Main quote time:** 2026-12-07T10:47:47.232751+00:00 · **Legacy report time:** 2026-12-07T10:48:17.855076+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 3.691e-06 | 103.26 | +0.30% | 2.32x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 24.686 | 96.84 | +0.07% | 3.80x | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | XRP/USD | 0.80429 | 90.10 | -0.42% | 1.59x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 4 | XMR/USD | 316.77 | 82.75 | -0.71% | 0.24x | MODERATE 46/100 | VERY_HIGH 76/100 | Watch |
| 5 | XLM/USD | 0.123212 | 78.73 | -0.03% | 1.68x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 6 | ETH/USD | 1484.66 | 76.49 | -0.54% | 0.83x | WEAK 43/100 | HIGH 68/100 | Watch |
| 7 | LINK/USD | 7.64849 | 74.81 | -0.53% | 6.94x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 8 | XDG/USD | 0.0503184 | 73.22 | +0.08% | 0.90x | MODERATE 57/100 | HIGH 62/100 | Watch |
| 9 | XBT/USD | 47596.6 | 73.15 | -0.61% | 1.29x | MODERATE 47/100 | HIGH 61/100 | Watch |
| 10 | SOL/USD | 62.08 | 70.38 | -0.54% | 1.83x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 11 | STX/USD | 0.2189 | 68.86 | -0.59% | 0.90x | WEAK 39/100 | VERY_HIGH 73/100 | Watch |
| 12 | ADA/USD | 0.131465 | 68.13 | -0.03% | 1.28x | WEAK 44/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 3.694e-06 | 95.33 | +0.30% | 2.32x | 11792 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 24.686 | 89.95 | +0.07% | 3.80x | 8702 | STRONG 95/100 | HIGH 61/100 | Watch |

**Same-run overlap:** PEPE/USD, VVV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
