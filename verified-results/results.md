# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T22:31:53.643937+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51677903461
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** cbe36a1475428d2755ea754c66ab006d348f56fc (atomic ledger/results publication)
**Ledger generation:** 5317 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 49432.7 | 111.936 | 91.048 | +5.17% | +1.18% | 5.04x | 0.2 | 2026-12-24T22:31:45.288605+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XRP/USD | 0.81082 | 107.926 | 86.749 | +4.72% | +1.24% | 4.11x | 2.6 | 2026-12-24T22:31:45.288605+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ENA/USD | 0.1316 | 105.822 | 82.315 | +4.44% | +1.70% | 14.58x | 7.6 | 2026-12-24T22:31:45.288605+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | PUMP/USD | 0.003099 | 105.466 | 82.966 | +11.00% | +2.23% | 2.13x | 9.7 | 2026-12-24T22:31:45.288605+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | HYPE/USD | 70.57 | 101.749 | 79.361 | +3.58% | +1.48% | 10.85x | 1.4 | 2026-12-24T22:31:45.288605+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | ETH/USD | 1566.57 | 92.037 | 74.262 | +2.76% | +0.56% | 2.57x | 0.1 | 2026-12-24T22:31:45.288605+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | XLM/USD | 0.1191 | 91.560 | 70.896 | +3.38% | +1.13% | 2.94x | 4.7 | 2026-12-24T22:31:45.288605+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | SUI/USD | 0.5853 | 88.554 | 68.194 | +2.13% | +1.07% | 14.41x | 3.4 | 2026-12-24T22:31:45.288605+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | SOL/USD | 61.33 | 87.219 | 79.861 | +3.67% | +1.01% | 1.23x | 1.6 | 2026-12-24T22:31:45.288605+00:00 | Not calibrated | STRONG 79/100 | HIGH 62/100 | Watch | WATCH |
| 10 | LINK/USD | 7.95634 | 86.333 | 74.201 | +3.19% | +0.83% | 1.80x | 4.3 | 2026-12-24T22:31:45.288605+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Consider small entry | WATCH |
| 11 | AVAX/USD | 5.982 | 73.513 | 54.216 | +2.38% | +0.86% | 5.31x | 3.3 | 2026-12-24T22:31:45.288605+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 12 | XMR/USD | 388.89 | 71.237 | 70.115 | +2.82% | +0.88% | 0.67x | 9.3 | 2026-12-24T22:31:45.288605+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 91.048 | 49432.7 | +1.18% | 5.04x |
| 2 | XRP/USD | 86.749 | 0.81082 | +1.24% | 4.11x |
| 3 | PUMP/USD | 82.966 | 0.003099 | +2.23% | 2.13x |
| 4 | ENA/USD | 82.315 | 0.1316 | +1.70% | 14.58x |
| 5 | SOL/USD | 79.861 | 61.33 | +1.01% | 1.23x |
| 6 | HYPE/USD | 79.361 | 70.57 | +1.48% | 10.85x |
| 7 | ETH/USD | 74.262 | 1566.57 | +0.56% | 2.57x |
| 8 | LINK/USD | 74.201 | 7.95634 | +0.83% | 1.80x |
| 9 | XLM/USD | 70.896 | 0.1191 | +1.13% | 2.94x |
| 10 | XMR/USD | 70.115 | 388.89 | +0.88% | 0.67x |
| 11 | SUI/USD | 68.194 | 0.5853 | +1.07% | 14.41x |
| 12 | AVAX/USD | 54.216 | 5.982 | +0.86% | 5.31x |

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

- Persisted scans: 5317; predictions: 51546; observations: 3210963.
- Matured sampled outcomes across 1/6/24/48h: 152958; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1131 (sampled only; not a success-rate estimate).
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

**Writer:** 51677903461 · **Generation:** 5317 · **Legacy run:** 51677903461
**Main quote time:** 2026-12-24T22:31:53.643937+00:00 · **Legacy report time:** 2026-12-24T22:32:19.875993+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 49432.7 | 111.94 | +1.18% | 5.04x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XRP/USD ⭐ | 0.81082 | 107.93 | +1.24% | 4.11x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ENA/USD ⭐ | 0.1316 | 105.82 | +1.70% | 14.58x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | PUMP/USD ⭐ | 0.003099 | 105.47 | +2.23% | 2.13x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | HYPE/USD ⭐ | 70.57 | 101.75 | +1.48% | 10.85x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | ETH/USD ⭐ | 1566.57 | 92.04 | +0.56% | 2.57x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | XLM/USD ⭐ | 0.1191 | 91.56 | +1.13% | 2.94x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | SUI/USD ⭐ | 0.5853 | 88.55 | +1.07% | 14.41x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 9 | SOL/USD ⭐ | 61.33 | 87.22 | +1.01% | 1.23x | STRONG 89/100 | HIGH 62/100 | Watch |
| 10 | LINK/USD ⭐ | 7.95634 | 86.33 | +0.83% | 1.80x | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 11 | AVAX/USD | 5.982 | 73.51 | +0.86% | 5.31x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 12 | XMR/USD | 388.89 | 71.24 | +0.88% | 0.67x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 49395.8 | 100.00 | +1.18% | 5.04x | 161535 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XRP/USD ⭐ | 0.81036 | 100.00 | +1.24% | 4.11x | 49045 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | HYPE/USD ⭐ | 70.46 | 99.80 | +1.48% | 10.85x | 12409 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | ENA/USD ⭐ | 0.1317 | 98.10 | +1.70% | 14.58x | 6949 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | ZEC/USD | 802.64 | 96.27 | +4.14% | 1.82x | 48920 | STRONG 93/100 | HIGH 65/100 | Consider small entry |
| 6 | XLM/USD ⭐ | 0.1191 | 95.75 | +1.13% | 2.94x | 8733 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | ETH/USD ⭐ | 1565.74 | 92.23 | +0.56% | 2.57x | 54097 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | SOL/USD ⭐ | 61.27 | 92.22 | +1.01% | 1.23x | 33189 | STRONG 91/100 | HIGH 62/100 | Watch |
| 9 | PUMP/USD ⭐ | 0.003099 | 91.03 | +2.23% | 2.13x | 6630 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 10 | HBAR/USD | 0.04775 | 85.35 | +1.02% | 1.59x | 4219 | STRONG 88/100 | HIGH 60/100 | Consider small entry |
| 11 | SUI/USD ⭐ | 0.5853 | 85.35 | +1.07% | 14.41x | 7259 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 12 | LINK/USD ⭐ | 7.95634 | 83.08 | +0.83% | 1.80x | 6592 | STRONG 97/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** XBT/USD, XRP/USD, ENA/USD, PUMP/USD, HYPE/USD, ETH/USD, XLM/USD, SUI/USD, SOL/USD, LINK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
