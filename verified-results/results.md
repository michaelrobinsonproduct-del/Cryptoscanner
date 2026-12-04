# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T08:29:20.753339+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47297275301
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 4ed901623cc880abb6e63192acc19d23c5b311be (atomic ledger/results publication)
**Ledger generation:** 2974 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 12.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.0984 | 83.667 | 80.379 | +4.71% | -0.44% | 1.55x | 15.2 | 2026-12-04T08:29:16.375813+00:00 | Not calibrated | MODERATE 57/100 | HIGH 67/100 | Watch | WATCH |
| 2 | RARE/USD | 0.01162 | 72.944 | 62.751 | +7.20% | +2.22% | 0.91x | 26.0 | 2026-12-04T08:29:16.375813+00:00 | Not calibrated | MODERATE 56/100 | EXTREME 86/100 | Do nothing | WATCH |
| 3 | PIEVERSE/USD | 2.5942 | 53.543 | 34.929 | +1.17% | +1.68% | 2.02x | 12.3 | 2026-12-04T08:29:16.375813+00:00 | Not calibrated | STRONG 77/100 | HIGH 66/100 | Watch | WATCH |
| 4 | CAP/USD | 0.090346 | 52.954 | 33.688 | +0.34% | +0.85% | 10.97x | 2.7 | 2026-12-04T08:29:16.375813+00:00 | Not calibrated | STRONG 81/100 | HIGH 60/100 | Watch | WATCH |
| 5 | STABLE/USD | 0.02217 | 45.835 | 35.103 | +2.40% | +0.14% | 2.01x | 27.1 | 2026-12-04T08:29:16.375813+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 6 | TRIA/USD | 0.00253 | 23.858 | 24.700 | +0.84% | +0.79% | 0.52x | 23.7 | 2026-12-04T08:29:16.375813+00:00 | Not calibrated | WEAK 32/100 | EXTREME 94/100 | Do nothing | WATCH |
| 7 | FIGHT/USD | 0.02009 | 23.337 | 18.157 | +0.30% | +0.65% | 1.19x | 44.8 | 2026-12-04T08:29:16.375813+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 84/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 80.379 | 0.0984 | -0.44% | 1.55x |
| 2 | RARE/USD | 62.751 | 0.01162 | +2.22% | 0.91x |
| 3 | STABLE/USD | 35.103 | 0.02217 | +0.14% | 2.01x |
| 4 | PIEVERSE/USD | 34.929 | 2.5942 | +1.68% | 2.02x |
| 5 | CAP/USD | 33.688 | 0.090346 | +0.85% | 10.97x |
| 6 | TRIA/USD | 24.700 | 0.00253 | +0.79% | 0.52x |
| 7 | FIGHT/USD | 18.157 | 0.02009 | +0.65% | 1.19x |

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

- Persisted scans: 2974; predictions: 27155; observations: 1804127.
- Matured sampled outcomes across 1/6/24/48h: 74779; gap abstentions: 29653. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 406 (sampled only; not a success-rate estimate).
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

**Writer:** 47297275301 · **Generation:** 2974 · **Legacy run:** 47297275301
**Main quote time:** 2026-12-04T08:29:20.753339+00:00 · **Legacy report time:** 2026-12-04T08:30:13.806810+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.0984 | 83.67 | -0.44% | 1.55x | MODERATE 67/100 | HIGH 67/100 | Watch |
| 2 | RARE/USD ⭐ | 0.01162 | 72.94 | +2.22% | 0.91x | MODERATE 66/100 | EXTREME 86/100 | Do nothing |
| 3 | PIEVERSE/USD | 2.5942 | 53.54 | +1.68% | 2.02x | STRONG 77/100 | HIGH 66/100 | Watch |
| 4 | CAP/USD | 0.090346 | 52.95 | +0.85% | 10.97x | STRONG 81/100 | HIGH 60/100 | Watch |
| 5 | STABLE/USD | 0.02217 | 45.84 | +0.14% | 2.01x | MODERATE 58/100 | VERY_HIGH 72/100 | Watch |
| 6 | TRIA/USD | 0.00253 | 23.86 | +0.79% | 0.52x | WEAK 32/100 | EXTREME 94/100 | Do nothing |
| 7 | FIGHT/USD | 0.02009 | 23.34 | +0.65% | 1.19x | WEAK 32/100 | VERY_HIGH 84/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.09845 | 86.56 | +0.19% | 1.25x | 52528 | STRONG 78/100 | HIGH 62/100 | Watch |
| 2 | RARE/USD ⭐ | 0.01159 | 74.19 | +1.31% | 1.08x | 2579 | STRONG 72/100 | EXTREME 86/100 | Do nothing |

**Same-run overlap:** ALGO/USD, RARE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
