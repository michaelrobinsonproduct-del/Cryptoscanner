# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T17:42:24.213690+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46705714461
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 6be7fa8467c653306fdb98ddb419a39ba7192288 (atomic ledger/results publication)
**Ledger generation:** 2617 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 859.94 | 86.497 | 67.422 | +2.01% | +0.82% | 2.59x | 3.3 | 2026-12-01T17:42:15.911598+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | NEAR/USD | 3.2916 | 85.078 | 86.646 | +4.91% | +0.44% | 0.62x | 5.5 | 2026-12-01T17:42:15.911598+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | HYPE/USD | 69.15 | 84.786 | 66.430 | +1.74% | +0.67% | 8.69x | 1.4 | 2026-12-01T17:42:15.911598+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | ENA/USD | 0.1092 | 82.137 | 82.060 | +5.20% | +0.56% | 0.73x | 9.2 | 2026-12-01T17:42:15.911598+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | PUMP/USD | 0.002921 | 72.841 | 79.347 | +4.21% | +0.48% | 0.11x | 10.2 | 2026-12-01T17:42:15.911598+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | XLM/USD | 0.126506 | 70.898 | 67.084 | +1.93% | +0.38% | 1.19x | 0.1 | 2026-12-01T17:42:15.911598+00:00 | Not calibrated | STRONG 70/100 | HIGH 62/100 | Watch | WATCH |
| 7 | SKY/USD | 0.05285 | 68.782 | 75.821 | +6.06% | +0.15% | 0.22x | 5.7 | 2026-12-01T17:42:15.911598+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 8 | XBT/USD | 60721.2 | 67.073 | 68.903 | +1.99% | +0.10% | 0.77x | 0.0 | 2026-12-01T17:42:15.911598+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |
| 9 | ETH/USD | 1689.33 | 66.087 | 65.404 | +1.55% | +0.16% | 0.99x | 0.9 | 2026-12-01T17:42:15.911598+00:00 | Not calibrated | MODERATE 53/100 | HIGH 62/100 | Watch | WATCH |
| 10 | VVV/USD | 25.185 | 64.620 | 70.970 | +3.32% | +0.27% | 0.23x | 9.5 | 2026-12-01T17:42:15.911598+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | SUI/USD | 0.6836 | 62.703 | 69.331 | +2.15% | +0.32% | 0.18x | 1.5 | 2026-12-01T17:42:15.911598+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XRP/USD | 0.95587 | 61.154 | 65.285 | +1.48% | +0.28% | 0.45x | 0.2 | 2026-12-01T17:42:15.911598+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 86.646 | 3.2916 | +0.44% | 0.62x |
| 2 | ENA/USD | 82.060 | 0.1092 | +0.56% | 0.73x |
| 3 | PUMP/USD | 79.347 | 0.002921 | +0.48% | 0.11x |
| 4 | SKY/USD | 75.821 | 0.05285 | +0.15% | 0.22x |
| 5 | VVV/USD | 70.970 | 25.185 | +0.27% | 0.23x |
| 6 | SUI/USD | 69.331 | 0.6836 | +0.32% | 0.18x |
| 7 | XBT/USD | 68.903 | 60721.2 | +0.10% | 0.77x |
| 8 | ZEC/USD | 67.422 | 859.94 | +0.82% | 2.59x |
| 9 | XLM/USD | 67.084 | 0.126506 | +0.38% | 1.19x |
| 10 | HYPE/USD | 66.430 | 69.15 | +0.67% | 8.69x |
| 11 | ETH/USD | 65.404 | 1689.33 | +0.16% | 0.99x |
| 12 | XRP/USD | 65.285 | 0.95587 | +0.28% | 0.45x |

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

- Persisted scans: 2617; predictions: 23600; observations: 1586323.
- Matured sampled outcomes across 1/6/24/48h: 62927; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 208 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46705714461 · **Generation:** 2617 · **Legacy run:** 46705714461
**Main quote time:** 2026-12-01T17:42:24.213690+00:00 · **Legacy report time:** 2026-12-01T17:43:12.743184+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 859.94 | 86.50 | +0.82% | 2.59x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NEAR/USD | 3.2916 | 85.08 | +0.44% | 0.62x | STRONG 73/100 | VERY_HIGH 70/100 | Watch |
| 3 | HYPE/USD | 69.15 | 84.79 | +0.67% | 8.69x | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 4 | ENA/USD | 0.1092 | 82.14 | +0.56% | 0.73x | STRONG 71/100 | VERY_HIGH 70/100 | Watch |
| 5 | PUMP/USD | 0.002921 | 72.84 | +0.48% | 0.11x | MODERATE 61/100 | VERY_HIGH 76/100 | Watch |
| 6 | XLM/USD ⭐ | 0.126506 | 70.90 | +0.38% | 1.19x | STRONG 80/100 | HIGH 62/100 | Watch |
| 7 | SKY/USD | 0.05285 | 68.78 | +0.15% | 0.22x | MODERATE 54/100 | VERY_HIGH 75/100 | Watch |
| 8 | XBT/USD | 60721.2 | 67.07 | +0.10% | 0.77x | MODERATE 54/100 | HIGH 62/100 | Watch |
| 9 | ETH/USD | 1689.33 | 66.09 | +0.16% | 0.99x | MODERATE 53/100 | HIGH 62/100 | Watch |
| 10 | VVV/USD | 25.185 | 64.62 | +0.27% | 0.23x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 11 | SUI/USD | 0.6836 | 62.70 | +0.32% | 0.18x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 12 | XRP/USD | 0.95587 | 61.15 | +0.28% | 0.45x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XTEN/USD | 0.1389 | 88.60 | +1.39% | 1.31x | 14011 | STRONG 74/100 | HIGH 67/100 | Watch |
| 2 | ZEC/USD ⭐ | 861.79 | 84.50 | +0.82% | 2.59x | 29303 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XLM/USD ⭐ | 0.126739 | 78.34 | +0.38% | 1.19x | 8505 | STRONG 84/100 | HIGH 62/100 | Watch |

**Same-run overlap:** ZEC/USD, XLM/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
