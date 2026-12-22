# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T04:13:09.828576+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50969476849
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2c94f4198a465e09c0a60f51e3e10f0e0dfe66da (atomic ledger/results publication)
**Ledger generation:** 4968 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 618.86 | 78.597 | 63.950 | +1.58% | +0.47% | 2.23x | 4.2 | 2026-12-22T04:13:03.226463+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ONDO/USD | 0.15249 | 71.940 | 73.209 | +3.26% | +0.91% | 0.42x | 9.2 | 2026-12-22T04:13:03.226463+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | XLM/USD | 0.11233 | 70.013 | 53.450 | +0.84% | +0.31% | 5.01x | 1.8 | 2026-12-22T04:13:03.226463+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | XBT/USD | 45790.8 | 65.838 | 67.325 | +1.76% | -0.04% | 0.87x | 0.0 | 2026-12-22T04:13:03.226463+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 5 | VVV/USD | 29.908 | 65.188 | 71.058 | +2.75% | -0.28% | 0.55x | 6.4 | 2026-12-22T04:13:03.226463+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | SUI/USD | 0.5611 | 62.477 | 55.599 | +0.34% | +0.02% | 1.68x | 3.6 | 2026-12-22T04:13:03.226463+00:00 | Not calibrated | MODERATE 66/100 | HIGH 55/100 | Watch | WATCH |
| 7 | ETH/USD | 1504.06 | 58.275 | 63.584 | +1.23% | -0.19% | 0.56x | 0.1 | 2026-12-22T04:13:03.226463+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | XDG/USD | 0.0480686 | 56.371 | 46.014 | +0.79% | +0.06% | 2.01x | 0.2 | 2026-12-22T04:13:03.226463+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 9 | XRP/USD | 0.75687 | 53.208 | 57.943 | +0.43% | +0.21% | 0.42x | 0.1 | 2026-12-22T04:13:03.226463+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | LTC/USD | 41.85 | 51.864 | 54.645 | +0.46% | +0.12% | 0.66x | 2.4 | 2026-12-22T04:13:03.226463+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | TAO/USD | 168.1258 | 47.293 | 53.203 | +0.81% | -0.35% | 0.59x | 4.1 | 2026-12-22T04:13:03.226463+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | SHIB/USD | 3.142e-06 | 45.376 | 29.580 | +0.38% | +0.16% | 10.47x | 9.6 | 2026-12-22T04:13:03.226463+00:00 | Not calibrated | MODERATE 68/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ONDO/USD | 73.209 | 0.15249 | +0.91% | 0.42x |
| 2 | VVV/USD | 71.058 | 29.908 | -0.28% | 0.55x |
| 3 | XBT/USD | 67.325 | 45790.8 | -0.04% | 0.87x |
| 4 | ZEC/USD | 63.950 | 618.86 | +0.47% | 2.23x |
| 5 | ETH/USD | 63.584 | 1504.06 | -0.19% | 0.56x |
| 6 | XRP/USD | 57.943 | 0.75687 | +0.21% | 0.42x |
| 7 | SUI/USD | 55.599 | 0.5611 | +0.02% | 1.68x |
| 8 | LTC/USD | 54.645 | 41.85 | +0.12% | 0.66x |
| 9 | XLM/USD | 53.450 | 0.11233 | +0.31% | 5.01x |
| 10 | TAO/USD | 53.203 | 168.1258 | -0.35% | 0.59x |
| 11 | XDG/USD | 46.014 | 0.0480686 | +0.06% | 2.01x |
| 12 | SHIB/USD | 29.580 | 3.142e-06 | +0.16% | 10.47x |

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

- Persisted scans: 4968; predictions: 48331; observations: 3001788.
- Matured sampled outcomes across 1/6/24/48h: 141924; gap abstentions: 48599. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 995 (sampled only; not a success-rate estimate).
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

**Writer:** 50969476849 · **Generation:** 4968 · **Legacy run:** 50969476849
**Main quote time:** 2026-12-22T04:13:09.828576+00:00 · **Legacy report time:** 2026-12-22T04:13:54.446592+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 618.86 | 78.60 | +0.47% | 2.23x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ONDO/USD | 0.15249 | 71.94 | +0.91% | 0.42x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 3 | XLM/USD ⭐ | 0.11233 | 70.01 | +0.31% | 5.01x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XBT/USD | 45790.8 | 65.84 | -0.04% | 0.87x | WEAK 38/100 | HIGH 68/100 | Watch |
| 5 | VVV/USD | 29.908 | 65.19 | -0.28% | 0.55x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 6 | SUI/USD | 0.5611 | 62.48 | +0.02% | 1.68x | MODERATE 66/100 | HIGH 55/100 | Watch |
| 7 | ETH/USD | 1504.06 | 58.28 | -0.19% | 0.56x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | XDG/USD | 0.0480686 | 56.37 | +0.06% | 2.01x | STRONG 73/100 | HIGH 55/100 | Watch |
| 9 | XRP/USD | 0.75687 | 53.21 | +0.21% | 0.42x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 10 | LTC/USD | 41.85 | 51.86 | +0.12% | 0.66x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 11 | TAO/USD | 168.1258 | 47.29 | -0.35% | 0.59x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | SHIB/USD | 3.142e-06 | 45.38 | +0.16% | 10.47x | MODERATE 68/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FET/USD | 0.0821 | 77.85 | +0.37% | 2.14x | 4290 | STRONG 79/100 | VERY_HIGH 72/100 | Watch |
| 2 | ZEC/USD ⭐ | 618.86 | 73.39 | +0.47% | 2.23x | 23278 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XLM/USD ⭐ | 0.112564 | 66.12 | +0.31% | 5.01x | 7915 | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 4 | DGAI/USD | 0.72516 | 65.90 | +0.11% | 1.08x | 41694 | MODERATE 48/100 | VERY_HIGH 74/100 | Watch |
| 5 | AKE/USD | 0.00040201 | 60.27 | +0.37% | 1.62x | 2727 | MODERATE 65/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** ZEC/USD, XLM/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
