# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-28T00:32:22.559407+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52194657391
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a68b475eaaa421f78db3577402d56025507b3848 (atomic ledger/results publication)
**Ledger generation:** 5620 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 14.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XDG/USD | 0.0481335 | 69.085 | 52.590 | +0.28% | +0.30% | 42.39x | 0.0 | 2026-12-28T00:32:18.491306+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 2 | XMR/USD | 401.51 | 64.643 | 51.698 | +0.47% | +0.64% | 1.98x | 13.2 | 2026-12-28T00:32:18.491306+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 3 | MON/USD | 0.00882 | 50.908 | 31.342 | +0.46% | +0.91% | 2.62x | 11.4 | 2026-12-28T00:32:18.491306+00:00 | Not calibrated | STRONG 75/100 | HIGH 66/100 | Watch | WATCH |
| 4 | RIVER/USD | 1.3364 | 31.965 | 22.658 | +0.41% | +0.78% | 1.54x | 25.4 | 2026-12-28T00:32:18.491306+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 5 | AKT/USD | 0.346 | 23.661 | 28.019 | +0.41% | +0.64% | 0.25x | 14.5 | 2026-12-28T00:32:18.491306+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 6 | CT/USD | 0.1566 | 23.006 | 23.628 | +0.32% | +0.71% | 0.58x | 19.2 | 2026-12-28T00:32:18.491306+00:00 | Not calibrated | WEAK 37/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XDG/USD | 52.590 | 0.0481335 | +0.30% | 42.39x |
| 2 | XMR/USD | 51.698 | 401.51 | +0.64% | 1.98x |
| 3 | MON/USD | 31.342 | 0.00882 | +0.91% | 2.62x |
| 4 | AKT/USD | 28.019 | 0.346 | +0.64% | 0.25x |
| 5 | CT/USD | 23.628 | 0.1566 | +0.71% | 0.58x |
| 6 | RIVER/USD | 22.658 | 1.3364 | +0.78% | 1.54x |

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

- Persisted scans: 5620; predictions: 54254; observations: 3393775.
- Matured sampled outcomes across 1/6/24/48h: 164883; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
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

**Writer:** 52194657391 · **Generation:** 5620 · **Legacy run:** 52194657391
**Main quote time:** 2026-12-28T00:32:22.559407+00:00 · **Legacy report time:** 2026-12-28T00:32:55.337470+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD ⭐ | 0.0481335 | 69.09 | +0.30% | 42.39x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XMR/USD ⭐ | 401.51 | 64.64 | +0.64% | 1.98x | STRONG 82/100 | HIGH 61/100 | Consider small entry |
| 3 | MON/USD ⭐ | 0.00882 | 50.91 | +0.91% | 2.62x | STRONG 85/100 | HIGH 66/100 | Consider small entry |
| 4 | RIVER/USD | 1.3364 | 31.96 | +0.78% | 1.54x | MODERATE 51/100 | VERY_HIGH 72/100 | Watch |
| 5 | AKT/USD | 0.346 | 23.66 | +0.64% | 0.25x | WEAK 37/100 | VERY_HIGH 81/100 | Watch |
| 6 | CT/USD | 0.1566 | 23.01 | +0.71% | 0.58x | WEAK 37/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD ⭐ | 0.0481335 | 62.16 | +0.30% | 42.39x | 6908 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 2 | HYPE/USD | 69.33 | 55.16 | +0.12% | 1.86x | 7478 | MODERATE 63/100 | HIGH 55/100 | Watch |
| 3 | XMR/USD ⭐ | 400.81 | 46.39 | +0.64% | 1.98x | 10123 | STRONG 73/100 | HIGH 61/100 | Watch |
| 4 | MON/USD ⭐ | 0.00882 | 38.97 | +0.91% | 2.62x | 2990 | STRONG 79/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** XDG/USD, XMR/USD, MON/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
