# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T03:59:22.665558+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46349942226
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 86f52050bd833f039f7bf9509cd97f31ec490eae (atomic ledger/results publication)
**Ledger generation:** 2394 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.9889 | 79.074 | 62.076 | +1.18% | +0.40% | 3.63x | 2.3 | 2026-11-30T03:59:14.215978+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XRP/USD | 0.94363 | 75.047 | 59.071 | +0.63% | +0.20% | 2.89x | 0.6 | 2026-11-30T03:59:14.215978+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 3 | XDG/USD | 0.057783 | 74.361 | 57.619 | +0.60% | +0.35% | 3.94x | 0.7 | 2026-11-30T03:59:14.215978+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | SUI/USD | 0.6581 | 73.739 | 56.909 | +0.38% | +0.37% | 8.16x | 1.5 | 2026-11-30T03:59:14.215978+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | PEPE/USD | 3.544e-06 | 71.259 | 57.945 | +2.10% | +0.31% | 2.18x | 2.8 | 2026-11-30T03:59:14.215978+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | LINK/USD | 9.18351 | 70.874 | 54.233 | +0.40% | +0.33% | 76.08x | 3.0 | 2026-11-30T03:59:14.215978+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | ZAMA/USD | 0.05442 | 70.382 | 62.132 | +4.94% | +0.17% | 1.74x | 7.4 | 2026-11-30T03:59:14.215978+00:00 | Not calibrated | STRONG 70/100 | HIGH 67/100 | Watch | WATCH |
| 8 | TAO/USD | 185.887 | 69.831 | 55.132 | +0.34% | +0.35% | 2.29x | 4.6 | 2026-11-30T03:59:14.215978+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 9 | HYPE/USD | 67.25 | 68.462 | 68.813 | +2.08% | +1.06% | 0.43x | 1.5 | 2026-11-30T03:59:14.215978+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | ZEC/USD | 769.03 | 67.432 | 70.279 | +2.48% | +0.20% | 0.61x | 4.2 | 2026-11-30T03:59:14.215978+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | ADA/USD | 0.144576 | 65.461 | 49.080 | +0.31% | +0.28% | 4.73x | 3.3 | 2026-11-30T03:59:14.215978+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 12 | ETH/USD | 1673.23 | 64.643 | 62.877 | +1.13% | +0.55% | 0.90x | 0.1 | 2026-11-30T03:59:14.215978+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 70.279 | 769.03 | +0.20% | 0.61x |
| 2 | HYPE/USD | 68.813 | 67.25 | +1.06% | 0.43x |
| 3 | ETH/USD | 62.877 | 1673.23 | +0.55% | 0.90x |
| 4 | ZAMA/USD | 62.132 | 0.05442 | +0.17% | 1.74x |
| 5 | NEAR/USD | 62.076 | 2.9889 | +0.40% | 3.63x |
| 6 | XRP/USD | 59.071 | 0.94363 | +0.20% | 2.89x |
| 7 | PEPE/USD | 57.945 | 3.544e-06 | +0.31% | 2.18x |
| 8 | XDG/USD | 57.619 | 0.057783 | +0.35% | 3.94x |
| 9 | SUI/USD | 56.909 | 0.6581 | +0.37% | 8.16x |
| 10 | TAO/USD | 55.132 | 185.887 | +0.35% | 2.29x |
| 11 | LINK/USD | 54.233 | 9.18351 | +0.33% | 76.08x |
| 12 | ADA/USD | 49.080 | 0.144576 | +0.28% | 4.73x |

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

- Persisted scans: 2394; predictions: 21077; observations: 1450360.
- Matured sampled outcomes across 1/6/24/48h: 54164; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 177 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46349942226 · **Generation:** 2394 · **Legacy run:** 46349942226
**Main quote time:** 2026-11-30T03:59:22.665558+00:00 · **Legacy report time:** 2026-11-30T04:00:17.567763+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.9889 | 79.07 | +0.40% | 3.63x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XRP/USD | 0.94363 | 75.05 | +0.20% | 2.89x | STRONG 83/100 | HIGH 55/100 | Watch |
| 3 | XDG/USD ⭐ | 0.057783 | 74.36 | +0.35% | 3.94x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | SUI/USD ⭐ | 0.6581 | 73.74 | +0.37% | 8.16x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | PEPE/USD | 3.544e-06 | 71.26 | +0.31% | 2.18x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 6 | LINK/USD | 9.18351 | 70.87 | +0.33% | 76.08x | STRONG 90/100 | HIGH 55/100 | Consider small entry |
| 7 | ZAMA/USD | 0.05442 | 70.38 | +0.17% | 1.74x | STRONG 70/100 | HIGH 67/100 | Watch |
| 8 | TAO/USD | 185.887 | 69.83 | +0.35% | 2.29x | STRONG 90/100 | HIGH 55/100 | Watch |
| 9 | HYPE/USD | 67.25 | 68.46 | +1.06% | 0.43x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 10 | ZEC/USD | 769.03 | 67.43 | +0.20% | 0.61x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 11 | ADA/USD | 0.144576 | 65.46 | +0.28% | 4.73x | STRONG 88/100 | HIGH 55/100 | Watch |
| 12 | ETH/USD | 1673.23 | 64.64 | +0.55% | 0.90x | MODERATE 62/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.9908 | 66.57 | +0.21% | 1.76x | 13280 | STRONG 88/100 | HIGH 55/100 | Consider small entry |
| 2 | XDG/USD ⭐ | 0.0577451 | 64.66 | +0.05% | 2.88x | 7883 | STRONG 87/100 | HIGH 55/100 | Watch |
| 3 | SUI/USD ⭐ | 0.6577 | 61.49 | +0.23% | 6.94x | 6309 | STRONG 96/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** NEAR/USD, XDG/USD, SUI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
