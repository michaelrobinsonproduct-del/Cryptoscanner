# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T04:13:48.761212+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47033120209
**Source SHA:** 86f1b9fa1c8d83cc2288ff50f704594675eec70a
**Previous ledger commit:** 0ad7894b50c6924ea782a7e3cdb55f9f44d554d2 (atomic ledger/results publication)
**Ledger generation:** 2816 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 3.2758 | 102.347 | 81.567 | +4.28% | +1.16% | 4.21x | 6.7 | 2026-12-03T04:13:41.477567+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | BILL/USD | 0.006035 | 94.599 | 74.448 | +6.08% | +3.83% | 1.10x | 11.6 | 2026-12-03T04:13:41.477567+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 3 | HYPE/USD | 64.69 | 74.216 | 58.907 | +0.78% | +0.06% | 2.98x | 3.1 | 2026-12-03T04:13:41.477567+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 4 | USELESS/USD | 0.10302 | 71.624 | 75.103 | +6.35% | +0.20% | 0.55x | 14.4 | 2026-12-03T04:13:41.477567+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | TAO/USD | 183.4741 | 64.476 | 53.208 | +1.02% | +0.41% | 1.92x | 5.5 | 2026-12-03T04:13:41.477567+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 6 | UNI/USD | 4.8103 | 63.894 | 47.520 | +1.64% | +0.27% | 2.97x | 2.7 | 2026-12-03T04:13:41.477567+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 7 | XBT/USD | 59198.9 | 63.502 | 58.951 | +0.57% | +0.09% | 1.41x | 0.0 | 2026-12-03T04:13:41.477567+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 8 | ADA/USD | 0.145316 | 62.592 | 53.259 | +1.18% | +0.17% | 1.85x | 4.8 | 2026-12-03T04:13:41.477567+00:00 | Not calibrated | MODERATE 66/100 | HIGH 55/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0579057 | 62.189 | 46.784 | +0.31% | +0.08% | 2.61x | 0.2 | 2026-12-03T04:13:41.477567+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 10 | LINK/USD | 8.88896 | 60.614 | 44.793 | +0.51% | +0.16% | 10.28x | 2.2 | 2026-12-03T04:13:41.477567+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 11 | ZEC/USD | 780.08 | 59.114 | 62.946 | +1.32% | +0.66% | 0.29x | 2.6 | 2026-12-03T04:13:41.477567+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | ETH/USD | 1659.57 | 58.029 | 61.011 | +0.86% | +0.05% | 0.68x | 0.1 | 2026-12-03T04:13:41.477567+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 81.567 | 3.2758 | +1.16% | 4.21x |
| 2 | USELESS/USD | 75.103 | 0.10302 | +0.20% | 0.55x |
| 3 | BILL/USD | 74.448 | 0.006035 | +3.83% | 1.10x |
| 4 | ZEC/USD | 62.946 | 780.08 | +0.66% | 0.29x |
| 5 | ETH/USD | 61.011 | 1659.57 | +0.05% | 0.68x |
| 6 | XBT/USD | 58.951 | 59198.9 | +0.09% | 1.41x |
| 7 | HYPE/USD | 58.907 | 64.69 | +0.06% | 2.98x |
| 8 | ADA/USD | 53.259 | 0.145316 | +0.17% | 1.85x |
| 9 | TAO/USD | 53.208 | 183.4741 | +0.41% | 1.92x |
| 10 | UNI/USD | 47.520 | 4.8103 | +0.27% | 2.97x |
| 11 | XDG/USD | 46.784 | 0.0579057 | +0.08% | 2.61x |
| 12 | LINK/USD | 44.793 | 8.88896 | +0.16% | 10.28x |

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

- Persisted scans: 2816; predictions: 25833; observations: 1707849.
- Matured sampled outcomes across 1/6/24/48h: 71932; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 373 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47033120209 · **Generation:** 2816 · **Legacy run:** 47033120209
**Main quote time:** 2026-12-03T04:13:48.761212+00:00 · **Legacy report time:** 2026-12-03T04:14:47.917388+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 3.2758 | 102.35 | +1.16% | 4.21x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | BILL/USD ⭐ | 0.006035 | 94.60 | +3.83% | 1.10x | STRONG 87/100 | VERY_HIGH 78/100 | Watch |
| 3 | HYPE/USD ⭐ | 64.69 | 74.22 | +0.06% | 2.98x | STRONG 92/100 | HIGH 55/100 | Watch |
| 4 | USELESS/USD | 0.10302 | 71.62 | +0.20% | 0.55x | MODERATE 61/100 | VERY_HIGH 76/100 | Watch |
| 5 | TAO/USD | 183.4741 | 64.48 | +0.41% | 1.92x | STRONG 77/100 | HIGH 55/100 | Watch |
| 6 | UNI/USD | 4.8103 | 63.89 | +0.27% | 2.97x | STRONG 87/100 | HIGH 55/100 | Watch |
| 7 | XBT/USD ⭐ | 59198.9 | 63.50 | +0.09% | 1.41x | STRONG 77/100 | HIGH 55/100 | Watch |
| 8 | ADA/USD | 0.145316 | 62.59 | +0.17% | 1.85x | MODERATE 66/100 | HIGH 55/100 | Watch |
| 9 | XDG/USD | 0.0579057 | 62.19 | +0.08% | 2.61x | STRONG 76/100 | HIGH 55/100 | Watch |
| 10 | LINK/USD | 8.88896 | 60.61 | +0.16% | 10.28x | STRONG 75/100 | HIGH 55/100 | Watch |
| 11 | ZEC/USD | 780.08 | 59.11 | +0.66% | 0.29x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 12 | ETH/USD | 1659.57 | 58.03 | +0.05% | 0.68x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 3.2764 | 100.00 | +1.16% | 4.21x | 18322 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | BILL/USD ⭐ | 0.006035 | 83.00 | +3.83% | 1.10x | 7516 | STRONG 82/100 | VERY_HIGH 78/100 | Watch |
| 3 | HYPE/USD ⭐ | 64.74 | 67.31 | +0.06% | 2.98x | 17076 | STRONG 89/100 | HIGH 55/100 | Watch |
| 4 | XBT/USD ⭐ | 59211.1 | 60.91 | +0.09% | 1.41x | 127408 | STRONG 75/100 | HIGH 55/100 | Watch |
| 5 | WLD/USD | 0.2445 | 59.55 | +0.33% | 1.68x | 2992 | STRONG 75/100 | HIGH 60/100 | Watch |

**Same-run overlap:** NEAR/USD, BILL/USD, HYPE/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
