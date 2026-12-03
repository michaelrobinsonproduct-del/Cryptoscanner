# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T03:53:36.755904+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47030593894
**Source SHA:** 86f1b9fa1c8d83cc2288ff50f704594675eec70a
**Previous ledger commit:** ac16bdfc4c70eab72523c766155bdc943707940b (atomic ledger/results publication)
**Ledger generation:** 2814 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 64.69 | 80.460 | 59.680 | +0.78% | +1.16% | 6.34x | 1.5 | 2026-12-03T03:53:30.729210+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | NEAR/USD | 3.2271 | 78.994 | 71.904 | +2.72% | +0.29% | 1.57x | 4.3 | 2026-12-03T03:53:30.729210+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | SOL/USD | 71.22 | 69.738 | 61.648 | +1.05% | +0.30% | 1.66x | 1.4 | 2026-12-03T03:53:30.729210+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 4 | ETH/USD | 1662.47 | 65.258 | 62.245 | +1.04% | +0.17% | 1.22x | 0.1 | 2026-12-03T03:53:30.729210+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 5 | ZEC/USD | 779.44 | 65.196 | 62.299 | +1.24% | +0.18% | 1.20x | 2.7 | 2026-12-03T03:53:30.729210+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 6 | XBT/USD | 59313.8 | 59.642 | 60.318 | +0.76% | +0.12% | 0.87x | 0.0 | 2026-12-03T03:53:30.729210+00:00 | Not calibrated | MODERATE 50/100 | HIGH 62/100 | Watch | WATCH |
| 7 | XMR/USD | 393.49 | 58.413 | 62.937 | +1.26% | +0.36% | 0.37x | 1.8 | 2026-12-03T03:53:30.729210+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | XRP/USD | 0.93003 | 58.084 | 57.750 | +0.40% | +0.31% | 0.88x | 0.1 | 2026-12-03T03:53:30.729210+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 9 | ADA/USD | 0.145629 | 55.182 | 55.376 | +1.40% | +0.52% | 0.72x | 3.8 | 2026-12-03T03:53:30.729210+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | SUI/USD | 0.6666 | 52.327 | 56.656 | +1.28% | +0.50% | 0.32x | 1.5 | 2026-12-03T03:53:30.729210+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0579747 | 43.429 | 47.745 | +0.43% | +0.18% | 0.48x | 0.1 | 2026-12-03T03:53:30.729210+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | PAXG/USD | 3660.62 | 41.681 | 41.985 | +0.86% | -0.07% | 1.00x | 0.0 | 2026-12-03T03:53:30.729210+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 71.904 | 3.2271 | +0.29% | 1.57x |
| 2 | XMR/USD | 62.937 | 393.49 | +0.36% | 0.37x |
| 3 | ZEC/USD | 62.299 | 779.44 | +0.18% | 1.20x |
| 4 | ETH/USD | 62.245 | 1662.47 | +0.17% | 1.22x |
| 5 | SOL/USD | 61.648 | 71.22 | +0.30% | 1.66x |
| 6 | XBT/USD | 60.318 | 59313.8 | +0.12% | 0.87x |
| 7 | HYPE/USD | 59.680 | 64.69 | +1.16% | 6.34x |
| 8 | XRP/USD | 57.750 | 0.93003 | +0.31% | 0.88x |
| 9 | SUI/USD | 56.656 | 0.6666 | +0.50% | 0.32x |
| 10 | ADA/USD | 55.376 | 0.145629 | +0.52% | 0.72x |
| 11 | XDG/USD | 47.745 | 0.0579747 | +0.18% | 0.48x |
| 12 | PAXG/USD | 41.985 | 3660.62 | -0.07% | 1.00x |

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

- Persisted scans: 2814; predictions: 25809; observations: 1706629.
- Matured sampled outcomes across 1/6/24/48h: 71826; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 370 (sampled only; not a success-rate estimate).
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

**Writer:** 47030593894 · **Generation:** 2814 · **Legacy run:** 47030593894
**Main quote time:** 2026-12-03T03:53:36.755904+00:00 · **Legacy report time:** 2026-12-03T03:54:19.042291+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 64.69 | 80.46 | +1.16% | 6.34x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NEAR/USD ⭐ | 3.2271 | 78.99 | +0.29% | 1.57x | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 3 | SOL/USD ⭐ | 71.22 | 69.74 | +0.30% | 1.66x | STRONG 90/100 | HIGH 55/100 | Consider small entry |
| 4 | ETH/USD ⭐ | 1662.47 | 65.26 | +0.17% | 1.22x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 5 | ZEC/USD ⭐ | 779.44 | 65.20 | +0.18% | 1.20x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 6 | XBT/USD | 59313.8 | 59.64 | +0.12% | 0.87x | MODERATE 50/100 | HIGH 62/100 | Watch |
| 7 | XMR/USD | 393.49 | 58.41 | +0.36% | 0.37x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 8 | XRP/USD | 0.93003 | 58.08 | +0.31% | 0.88x | MODERATE 59/100 | HIGH 62/100 | Watch |
| 9 | ADA/USD | 0.145629 | 55.18 | +0.52% | 0.72x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 10 | SUI/USD | 0.6666 | 52.33 | +0.50% | 0.32x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 11 | XDG/USD | 0.0579747 | 43.43 | +0.18% | 0.48x | WEAK 42/100 | VERY_HIGH 70/100 | Watch |
| 12 | PAXG/USD | 3660.62 | 41.68 | -0.07% | 1.00x | WEAK 31/100 | VERY_HIGH 73/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 3.2266 | 80.19 | +0.29% | 1.57x | 17713 | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 2 | HYPE/USD ⭐ | 64.7 | 66.82 | +1.16% | 6.34x | 17093 | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 3 | ETH/USD ⭐ | 1661.92 | 65.33 | +0.17% | 1.22x | 38121 | MODERATE 68/100 | HIGH 62/100 | Watch |
| 4 | SOL/USD ⭐ | 71.19 | 64.81 | +0.30% | 1.66x | 32759 | STRONG 87/100 | HIGH 55/100 | Consider small entry |
| 5 | ZEC/USD ⭐ | 778.36 | 61.60 | +0.18% | 1.20x | 18728 | MODERATE 66/100 | HIGH 62/100 | Watch |

**Same-run overlap:** HYPE/USD, NEAR/USD, SOL/USD, ETH/USD, ZEC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
