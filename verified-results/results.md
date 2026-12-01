# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T16:53:23.829363+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46695851637
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 5f92148276fb974a21edc7e2bc5f6d37f834b6c9 (atomic ledger/results publication)
**Ledger generation:** 2612 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XLM/USD | 0.125762 | 78.564 | 62.734 | +1.33% | +0.17% | 2.58x | 0.1 | 2026-12-01T16:53:15.413697+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ENA/USD | 0.1078 | 75.658 | 72.335 | +3.85% | -0.28% | 1.47x | 9.3 | 2026-12-01T16:53:15.413697+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ETH/USD | 1685.33 | 73.928 | 64.165 | +1.31% | +0.08% | 1.94x | 0.1 | 2026-12-01T16:53:15.413697+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 4 | PUMP/USD | 0.002908 | 73.354 | 76.060 | +3.75% | +0.00% | 0.73x | 10.3 | 2026-12-01T16:53:15.413697+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | HYPE/USD | 68.75 | 71.511 | 62.306 | +1.15% | -0.38% | 2.11x | 1.5 | 2026-12-01T16:53:15.413697+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XBT/USD | 60696.5 | 71.304 | 68.612 | +1.95% | +0.20% | 1.17x | 0.0 | 2026-12-01T16:53:15.413697+00:00 | Not calibrated | STRONG 71/100 | HIGH 62/100 | Watch | WATCH |
| 7 | NEAR/USD | 3.2364 | 70.353 | 75.211 | +3.15% | +0.19% | 0.42x | 3.7 | 2026-12-01T16:53:15.413697+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | ZEC/USD | 847.96 | 70.320 | 59.043 | +0.59% | -0.07% | 2.16x | 0.1 | 2026-12-01T16:53:15.413697+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 9 | SOL/USD | 73.24 | 67.870 | 61.560 | +1.03% | +0.23% | 1.51x | 1.4 | 2026-12-01T16:53:15.413697+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 10 | SKY/USD | 0.05244 | 67.787 | 69.896 | +5.24% | +0.38% | 0.60x | 5.7 | 2026-12-01T16:53:15.413697+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 11 | VVV/USD | 24.912 | 65.057 | 63.369 | +2.20% | +0.34% | 1.00x | 8.0 | 2026-12-01T16:53:15.413697+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 12 | SUI/USD | 0.6797 | 62.482 | 65.247 | +1.57% | +0.32% | 0.56x | 1.5 | 2026-12-01T16:53:15.413697+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PUMP/USD | 76.060 | 0.002908 | +0.00% | 0.73x |
| 2 | NEAR/USD | 75.211 | 3.2364 | +0.19% | 0.42x |
| 3 | ENA/USD | 72.335 | 0.1078 | -0.28% | 1.47x |
| 4 | SKY/USD | 69.896 | 0.05244 | +0.38% | 0.60x |
| 5 | XBT/USD | 68.612 | 60696.5 | +0.20% | 1.17x |
| 6 | SUI/USD | 65.247 | 0.6797 | +0.32% | 0.56x |
| 7 | ETH/USD | 64.165 | 1685.33 | +0.08% | 1.94x |
| 8 | VVV/USD | 63.369 | 24.912 | +0.34% | 1.00x |
| 9 | XLM/USD | 62.734 | 0.125762 | +0.17% | 2.58x |
| 10 | HYPE/USD | 62.306 | 68.75 | -0.38% | 2.11x |
| 11 | SOL/USD | 61.560 | 73.24 | +0.23% | 1.51x |
| 12 | ZEC/USD | 59.043 | 847.96 | -0.07% | 2.16x |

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

- Persisted scans: 2612; predictions: 23540; observations: 1583268.
- Matured sampled outcomes across 1/6/24/48h: 62687; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 204 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46695851637 · **Generation:** 2612 · **Legacy run:** 46695851637
**Main quote time:** 2026-12-01T16:53:23.829363+00:00 · **Legacy report time:** 2026-12-01T16:54:35.138280+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XLM/USD ⭐ | 0.125762 | 78.56 | +0.17% | 2.58x | STRONG 94/100 | HIGH 55/100 | Watch |
| 2 | ENA/USD | 0.1078 | 75.66 | -0.28% | 1.47x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 3 | ETH/USD ⭐ | 1685.33 | 73.93 | +0.08% | 1.94x | STRONG 82/100 | HIGH 55/100 | Watch |
| 4 | PUMP/USD | 0.002908 | 73.35 | +0.00% | 0.73x | MODERATE 52/100 | VERY_HIGH 76/100 | Watch |
| 5 | HYPE/USD | 68.75 | 71.51 | -0.38% | 2.11x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 6 | XBT/USD ⭐ | 60696.5 | 71.30 | +0.20% | 1.17x | STRONG 81/100 | HIGH 62/100 | Watch |
| 7 | NEAR/USD | 3.2364 | 70.35 | +0.19% | 0.42x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 8 | ZEC/USD | 847.96 | 70.32 | -0.07% | 2.16x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 9 | SOL/USD | 73.24 | 67.87 | +0.23% | 1.51x | STRONG 79/100 | HIGH 55/100 | Watch |
| 10 | SKY/USD | 0.05244 | 67.79 | +0.38% | 0.60x | MODERATE 64/100 | VERY_HIGH 75/100 | Watch |
| 11 | VVV/USD | 24.912 | 65.06 | +0.34% | 1.00x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 12 | SUI/USD | 0.6797 | 62.48 | +0.32% | 0.56x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XTEN/USD | 0.1429 | 96.60 | +1.84% | 2.76x | 14631 | STRONG 88/100 | VERY_HIGH 77/100 | Watch |
| 2 | XBT/USD ⭐ | 60729.9 | 77.27 | +0.20% | 1.17x | 177726 | STRONG 84/100 | HIGH 62/100 | Watch |
| 3 | XLM/USD ⭐ | 0.125927 | 75.30 | +0.17% | 2.58x | 8502 | STRONG 93/100 | HIGH 55/100 | Watch |
| 4 | AKE/USD | 0.00099236 | 74.06 | +0.20% | 1.07x | 6357 | MODERATE 57/100 | EXTREME 89/100 | Do nothing |
| 5 | ETH/USD ⭐ | 1687.39 | 73.11 | +0.08% | 1.94x | 50670 | STRONG 82/100 | HIGH 55/100 | Watch |
| 6 | QNT/USD | 144.09 | 71.29 | +0.33% | 1.59x | 5514 | STRONG 81/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** XLM/USD, ETH/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
