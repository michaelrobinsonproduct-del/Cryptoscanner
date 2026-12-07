# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T14:52:52.373858+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47846509042
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 93667a04e6af2379e6f8f6635f3251b3824b70d7 (atomic ledger/results publication)
**Ledger generation:** 3402 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 309.59 | 89.010 | 78.108 | +3.81% | -0.82% | 4.93x | 7.1 | 2026-12-07T14:52:45.196436+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 2 | PEPE/USD | 3.631e-06 | 82.434 | 77.564 | +3.48% | +0.56% | 1.21x | 2.8 | 2026-12-07T14:52:45.196436+00:00 | Not calibrated | STRONG 76/100 | HIGH 62/100 | Watch | WATCH |
| 3 | ETH/USD | 1447.02 | 78.051 | 62.190 | +1.14% | +0.17% | 3.41x | 1.6 | 2026-12-07T14:52:45.196436+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 4 | XRP/USD | 0.77911 | 74.237 | 63.441 | +1.29% | +0.64% | 1.76x | 1.2 | 2026-12-07T14:52:45.196436+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | TRX/USD | 0.26567 | 74.220 | 58.843 | +0.71% | +0.08% | 3.65x | 2.2 | 2026-12-07T14:52:45.196436+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XLM/USD | 0.121941 | 73.177 | 60.027 | +1.91% | +0.66% | 1.98x | 5.1 | 2026-12-07T14:52:45.196436+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | PONS/USD | 0.0979 | 71.722 | 52.590 | +4.59% | +0.83% | 2.87x | 20.5 | 2026-12-07T14:52:45.196436+00:00 | Not calibrated | STRONG 81/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 8 | AKE/USD | 0.00053394 | 70.262 | 60.879 | +11.15% | -0.07% | 1.98x | 32.7 | 2026-12-07T14:52:45.196436+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 9 | BCH/USD | 183.6 | 66.315 | 50.225 | +1.78% | +0.22% | 2.84x | 5.4 | 2026-12-07T14:52:45.196436+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 10 | XPL/USD | 0.02439 | 59.898 | 57.734 | +4.14% | +1.96% | 0.24x | 12.3 | 2026-12-07T14:52:45.196436+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 11 | A/USD | 0.05512 | 51.243 | 64.102 | +6.02% | -1.20% | 0.31x | 18.2 | 2026-12-07T14:52:45.196436+00:00 | Not calibrated | WEAK 26/100 | EXTREME 98/100 | Do nothing | WATCH |
| 12 | ATOM/USD | 1.0536 | 47.871 | 32.444 | +0.87% | +0.09% | 8.54x | 10.5 | 2026-12-07T14:52:45.196436+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 73/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 78.108 | 309.59 | -0.82% | 4.93x |
| 2 | PEPE/USD | 77.564 | 3.631e-06 | +0.56% | 1.21x |
| 3 | A/USD | 64.102 | 0.05512 | -1.20% | 0.31x |
| 4 | XRP/USD | 63.441 | 0.77911 | +0.64% | 1.76x |
| 5 | ETH/USD | 62.190 | 1447.02 | +0.17% | 3.41x |
| 6 | AKE/USD | 60.879 | 0.00053394 | -0.07% | 1.98x |
| 7 | XLM/USD | 60.027 | 0.121941 | +0.66% | 1.98x |
| 8 | TRX/USD | 58.843 | 0.26567 | +0.08% | 3.65x |
| 9 | XPL/USD | 57.734 | 0.02439 | +1.96% | 0.24x |
| 10 | PONS/USD | 52.590 | 0.0979 | +0.83% | 2.87x |
| 11 | BCH/USD | 50.225 | 183.6 | +0.22% | 2.84x |
| 12 | ATOM/USD | 32.444 | 1.0536 | +0.09% | 8.54x |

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

- Persisted scans: 3402; predictions: 31748; observations: 2063480.
- Matured sampled outcomes across 1/6/24/48h: 90385; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 616 (sampled only; not a success-rate estimate).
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

**Writer:** 47846509042 · **Generation:** 3402 · **Legacy run:** 47846509042
**Main quote time:** 2026-12-07T14:52:52.373858+00:00 · **Legacy report time:** 2026-12-07T14:53:19.797894+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 309.59 | 89.01 | -0.82% | 4.93x | STRONG 75/100 | HIGH 61/100 | Watch |
| 2 | PEPE/USD ⭐ | 3.631e-06 | 82.43 | +0.56% | 1.21x | STRONG 86/100 | HIGH 62/100 | Watch |
| 3 | ETH/USD ⭐ | 1447.02 | 78.05 | +0.17% | 3.41x | STRONG 94/100 | HIGH 55/100 | Watch |
| 4 | XRP/USD ⭐ | 0.77911 | 74.24 | +0.64% | 1.76x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 5 | TRX/USD ⭐ | 0.26567 | 74.22 | +0.08% | 3.65x | STRONG 92/100 | HIGH 55/100 | Watch |
| 6 | XLM/USD ⭐ | 0.121941 | 73.18 | +0.66% | 1.98x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 7 | PONS/USD ⭐ | 0.0979 | 71.72 | +0.83% | 2.87x | STRONG 91/100 | VERY_HIGH 79/100 | Watch |
| 8 | AKE/USD | 0.00053394 | 70.26 | -0.07% | 1.98x | MODERATE 45/100 | VERY_HIGH 78/100 | Watch |
| 9 | BCH/USD | 183.6 | 66.32 | +0.22% | 2.84x | STRONG 88/100 | HIGH 55/100 | Watch |
| 10 | XPL/USD | 0.02439 | 59.90 | +1.96% | 0.24x | MODERATE 55/100 | VERY_HIGH 81/100 | Watch |
| 11 | A/USD | 0.05512 | 51.24 | -1.20% | 0.31x | WEAK 26/100 | EXTREME 98/100 | Do nothing |
| 12 | ATOM/USD | 1.0536 | 47.87 | +0.09% | 8.54x | MODERATE 64/100 | VERY_HIGH 73/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 3.625e-06 | 82.87 | +0.56% | 1.21x | 9435 | STRONG 86/100 | HIGH 62/100 | Watch |
| 2 | PONS/USD ⭐ | 0.098 | 74.16 | +0.83% | 2.87x | 1897 | STRONG 97/100 | VERY_HIGH 73/100 | Watch |
| 3 | ETH/USD ⭐ | 1446.42 | 71.21 | +0.17% | 3.41x | 52244 | STRONG 91/100 | HIGH 55/100 | Watch |
| 4 | XLM/USD ⭐ | 0.121941 | 66.50 | +0.66% | 1.98x | 9166 | STRONG 88/100 | HIGH 55/100 | Consider small entry |
| 5 | XRP/USD ⭐ | 0.77836 | 66.37 | +0.64% | 1.76x | 44742 | STRONG 88/100 | HIGH 55/100 | Consider small entry |
| 6 | TRX/USD ⭐ | 0.265578 | 63.83 | +0.08% | 3.65x | 5315 | STRONG 87/100 | HIGH 55/100 | Watch |

**Same-run overlap:** PEPE/USD, ETH/USD, XRP/USD, TRX/USD, XLM/USD, PONS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
