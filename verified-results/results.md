# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T14:15:52.847847+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51601558942
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d3644de0a0230e9d8a1ffbc5d9c8c3598ed3dc4f (atomic ledger/results publication)
**Ledger generation:** 5280 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 48567.7 | 93.205 | 78.268 | +3.33% | -0.01% | 3.79x | 0.0 | 2026-12-24T14:15:44.699003+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Watch | WATCH |
| 2 | VIRTUAL/USD | 0.3316 | 92.195 | 71.687 | +6.97% | +1.10% | 6.90x | 15.1 | 2026-12-24T14:15:44.699003+00:00 | Not calibrated | STRONG 96/100 | HIGH 66/100 | Consider small entry | WATCH |
| 3 | ZEC/USD | 756.13 | 91.392 | 95.623 | +6.24% | -0.38% | 0.77x | 6.1 | 2026-12-24T14:15:44.699003+00:00 | Not calibrated | MODERATE 51/100 | HIGH 68/100 | Watch | WATCH |
| 4 | STRK/USD | 0.06094 | 90.629 | 75.057 | +10.72% | +1.74% | 1.69x | 21.4 | 2026-12-24T14:15:44.699003+00:00 | Not calibrated | STRONG 80/100 | HIGH 67/100 | Consider small entry | WATCH |
| 5 | CC/USD | 0.08315 | 82.841 | 70.854 | +5.25% | +0.70% | 1.85x | 2.4 | 2026-12-24T14:15:44.699003+00:00 | Not calibrated | STRONG 86/100 | HIGH 60/100 | Consider small entry | WATCH |
| 6 | ETH/USD | 1571.71 | 80.239 | 75.254 | +3.09% | +0.23% | 1.38x | 2.8 | 2026-12-24T14:15:44.699003+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 7 | XRP/USD | 0.79787 | 79.969 | 76.273 | +3.05% | +0.55% | 1.09x | 0.1 | 2026-12-24T14:15:44.699003+00:00 | Not calibrated | STRONG 75/100 | HIGH 62/100 | Watch | WATCH |
| 8 | XDG/USD | 0.0503252 | 77.958 | 62.867 | +1.18% | +0.02% | 7.35x | 0.8 | 2026-12-24T14:15:44.699003+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 9 | SOL/USD | 60.61 | 77.075 | 71.332 | +2.45% | +0.31% | 1.42x | 1.7 | 2026-12-24T14:15:44.699003+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 10 | PUMP/USD | 0.002976 | 76.160 | 84.405 | +6.59% | -0.37% | 0.36x | 10.1 | 2026-12-24T14:15:44.699003+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 11 | XLM/USD | 0.1182 | 74.612 | 59.984 | +2.59% | +0.65% | 2.14x | 1.8 | 2026-12-24T14:15:44.699003+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 12 | ENA/USD | 0.1325 | 73.517 | 80.279 | +5.16% | -0.15% | 0.40x | 15.1 | 2026-12-24T14:15:44.699003+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 82/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 95.623 | 756.13 | -0.38% | 0.77x |
| 2 | PUMP/USD | 84.405 | 0.002976 | -0.37% | 0.36x |
| 3 | ENA/USD | 80.279 | 0.1325 | -0.15% | 0.40x |
| 4 | XBT/USD | 78.268 | 48567.7 | -0.01% | 3.79x |
| 5 | XRP/USD | 76.273 | 0.79787 | +0.55% | 1.09x |
| 6 | ETH/USD | 75.254 | 1571.71 | +0.23% | 1.38x |
| 7 | STRK/USD | 75.057 | 0.06094 | +1.74% | 1.69x |
| 8 | VIRTUAL/USD | 71.687 | 0.3316 | +1.10% | 6.90x |
| 9 | SOL/USD | 71.332 | 60.61 | +0.31% | 1.42x |
| 10 | CC/USD | 70.854 | 0.08315 | +0.70% | 1.85x |
| 11 | XDG/USD | 62.867 | 0.0503252 | +0.02% | 7.35x |
| 12 | XLM/USD | 59.984 | 0.1182 | +0.65% | 2.14x |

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

- Persisted scans: 5280; predictions: 51102; observations: 3188653.
- Matured sampled outcomes across 1/6/24/48h: 151159; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1115 (sampled only; not a success-rate estimate).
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

**Writer:** 51601558942 · **Generation:** 5280 · **Legacy run:** 51601558942
**Main quote time:** 2026-12-24T14:15:52.847847+00:00 · **Legacy report time:** 2026-12-24T14:17:13.514280+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD | 48567.7 | 93.20 | -0.01% | 3.79x | STRONG 77/100 | HIGH 61/100 | Watch |
| 2 | VIRTUAL/USD | 0.3316 | 92.20 | +1.10% | 6.90x | STRONG 96/100 | HIGH 66/100 | Consider small entry |
| 3 | ZEC/USD | 756.13 | 91.39 | -0.38% | 0.77x | MODERATE 51/100 | HIGH 68/100 | Watch |
| 4 | STRK/USD ⭐ | 0.06094 | 90.63 | +1.74% | 1.69x | STRONG 90/100 | HIGH 67/100 | Consider small entry |
| 5 | CC/USD ⭐ | 0.08315 | 82.84 | +0.70% | 1.85x | STRONG 96/100 | HIGH 60/100 | Consider small entry |
| 6 | ETH/USD ⭐ | 1571.71 | 80.24 | +0.23% | 1.38x | STRONG 95/100 | HIGH 55/100 | Watch |
| 7 | XRP/USD ⭐ | 0.79787 | 79.97 | +0.55% | 1.09x | STRONG 85/100 | HIGH 62/100 | Watch |
| 8 | XDG/USD | 0.0503252 | 77.96 | +0.02% | 7.35x | STRONG 84/100 | HIGH 55/100 | Watch |
| 9 | SOL/USD ⭐ | 60.61 | 77.07 | +0.31% | 1.42x | STRONG 94/100 | HIGH 55/100 | Watch |
| 10 | PUMP/USD | 0.002976 | 76.16 | -0.37% | 0.36x | WEAK 38/100 | VERY_HIGH 82/100 | Watch |
| 11 | XLM/USD | 0.1182 | 74.61 | +0.65% | 2.14x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 12 | ENA/USD | 0.1325 | 73.52 | -0.15% | 0.40x | WEAK 37/100 | VERY_HIGH 82/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1570.91 | 90.59 | +0.23% | 1.38x | 46370 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | XRP/USD ⭐ | 0.79785 | 88.82 | +0.55% | 1.09x | 22805 | STRONG 89/100 | HIGH 62/100 | Watch |
| 3 | STRK/USD ⭐ | 0.06115 | 84.46 | +1.74% | 1.69x | 6072 | STRONG 87/100 | HIGH 67/100 | Consider small entry |
| 4 | CC/USD ⭐ | 0.0831 | 84.04 | +0.70% | 1.85x | 5641 | STRONG 97/100 | HIGH 60/100 | Consider small entry |
| 5 | SOL/USD ⭐ | 60.6 | 80.52 | +0.31% | 1.42x | 30325 | STRONG 95/100 | HIGH 55/100 | Watch |

**Same-run overlap:** STRK/USD, CC/USD, ETH/USD, XRP/USD, SOL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
