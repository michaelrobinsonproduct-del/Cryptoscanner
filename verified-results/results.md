# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T00:47:53.917356+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52419351120
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9cd992530f9bb1250f99fba7746836c1d13390d8 (atomic ledger/results publication)
**Ledger generation:** 5732 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 12.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 69.23 | 66.572 | 57.528 | +0.46% | +0.29% | 1.76x | 1.4 | 2026-12-29T00:47:50.400053+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 2 | VVV/USD | 37.019 | 63.213 | 57.538 | +0.83% | +0.55% | 1.29x | 6.5 | 2026-12-29T00:47:50.400053+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 3 | DGAI/USD | 0.72381 | 50.411 | 48.017 | +0.79% | +0.27% | 1.10x | 2.5 | 2026-12-29T00:47:50.400053+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 4 | BCH/USD | 184.64 | 49.682 | 38.769 | +0.48% | +0.74% | 1.72x | 5.4 | 2026-12-29T00:47:50.400053+00:00 | Not calibrated | STRONG 70/100 | HIGH 55/100 | Watch | WATCH |
| 5 | TRUMP/USD | 0.7704 | 49.482 | 32.334 | +0.43% | +0.43% | 2.80x | 6.5 | 2026-12-29T00:47:50.400053+00:00 | Not calibrated | STRONG 80/100 | HIGH 60/100 | Watch | WATCH |
| 6 | ALGO/USD | 0.10772 | 40.595 | 44.205 | +1.04% | +0.63% | 0.33x | 8.4 | 2026-12-29T00:47:50.400053+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 57.538 | 37.019 | +0.55% | 1.29x |
| 2 | HYPE/USD | 57.528 | 69.23 | +0.29% | 1.76x |
| 3 | DGAI/USD | 48.017 | 0.72381 | +0.27% | 1.10x |
| 4 | ALGO/USD | 44.205 | 0.10772 | +0.63% | 0.33x |
| 5 | BCH/USD | 38.769 | 184.64 | +0.74% | 1.72x |
| 6 | TRUMP/USD | 32.334 | 0.7704 | +0.43% | 2.80x |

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

- Persisted scans: 5732; predictions: 54915; observations: 3461482.
- Matured sampled outcomes across 1/6/24/48h: 167644; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1135 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52419351120 · **Generation:** 5732 · **Legacy run:** 52419351120
**Main quote time:** 2026-12-29T00:47:53.917356+00:00 · **Legacy report time:** 2026-12-29T00:48:32.842002+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 69.23 | 66.57 | +0.29% | 1.76x | STRONG 88/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 37.019 | 63.21 | +0.55% | 1.29x | STRONG 77/100 | HIGH 55/100 | Watch |
| 3 | DGAI/USD ⭐ | 0.72381 | 50.41 | +0.27% | 1.10x | STRONG 70/100 | HIGH 62/100 | Watch |
| 4 | BCH/USD ⭐ | 184.64 | 49.68 | +0.74% | 1.72x | STRONG 80/100 | HIGH 55/100 | Consider small entry |
| 5 | TRUMP/USD ⭐ | 0.7704 | 49.48 | +0.43% | 2.80x | STRONG 90/100 | HIGH 60/100 | Consider small entry |
| 6 | ALGO/USD | 0.10772 | 40.59 | +0.63% | 0.33x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 69.23 | 55.70 | +0.29% | 1.76x | 10870 | STRONG 83/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 36.984 | 48.58 | +0.55% | 1.29x | 13527 | MODERATE 69/100 | HIGH 55/100 | Watch |
| 3 | DGAI/USD ⭐ | 0.72439 | 41.93 | +0.27% | 1.10x | 42259 | MODERATE 56/100 | VERY_HIGH 74/100 | Watch |
| 4 | TRUMP/USD ⭐ | 0.7699 | 38.69 | +0.43% | 2.80x | 2362 | STRONG 84/100 | HIGH 60/100 | Consider small entry |
| 5 | STRK/USD | 0.0547 | 35.71 | +0.24% | 1.60x | 7537 | MODERATE 58/100 | HIGH 61/100 | Watch |
| 6 | BCH/USD ⭐ | 184.64 | 31.56 | +0.74% | 1.72x | 1789 | STRONG 71/100 | HIGH 55/100 | Watch |
| 7 | JTO/USD | 0.16922 | 20.93 | +0.37% | 1.10x | 1909 | WEAK 40/100 | VERY_HIGH 80/100 | Watch |

**Same-run overlap:** HYPE/USD, VVV/USD, DGAI/USD, BCH/USD, TRUMP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
