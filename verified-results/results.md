# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T23:56:55.497238+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50929753434
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2451b90ebcc2d0c4fbf6205f591bf1e0c060baae (atomic ledger/results publication)
**Ledger generation:** 4942 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 15.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.08022 | 85.998 | 67.301 | +5.40% | +0.74% | 2.98x | 10.0 | 2026-12-21T23:56:51.022362+00:00 | Not calibrated | STRONG 98/100 | HIGH 60/100 | Consider small entry | WATCH |
| 2 | AUD/USD | 0.64932 | 59.798 | 44.706 | +0.45% | +0.02% | 7.02x | 0.8 | 2026-12-21T23:56:51.022362+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 3 | CAP/USD | 0.09528 | 53.028 | 56.738 | +3.86% | +0.19% | 0.53x | 2.6 | 2026-12-21T23:56:51.022362+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 4 | PIEVERSE/USD | 3.8447 | 47.445 | 42.152 | +2.04% | -0.61% | 1.83x | 10.7 | 2026-12-21T23:56:51.022362+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 5 | BILL/USD | 0.003568 | 32.236 | 37.996 | +2.79% | +0.17% | 0.34x | 25.3 | 2026-12-21T23:56:51.022362+00:00 | Not calibrated | WEAK 26/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 67.301 | 0.08022 | +0.74% | 2.98x |
| 2 | CAP/USD | 56.738 | 0.09528 | +0.19% | 0.53x |
| 3 | AUD/USD | 44.706 | 0.64932 | +0.02% | 7.02x |
| 4 | PIEVERSE/USD | 42.152 | 3.8447 | -0.61% | 1.83x |
| 5 | BILL/USD | 37.996 | 0.003568 | +0.17% | 0.34x |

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

- Persisted scans: 4942; predictions: 48141; observations: 2986084.
- Matured sampled outcomes across 1/6/24/48h: 141600; gap abstentions: 48457. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50929753434 · **Generation:** 4942 · **Legacy run:** 50929753434
**Main quote time:** 2026-12-21T23:56:55.497238+00:00 · **Legacy report time:** 2026-12-21T23:57:27.230861+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.08022 | 86.00 | +0.74% | 2.98x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | AUD/USD | 0.64932 | 59.80 | +0.02% | 7.02x | STRONG 75/100 | HIGH 55/100 | Watch |
| 3 | CAP/USD | 0.09528 | 53.03 | +0.19% | 0.53x | MODERATE 47/100 | VERY_HIGH 82/100 | Watch |
| 4 | PIEVERSE/USD | 3.8447 | 47.44 | -0.61% | 1.83x | WEAK 39/100 | VERY_HIGH 72/100 | Watch |
| 5 | BILL/USD | 0.003568 | 32.24 | +0.17% | 0.34x | WEAK 26/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.08023 | 82.87 | +0.74% | 2.98x | 3747 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | XMR/USD | 380.52 | 50.27 | +0.86% | 2.66x | 12416 | STRONG 75/100 | HIGH 61/100 | Watch |

**Same-run overlap:** CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
