# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T05:49:06.188590+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46230443974
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 4ea4a618deaa41ccfd5d9c35f900dcc0defbe98a (atomic ledger/results publication)
**Ledger generation:** 2260 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05606 | 95.760 | 96.429 | +6.46% | +0.11% | 0.88x | 7.1 | 2026-11-29T05:48:57.738299+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 2 | HYPE/USD | 63.07 | 78.983 | 58.113 | +0.56% | +1.17% | 2.84x | 1.6 | 2026-11-29T05:48:57.738299+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ZEC/USD | 726.99 | 76.925 | 59.941 | +1.08% | +0.40% | 16.22x | 5.2 | 2026-11-29T05:48:57.738299+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | SOL/USD | 70.68 | 51.456 | 56.279 | +0.28% | +0.23% | 0.40x | 1.4 | 2026-11-29T05:48:57.738299+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | LINK/USD | 9.19319 | 46.139 | 51.798 | +1.70% | +0.33% | 0.27x | 4.9 | 2026-11-29T05:48:57.738299+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | TRX/USD | 0.30033 | 44.702 | 38.007 | +0.28% | +0.05% | 1.65x | 0.9 | 2026-11-29T05:48:57.738299+00:00 | Not calibrated | MODERATE 57/100 | HIGH 60/100 | Watch | WATCH |
| 7 | SENT/USD | 0.025525 | 41.748 | 39.207 | +1.24% | +0.54% | 0.98x | 1.6 | 2026-11-29T05:48:57.738299+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 74/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 96.429 | 0.05606 | +0.11% | 0.88x |
| 2 | ZEC/USD | 59.941 | 726.99 | +0.40% | 16.22x |
| 3 | HYPE/USD | 58.113 | 63.07 | +1.17% | 2.84x |
| 4 | SOL/USD | 56.279 | 70.68 | +0.23% | 0.40x |
| 5 | LINK/USD | 51.798 | 9.19319 | +0.33% | 0.27x |
| 6 | SENT/USD | 39.207 | 0.025525 | +0.54% | 0.98x |
| 7 | TRX/USD | 38.007 | 0.30033 | +0.05% | 1.65x |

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

- Persisted scans: 2260; predictions: 19837; observations: 1368754.
- Matured sampled outcomes across 1/6/24/48h: 49524; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 159 (sampled only; not a success-rate estimate).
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

**Writer:** 46230443974 · **Generation:** 2260 · **Legacy run:** 46230443974
**Main quote time:** 2026-11-29T05:49:06.188590+00:00 · **Legacy report time:** 2026-11-29T05:50:06.980871+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.05606 | 95.76 | +0.11% | 0.88x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 2 | HYPE/USD ⭐ | 63.07 | 78.98 | +1.17% | 2.84x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ZEC/USD ⭐ | 726.99 | 76.92 | +0.40% | 16.22x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | SOL/USD | 70.68 | 51.46 | +0.23% | 0.40x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 5 | LINK/USD | 9.19319 | 46.14 | +0.33% | 0.27x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 6 | TRX/USD | 0.30033 | 44.70 | +0.05% | 1.65x | MODERATE 57/100 | HIGH 60/100 | Watch |
| 7 | SENT/USD ⭐ | 0.025525 | 41.75 | +0.54% | 0.98x | MODERATE 61/100 | VERY_HIGH 74/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 727.2 | 72.12 | +0.89% | 9.99x | 14279 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | HYPE/USD ⭐ | 62.98 | 62.82 | +1.40% | 3.65x | 10115 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 3 | ETH/USD | 1649.64 | 62.46 | +0.37% | 2.72x | 27591 | STRONG 86/100 | HIGH 55/100 | Watch |
| 4 | XBT/USD | 59468.7 | 57.41 | +0.22% | 1.46x | 110389 | STRONG 74/100 | HIGH 55/100 | Watch |
| 5 | SENT/USD ⭐ | 0.025434 | 55.77 | +1.12% | 3.98x | 5418 | STRONG 93/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** HYPE/USD, ZEC/USD, SENT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
