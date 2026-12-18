# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T04:41:20.819566+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50225682169
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a0462851e5d981244f287d03b9b3892f08e3f7c9 (atomic ledger/results publication)
**Ledger generation:** 4556 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 599; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LINK/USD | 7.54005 | 78.051 | 62.181 | +1.22% | +0.17% | 9.56x | 2.7 | 2026-12-18T04:41:14.132160+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ENA/USD | 0.1179 | 76.681 | 61.056 | +2.08% | +0.68% | 2.22x | 17.0 | 2026-12-18T04:41:14.132160+00:00 | Not calibrated | STRONG 88/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | HYPE/USD | 62.96 | 75.917 | 59.245 | +0.72% | +0.33% | 8.05x | 1.6 | 2026-12-18T04:41:14.132160+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | WLD/USD | 0.2276 | 71.117 | 56.773 | +2.85% | -0.13% | 5.83x | 13.2 | 2026-12-18T04:41:14.132160+00:00 | Not calibrated | MODERATE 61/100 | HIGH 67/100 | Watch | WATCH |
| 5 | DOT/USD | 0.5778 | 63.958 | 48.525 | +1.44% | +0.09% | 9.71x | 3.5 | 2026-12-18T04:41:14.132160+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 6 | SUI/USD | 0.5654 | 56.493 | 63.399 | +1.33% | +0.14% | 0.24x | 1.8 | 2026-12-18T04:41:14.132160+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | ADA/USD | 0.127926 | 55.955 | 58.888 | +0.76% | +0.05% | 0.68x | 2.8 | 2026-12-18T04:41:14.132160+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | NEAR/USD | 2.2563 | 55.261 | 61.325 | +1.19% | +0.35% | 0.22x | 4.0 | 2026-12-18T04:41:14.132160+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | STX/USD | 0.1832 | 52.976 | 58.550 | +5.05% | -0.22% | 0.55x | 21.9 | 2026-12-18T04:41:14.132160+00:00 | Not calibrated | WEAK 21/100 | EXTREME 93/100 | Do nothing | WATCH |
| 10 | NIGHT/USD | 0.03548 | 48.317 | 55.006 | +1.37% | -0.14% | 0.40x | 2.8 | 2026-12-18T04:41:14.132160+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | FIL/USD | 0.4323 | 39.340 | 33.329 | +0.28% | +0.00% | 1.60x | 9.3 | 2026-12-18T04:41:14.132160+00:00 | Not calibrated | MODERATE 55/100 | HIGH 60/100 | Watch | WATCH |
| 12 | AUD/USD | 0.64662 | 36.767 | 41.293 | +0.31% | +0.04% | 0.53x | 1.2 | 2026-12-18T04:41:14.132160+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SUI/USD | 63.399 | 0.5654 | +0.14% | 0.24x |
| 2 | LINK/USD | 62.181 | 7.54005 | +0.17% | 9.56x |
| 3 | NEAR/USD | 61.325 | 2.2563 | +0.35% | 0.22x |
| 4 | ENA/USD | 61.056 | 0.1179 | +0.68% | 2.22x |
| 5 | HYPE/USD | 59.245 | 62.96 | +0.33% | 8.05x |
| 6 | ADA/USD | 58.888 | 0.127926 | +0.05% | 0.68x |
| 7 | STX/USD | 58.550 | 0.1832 | -0.22% | 0.55x |
| 8 | WLD/USD | 56.773 | 0.2276 | -0.13% | 5.83x |
| 9 | NIGHT/USD | 55.006 | 0.03548 | -0.14% | 0.40x |
| 10 | DOT/USD | 48.525 | 0.5778 | +0.09% | 9.71x |
| 11 | AUD/USD | 41.293 | 0.64662 | +0.04% | 0.53x |
| 12 | FIL/USD | 33.329 | 0.4323 | +0.00% | 1.60x |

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

- Persisted scans: 4556; predictions: 44543; observations: 2753543.
- Matured sampled outcomes across 1/6/24/48h: 132863; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 50225682169 · **Generation:** 4556 · **Legacy run:** 50225682169
**Main quote time:** 2026-12-18T04:41:20.819566+00:00 · **Legacy report time:** 2026-12-18T04:41:55.905209+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LINK/USD ⭐ | 7.54005 | 78.05 | +0.17% | 9.56x | STRONG 94/100 | HIGH 55/100 | Watch |
| 2 | ENA/USD ⭐ | 0.1179 | 76.68 | +0.68% | 2.22x | STRONG 98/100 | HIGH 61/100 | Consider small entry |
| 3 | HYPE/USD | 62.96 | 75.92 | +0.33% | 8.05x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 4 | WLD/USD | 0.2276 | 71.12 | -0.13% | 5.83x | MODERATE 61/100 | HIGH 67/100 | Watch |
| 5 | DOT/USD | 0.5778 | 63.96 | +0.09% | 9.71x | STRONG 77/100 | HIGH 55/100 | Watch |
| 6 | SUI/USD | 0.5654 | 56.49 | +0.14% | 0.24x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 7 | ADA/USD | 0.127926 | 55.96 | +0.05% | 0.68x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 8 | NEAR/USD | 2.2563 | 55.26 | +0.35% | 0.22x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 9 | STX/USD | 0.1832 | 52.98 | -0.22% | 0.55x | WEAK 21/100 | EXTREME 93/100 | Do nothing |
| 10 | NIGHT/USD | 0.03548 | 48.32 | -0.14% | 0.40x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | FIL/USD | 0.4323 | 39.34 | +0.00% | 1.60x | MODERATE 55/100 | HIGH 60/100 | Watch |
| 12 | AUD/USD | 0.64662 | 36.77 | +0.04% | 0.53x | WEAK 38/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00816 | 70.96 | +0.25% | 4.78x | 9761 | STRONG 85/100 | HIGH 61/100 | Consider small entry |
| 2 | ENA/USD ⭐ | 0.1179 | 68.87 | +0.68% | 2.22x | 8355 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 3 | LINK/USD ⭐ | 7.54005 | 68.34 | +0.17% | 9.56x | 7653 | STRONG 89/100 | HIGH 55/100 | Watch |

**Same-run overlap:** LINK/USD, ENA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
