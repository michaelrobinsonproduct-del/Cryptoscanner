# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T00:06:41.938895+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50188171444
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0645d4113ba1e93135fc08c841830cab52ca4d3f (atomic ledger/results publication)
**Ledger generation:** 4538 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 599; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XRP/USD | 0.76687 | 77.983 | 59.516 | +0.73% | +0.78% | 2.46x | 1.2 | 2026-12-18T00:06:35.842453+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XDG/USD | 0.0459217 | 75.771 | 57.015 | +0.65% | +0.75% | 7.40x | 0.3 | 2026-12-18T00:06:35.842453+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ETH/USD | 1445.67 | 72.992 | 59.060 | +0.71% | +0.88% | 1.95x | 1.9 | 2026-12-18T00:06:35.842453+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | PEPE/USD | 3.799e-06 | 72.953 | 59.157 | +1.31% | +1.28% | 1.74x | 2.6 | 2026-12-18T00:06:35.842453+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | XBT/USD | 45030 | 68.394 | 58.982 | +0.57% | +0.80% | 1.54x | 0.0 | 2026-12-18T00:06:35.842453+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 6 | ENA/USD | 0.1174 | 66.245 | 62.249 | +1.65% | +0.60% | 1.10x | 8.5 | 2026-12-18T00:06:35.842453+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 7 | DOT/USD | 0.5737 | 62.941 | 43.458 | +0.72% | +0.90% | 3.10x | 3.5 | 2026-12-18T00:06:35.842453+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 8 | HYPE/USD | 62.96 | 62.856 | 58.450 | +0.72% | +0.66% | 1.11x | 3.2 | 2026-12-18T00:06:35.842453+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 9 | XLM/USD | 0.119787 | 59.335 | 60.000 | +1.07% | +0.20% | 0.84x | 4.9 | 2026-12-18T00:06:35.842453+00:00 | Not calibrated | MODERATE 50/100 | HIGH 62/100 | Watch | WATCH |
| 10 | SOL/USD | 56.38 | 58.295 | 58.486 | +0.62% | +0.71% | 0.62x | 1.8 | 2026-12-18T00:06:35.842453+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | SUI/USD | 0.5622 | 57.167 | 59.379 | +0.75% | +0.63% | 0.47x | 1.8 | 2026-12-18T00:06:35.842453+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | ADA/USD | 0.127392 | 57.132 | 54.889 | +0.34% | +0.43% | 1.01x | 5.0 | 2026-12-18T00:06:35.842453+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ENA/USD | 62.249 | 0.1174 | +0.60% | 1.10x |
| 2 | XLM/USD | 60.000 | 0.119787 | +0.20% | 0.84x |
| 3 | XRP/USD | 59.516 | 0.76687 | +0.78% | 2.46x |
| 4 | SUI/USD | 59.379 | 0.5622 | +0.63% | 0.47x |
| 5 | PEPE/USD | 59.157 | 3.799e-06 | +1.28% | 1.74x |
| 6 | ETH/USD | 59.060 | 1445.67 | +0.88% | 1.95x |
| 7 | XBT/USD | 58.982 | 45030 | +0.80% | 1.54x |
| 8 | SOL/USD | 58.486 | 56.38 | +0.71% | 0.62x |
| 9 | HYPE/USD | 58.450 | 62.96 | +0.66% | 1.11x |
| 10 | XDG/USD | 57.015 | 0.0459217 | +0.75% | 7.40x |
| 11 | ADA/USD | 54.889 | 0.127392 | +0.43% | 1.01x |
| 12 | DOT/USD | 43.458 | 0.5737 | +0.90% | 3.10x |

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

- Persisted scans: 4538; predictions: 44328; observations: 2742761.
- Matured sampled outcomes across 1/6/24/48h: 131882; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 990 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50188171444 · **Generation:** 4538 · **Legacy run:** 50188171444
**Main quote time:** 2026-12-18T00:06:41.938895+00:00 · **Legacy report time:** 2026-12-18T00:07:20.916511+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD ⭐ | 0.76687 | 77.98 | +0.78% | 2.46x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XDG/USD | 0.0459217 | 75.77 | +0.75% | 7.40x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 3 | ETH/USD ⭐ | 1445.67 | 72.99 | +0.88% | 1.95x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 4 | PEPE/USD ⭐ | 3.799e-06 | 72.95 | +1.28% | 1.74x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 5 | XBT/USD ⭐ | 45030 | 68.39 | +0.80% | 1.54x | STRONG 89/100 | HIGH 55/100 | Consider small entry |
| 6 | ENA/USD ⭐ | 0.1174 | 66.24 | +0.60% | 1.10x | STRONG 78/100 | HIGH 62/100 | Watch |
| 7 | DOT/USD | 0.5737 | 62.94 | +0.90% | 3.10x | STRONG 86/100 | HIGH 55/100 | Watch |
| 8 | HYPE/USD ⭐ | 62.96 | 62.86 | +0.66% | 1.11x | STRONG 76/100 | HIGH 62/100 | Watch |
| 9 | XLM/USD | 0.119787 | 59.34 | +0.20% | 0.84x | MODERATE 50/100 | HIGH 62/100 | Watch |
| 10 | SOL/USD | 56.38 | 58.29 | +0.71% | 0.62x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 11 | SUI/USD | 0.5622 | 57.17 | +0.63% | 0.47x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 12 | ADA/USD ⭐ | 0.127392 | 57.13 | +0.43% | 1.01x | STRONG 74/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD ⭐ | 0.76752 | 68.89 | +0.78% | 2.46x | 40646 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 2 | ETH/USD ⭐ | 1447.66 | 68.54 | +0.88% | 1.95x | 54437 | STRONG 89/100 | HIGH 55/100 | Consider small entry |
| 3 | XBT/USD ⭐ | 45071.7 | 64.49 | +0.80% | 1.54x | 170403 | STRONG 87/100 | HIGH 55/100 | Consider small entry |
| 4 | PEPE/USD ⭐ | 3.798e-06 | 61.43 | +1.28% | 1.74x | 7627 | STRONG 86/100 | HIGH 55/100 | Consider small entry |
| 5 | ADA/USD ⭐ | 0.128077 | 60.00 | +0.43% | 1.01x | 11350 | STRONG 75/100 | HIGH 62/100 | Watch |
| 6 | ENA/USD ⭐ | 0.1175 | 59.98 | +0.60% | 1.10x | 8459 | STRONG 75/100 | HIGH 62/100 | Watch |
| 7 | HYPE/USD ⭐ | 62.99 | 57.28 | +0.66% | 1.11x | 17778 | STRONG 74/100 | HIGH 62/100 | Watch |

**Same-run overlap:** XRP/USD, ETH/USD, PEPE/USD, XBT/USD, ENA/USD, HYPE/USD, ADA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
