# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-26T17:28:31.881895+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51981568959
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1299e239b107e6af96fa01b8b83804c2a04c6148 (atomic ledger/results publication)
**Ledger generation:** 5494 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 16.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.0381 | 64.439 | 39.309 | +0.79% | +2.03% | 7.05x | 2.6 | 2026-12-26T17:28:25.880008+00:00 | Not calibrated | STRONG 87/100 | HIGH 60/100 | Watch | WATCH |
| 2 | TAO/USD | 177.7042 | 56.502 | 67.300 | +2.29% | -0.32% | 0.08x | 7.4 | 2026-12-26T17:28:25.880008+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 3 | HYPE/USD | 70.19 | 50.409 | 56.077 | +0.36% | +0.04% | 0.41x | 2.8 | 2026-12-26T17:28:25.880008+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | CAP/USD | 0.107697 | 47.775 | 57.362 | +2.78% | +0.07% | 0.01x | 1.9 | 2026-12-26T17:28:25.880008+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | KAS/USD | 0.02459 | 47.547 | 32.344 | +0.90% | +0.04% | 4.98x | 12.2 | 2026-12-26T17:28:25.880008+00:00 | Not calibrated | MODERATE 64/100 | HIGH 66/100 | Watch | WATCH |
| 6 | CC/USD | 0.08949 | 45.871 | 40.147 | +0.88% | -0.31% | 1.73x | 6.7 | 2026-12-26T17:28:25.880008+00:00 | Not calibrated | WEAK 43/100 | HIGH 61/100 | Watch | WATCH |
| 7 | FUN/USD | 0.009 | 43.733 | 46.880 | +4.65% | -0.87% | 1.12x | 33.4 | 2026-12-26T17:28:25.880008+00:00 | Not calibrated | WEAK 22/100 | EXTREME 92/100 | Do nothing | WATCH |
| 8 | TON/USD | 0.738 | 27.587 | 28.287 | +0.55% | +0.55% | 0.66x | 13.6 | 2026-12-26T17:28:25.880008+00:00 | Not calibrated | WEAK 39/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 67.300 | 177.7042 | -0.32% | 0.08x |
| 2 | CAP/USD | 57.362 | 0.107697 | +0.07% | 0.01x |
| 3 | HYPE/USD | 56.077 | 70.19 | +0.04% | 0.41x |
| 4 | FUN/USD | 46.880 | 0.009 | -0.87% | 1.12x |
| 5 | CC/USD | 40.147 | 0.08949 | -0.31% | 1.73x |
| 6 | NIGHT/USD | 39.309 | 0.0381 | +2.03% | 7.05x |
| 7 | KAS/USD | 32.344 | 0.02459 | +0.04% | 4.98x |
| 8 | TON/USD | 28.287 | 0.738 | +0.55% | 0.66x |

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

- Persisted scans: 5494; predictions: 53183; observations: 3317690.
- Matured sampled outcomes across 1/6/24/48h: 160388; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1133 (sampled only; not a success-rate estimate).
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

**Writer:** 51981568959 · **Generation:** 5494 · **Legacy run:** 51981568959
**Main quote time:** 2026-12-26T17:28:31.881895+00:00 · **Legacy report time:** 2026-12-26T17:28:56.909118+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.0381 | 64.44 | +2.03% | 7.05x | STRONG 97/100 | HIGH 60/100 | Consider small entry |
| 2 | TAO/USD | 177.7042 | 56.50 | -0.32% | 0.08x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 3 | HYPE/USD | 70.19 | 50.41 | +0.04% | 0.41x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |
| 4 | CAP/USD | 0.107697 | 47.77 | +0.07% | 0.01x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |
| 5 | KAS/USD | 0.02459 | 47.55 | +0.04% | 4.98x | MODERATE 64/100 | HIGH 66/100 | Watch |
| 6 | CC/USD | 0.08949 | 45.87 | -0.31% | 1.73x | WEAK 43/100 | HIGH 61/100 | Watch |
| 7 | FUN/USD | 0.009 | 43.73 | -0.87% | 1.12x | WEAK 22/100 | EXTREME 92/100 | Do nothing |
| 8 | TON/USD | 0.738 | 27.59 | +0.55% | 0.66x | WEAK 39/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03801 | 55.51 | +2.03% | 7.05x | 12957 | STRONG 93/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
