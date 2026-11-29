# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T17:19:06.553502+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46288491878
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 877036f8854c13427b72a453fa8a7e53e20f5c62 (atomic ledger/results publication)
**Ledger generation:** 2330 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 65.53 | 81.549 | 84.836 | +4.48% | +0.52% | 0.41x | 3.1 | 2026-11-29T17:19:00.494091+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | ZEC/USD | 743.25 | 81.463 | 76.695 | +3.34% | +0.16% | 1.40x | 3.4 | 2026-11-29T17:19:00.494091+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 3 | TAO/USD | 185.504 | 81.413 | 64.757 | +2.03% | +0.33% | 4.84x | 5.0 | 2026-11-29T17:19:00.494091+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | NIGHT/USD | 0.05452 | 78.970 | 78.808 | +3.53% | -1.36% | 1.69x | 1.8 | 2026-11-29T17:19:00.494091+00:00 | Not calibrated | MODERATE 59/100 | HIGH 65/100 | Do nothing | WATCH |
| 5 | XBT/USD | 59935.6 | 76.022 | 62.218 | +1.03% | +0.03% | 2.36x | 0.0 | 2026-11-29T17:19:00.494091+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XDG/USD | 0.0578939 | 75.262 | 62.478 | +2.09% | +0.04% | 2.26x | 0.7 | 2026-11-29T17:19:00.494091+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 7 | XRP/USD | 0.94535 | 74.715 | 59.493 | +0.65% | +0.04% | 3.48x | 0.1 | 2026-11-29T17:19:00.494091+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 8 | LINK/USD | 9.20796 | 72.356 | 56.535 | +1.86% | +0.16% | 8.00x | 3.7 | 2026-11-29T17:19:00.494091+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 9 | SOL/USD | 71.94 | 65.776 | 68.805 | +2.07% | -0.08% | 0.74x | 1.4 | 2026-11-29T17:19:00.494091+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | CT/USD | 0.1344 | 63.946 | 68.402 | +6.41% | -1.32% | 1.22x | 14.9 | 2026-11-29T17:19:00.494091+00:00 | Not calibrated | WEAK 37/100 | EXTREME 90/100 | Do nothing | WATCH |
| 11 | PEPE/USD | 3.486e-06 | 60.492 | 65.973 | +3.26% | +0.00% | 0.45x | 5.7 | 2026-11-29T17:19:00.494091+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | ETH/USD | 1656.26 | 55.639 | 59.307 | +0.62% | -0.10% | 0.68x | 0.1 | 2026-11-29T17:19:00.494091+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 84.836 | 65.53 | +0.52% | 0.41x |
| 2 | NIGHT/USD | 78.808 | 0.05452 | -1.36% | 1.69x |
| 3 | ZEC/USD | 76.695 | 743.25 | +0.16% | 1.40x |
| 4 | SOL/USD | 68.805 | 71.94 | -0.08% | 0.74x |
| 5 | CT/USD | 68.402 | 0.1344 | -1.32% | 1.22x |
| 6 | PEPE/USD | 65.973 | 3.486e-06 | +0.00% | 0.45x |
| 7 | TAO/USD | 64.757 | 185.504 | +0.33% | 4.84x |
| 8 | XDG/USD | 62.478 | 0.0578939 | +0.04% | 2.26x |
| 9 | XBT/USD | 62.218 | 59935.6 | +0.03% | 2.36x |
| 10 | XRP/USD | 59.493 | 0.94535 | +0.04% | 3.48x |
| 11 | ETH/USD | 59.307 | 1656.26 | -0.10% | 0.68x |
| 12 | LINK/USD | 56.535 | 9.20796 | +0.16% | 8.00x |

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

- Persisted scans: 2330; predictions: 20373; observations: 1411384.
- Matured sampled outcomes across 1/6/24/48h: 51666; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 160 (sampled only; not a success-rate estimate).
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

**Writer:** 46288491878 · **Generation:** 2330 · **Legacy run:** 46288491878
**Main quote time:** 2026-11-29T17:19:06.553502+00:00 · **Legacy report time:** 2026-11-29T17:20:08.148313+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 65.53 | 81.55 | +0.52% | 0.41x | STRONG 71/100 | VERY_HIGH 70/100 | Watch |
| 2 | ZEC/USD | 743.25 | 81.46 | +0.16% | 1.40x | STRONG 76/100 | HIGH 55/100 | Watch |
| 3 | TAO/USD | 185.504 | 81.41 | +0.33% | 4.84x | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 4 | NIGHT/USD | 0.05452 | 78.97 | -1.36% | 1.69x | MODERATE 59/100 | HIGH 65/100 | Do nothing |
| 5 | XBT/USD | 59935.6 | 76.02 | +0.03% | 2.36x | STRONG 83/100 | HIGH 55/100 | Watch |
| 6 | XDG/USD | 0.0578939 | 75.26 | +0.04% | 2.26x | STRONG 83/100 | HIGH 55/100 | Watch |
| 7 | XRP/USD | 0.94535 | 74.72 | +0.04% | 3.48x | STRONG 82/100 | HIGH 55/100 | Watch |
| 8 | LINK/USD | 9.20796 | 72.36 | +0.16% | 8.00x | STRONG 81/100 | HIGH 55/100 | Watch |
| 9 | SOL/USD | 71.94 | 65.78 | -0.08% | 0.74x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 10 | CT/USD | 0.1344 | 63.95 | -1.32% | 1.22x | WEAK 37/100 | EXTREME 90/100 | Do nothing |
| 11 | PEPE/USD | 3.486e-06 | 60.49 | +0.00% | 0.45x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 12 | ETH/USD | 1656.26 | 55.64 | -0.10% | 0.68x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TIA/USD | 0.3369 | 70.26 | +0.24% | 6.16x | 2053 | STRONG 90/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
