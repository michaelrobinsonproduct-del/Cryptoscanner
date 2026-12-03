# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T07:13:24.146040+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47055652816
**Source SHA:** 86f1b9fa1c8d83cc2288ff50f704594675eec70a
**Previous ledger commit:** 996612ff65cae0951737d5296049fcd88b1d1ce0 (atomic ledger/results publication)
**Ledger generation:** 2828 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 11.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.08214 | 88.946 | 58.190 | +3.42% | +3.15% | 6.40x | 6.1 | 2026-12-03T07:13:21.219937+00:00 | Not calibrated | STRONG 99/100 | HIGH 65/100 | Consider small entry | WATCH |
| 2 | STRK/USD | 0.02583 | 71.899 | 48.975 | +3.65% | +1.58% | 3.02x | 19.3 | 2026-12-03T07:13:21.219937+00:00 | Not calibrated | STRONG 86/100 | HIGH 66/100 | Consider small entry | WATCH |
| 3 | PAXG/USD | 3656.11 | 56.752 | 43.061 | +0.74% | -0.26% | 6.01x | 2.5 | 2026-12-03T07:13:21.219937+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XAUT/USD | 3654.8 | 49.523 | 36.077 | +0.62% | -0.31% | 2.63x | 1.6 | 2026-12-03T07:13:21.219937+00:00 | Not calibrated | MODERATE 55/100 | HIGH 66/100 | Watch | WATCH |
| 5 | PEARL/USD | 1.4952 | 43.156 | 40.714 | +2.17% | +0.99% | 0.75x | 22.1 | 2026-12-03T07:13:21.219937+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 6 | USELESS/USD | 0.09797 | 42.416 | 35.921 | +1.14% | -0.06% | 1.68x | 21.4 | 2026-12-03T07:13:21.219937+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 7 | CT/USD | 0.1391 | 35.623 | 44.237 | +3.42% | +0.00% | 0.14x | 21.6 | 2026-12-03T07:13:21.219937+00:00 | Not calibrated | WEAK 28/100 | EXTREME 94/100 | Do nothing | WATCH |
| 8 | TRUMP/USD | 0.7847 | 33.604 | 33.518 | +1.17% | -0.37% | 1.19x | 26.8 | 2026-12-03T07:13:21.219937+00:00 | Not calibrated | WEAK 17/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 9 | SPACE/USD | 0.006734 | 28.976 | 37.479 | +0.91% | -0.86% | 0.58x | 1.5 | 2026-12-03T07:13:21.219937+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 58.190 | 0.08214 | +3.15% | 6.40x |
| 2 | STRK/USD | 48.975 | 0.02583 | +1.58% | 3.02x |
| 3 | CT/USD | 44.237 | 0.1391 | +0.00% | 0.14x |
| 4 | PAXG/USD | 43.061 | 3656.11 | -0.26% | 6.01x |
| 5 | PEARL/USD | 40.714 | 1.4952 | +0.99% | 0.75x |
| 6 | SPACE/USD | 37.479 | 0.006734 | -0.86% | 0.58x |
| 7 | XAUT/USD | 36.077 | 3654.8 | -0.31% | 2.63x |
| 8 | USELESS/USD | 35.921 | 0.09797 | -0.06% | 1.68x |
| 9 | TRUMP/USD | 33.518 | 0.7847 | -0.37% | 1.19x |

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

- Persisted scans: 2828; predictions: 25938; observations: 1715169.
- Matured sampled outcomes across 1/6/24/48h: 72613; gap abstentions: 26066. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 390 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 2; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47055652816 · **Generation:** 2828 · **Legacy run:** 47055652816
**Main quote time:** 2026-12-03T07:13:24.146040+00:00 · **Legacy report time:** 2026-12-03T07:14:03.324982+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.08214 | 88.95 | +3.15% | 6.40x | STRONG 100/100 | HIGH 65/100 | Consider small entry |
| 2 | STRK/USD ⭐ | 0.02583 | 71.90 | +1.58% | 3.02x | STRONG 96/100 | HIGH 66/100 | Consider small entry |
| 3 | PAXG/USD | 3656.11 | 56.75 | -0.26% | 6.01x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 4 | XAUT/USD | 3654.8 | 49.52 | -0.31% | 2.63x | MODERATE 55/100 | HIGH 66/100 | Watch |
| 5 | PEARL/USD | 1.4952 | 43.16 | +0.99% | 0.75x | WEAK 42/100 | VERY_HIGH 79/100 | Watch |
| 6 | USELESS/USD | 0.09797 | 42.42 | -0.06% | 1.68x | WEAK 31/100 | VERY_HIGH 73/100 | Do nothing |
| 7 | CT/USD | 0.1391 | 35.62 | +0.00% | 0.14x | WEAK 28/100 | EXTREME 94/100 | Do nothing |
| 8 | TRUMP/USD | 0.7847 | 33.60 | -0.37% | 1.19x | WEAK 17/100 | VERY_HIGH 80/100 | Do nothing |
| 9 | SPACE/USD | 0.006734 | 28.98 | -0.86% | 0.58x | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.08176 | 77.71 | +3.15% | 6.40x | 4840 | STRONG 99/100 | VERY_HIGH 71/100 | Watch |
| 2 | STRK/USD ⭐ | 0.02574 | 76.09 | +1.58% | 3.02x | 2953 | STRONG 98/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** ALGO/USD, STRK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
