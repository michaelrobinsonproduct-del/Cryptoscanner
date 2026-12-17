# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-17T12:01:18.794120+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50046806563
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** dcb84b1005b14611853921411dd7b49a4d1fbd98 (atomic ledger/results publication)
**Ledger generation:** 4489 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 590; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEPE/USD | 3.893e-06 | 129.274 | 97.435 | +7.16% | +3.37% | 4.15x | 5.1 | 2026-12-17T12:01:12.145567+00:00 | Not calibrated | STRONG 100/100 | HIGH 65/100 | Consider small entry | WATCH |
| 2 | LINK/USD | 7.45447 | 105.103 | 96.512 | +7.17% | +0.13% | 1.79x | 7.0 | 2026-12-17T12:01:12.145567+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 3 | DOT/USD | 0.5676 | 102.863 | 84.755 | +6.35% | +0.62% | 20.60x | 3.5 | 2026-12-17T12:01:12.145567+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | ADA/USD | 0.129383 | 98.872 | 97.604 | +7.41% | +0.49% | 0.88x | 4.8 | 2026-12-17T12:01:12.145567+00:00 | Not calibrated | STRONG 79/100 | HIGH 62/100 | Watch | WATCH |
| 5 | SUI/USD | 0.5646 | 98.082 | 99.114 | +7.16% | +0.75% | 0.52x | 1.8 | 2026-12-17T12:01:12.145567+00:00 | Not calibrated | STRONG 79/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | XLM/USD | 0.11929 | 94.046 | 89.671 | +5.17% | +0.48% | 1.20x | 3.1 | 2026-12-17T12:01:12.145567+00:00 | Not calibrated | STRONG 82/100 | HIGH 62/100 | Watch | WATCH |
| 7 | TAO/USD | 160.9959 | 90.183 | 96.864 | +6.47% | -0.27% | 0.47x | 6.3 | 2026-12-17T12:01:12.145567+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | SOL/USD | 56.99 | 89.483 | 90.836 | +5.24% | +0.26% | 0.73x | 1.8 | 2026-12-17T12:01:12.145567+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | ENA/USD | 0.1128 | 89.433 | 93.268 | +10.26% | +0.00% | 0.62x | 8.9 | 2026-12-17T12:01:12.145567+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | ETH/USD | 1432.41 | 86.414 | 92.881 | +5.42% | +0.24% | 0.24x | 0.1 | 2026-12-17T12:01:12.145567+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XRP/USD | 0.76718 | 84.241 | 87.846 | +4.70% | +0.38% | 0.45x | 0.1 | 2026-12-17T12:01:12.145567+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | VVV/USD | 26.299 | 79.770 | 87.753 | +6.37% | +0.07% | 0.17x | 10.3 | 2026-12-17T12:01:12.145567+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SUI/USD | 99.114 | 0.5646 | +0.75% | 0.52x |
| 2 | ADA/USD | 97.604 | 0.129383 | +0.49% | 0.88x |
| 3 | PEPE/USD | 97.435 | 3.893e-06 | +3.37% | 4.15x |
| 4 | TAO/USD | 96.864 | 160.9959 | -0.27% | 0.47x |
| 5 | LINK/USD | 96.512 | 7.45447 | +0.13% | 1.79x |
| 6 | ENA/USD | 93.268 | 0.1128 | +0.00% | 0.62x |
| 7 | ETH/USD | 92.881 | 1432.41 | +0.24% | 0.24x |
| 8 | SOL/USD | 90.836 | 56.99 | +0.26% | 0.73x |
| 9 | XLM/USD | 89.671 | 0.11929 | +0.48% | 1.20x |
| 10 | XRP/USD | 87.846 | 0.76718 | +0.38% | 0.45x |
| 11 | VVV/USD | 87.753 | 26.299 | +0.07% | 0.17x |
| 12 | DOT/USD | 84.755 | 0.5676 | +0.62% | 20.60x |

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

- Persisted scans: 4489; predictions: 43740; observations: 2713517.
- Matured sampled outcomes across 1/6/24/48h: 129147; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 983 (sampled only; not a success-rate estimate).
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

**Writer:** 50046806563 · **Generation:** 4489 · **Legacy run:** 50046806563
**Main quote time:** 2026-12-17T12:01:18.794120+00:00 · **Legacy report time:** 2026-12-17T12:01:56.644450+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD | 3.893e-06 | 129.27 | +3.37% | 4.15x | STRONG 100/100 | HIGH 65/100 | Consider small entry |
| 2 | LINK/USD ⭐ | 7.45447 | 105.10 | +0.13% | 1.79x | STRONG 95/100 | HIGH 55/100 | Watch |
| 3 | DOT/USD | 0.5676 | 102.86 | +0.62% | 20.60x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | ADA/USD | 0.129383 | 98.87 | +0.49% | 0.88x | STRONG 79/100 | HIGH 62/100 | Watch |
| 5 | SUI/USD | 0.5646 | 98.08 | +0.75% | 0.52x | STRONG 79/100 | VERY_HIGH 70/100 | Watch |
| 6 | XLM/USD ⭐ | 0.11929 | 94.05 | +0.48% | 1.20x | STRONG 92/100 | HIGH 62/100 | Watch |
| 7 | TAO/USD | 160.9959 | 90.18 | -0.27% | 0.47x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 8 | SOL/USD | 56.99 | 89.48 | +0.26% | 0.73x | STRONG 75/100 | VERY_HIGH 70/100 | Watch |
| 9 | ENA/USD | 0.1128 | 89.43 | +0.00% | 0.62x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 10 | ETH/USD | 1432.41 | 86.41 | +0.24% | 0.24x | STRONG 73/100 | VERY_HIGH 70/100 | Watch |
| 11 | XRP/USD | 0.76718 | 84.24 | +0.38% | 0.45x | STRONG 72/100 | VERY_HIGH 70/100 | Watch |
| 12 | VVV/USD | 26.299 | 79.77 | +0.07% | 0.17x | MODERATE 55/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | AVAX/USD | 5.968 | 96.80 | +0.61% | 2.98x | 4082 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XLM/USD ⭐ | 0.119309 | 95.02 | +0.48% | 1.20x | 9328 | STRONG 93/100 | HIGH 62/100 | Watch |
| 3 | LINK/USD ⭐ | 7.45447 | 94.10 | +0.13% | 1.79x | 8839 | STRONG 92/100 | HIGH 55/100 | Watch |

**Same-run overlap:** LINK/USD, XLM/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
