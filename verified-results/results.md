# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T21:05:44.540829+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51666005793
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** bb31dd3827b8d1adc2ed5751985cb10753fa0646 (atomic ledger/results publication)
**Ledger generation:** 5311 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 757.69 | 114.865 | 96.633 | +6.46% | +0.65% | 3.00x | 6.7 | 2026-12-24T21:05:35.697278+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | PUMP/USD | 0.003029 | 100.771 | 84.281 | +8.49% | +0.30% | 2.59x | 6.6 | 2026-12-24T21:05:35.697278+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XRP/USD | 0.7973 | 91.434 | 75.507 | +2.97% | +0.34% | 2.42x | 0.6 | 2026-12-24T21:05:35.697278+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | MON/USD | 0.00882 | 85.840 | 67.415 | +5.50% | +0.68% | 2.63x | 11.3 | 2026-12-24T21:05:35.697278+00:00 | Not calibrated | STRONG 93/100 | HIGH 66/100 | Consider small entry | WATCH |
| 5 | ENA/USD | 0.1283 | 83.748 | 63.630 | +1.83% | +1.02% | 2.58x | 7.8 | 2026-12-24T21:05:35.697278+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | XBT/USD | 48478.2 | 82.494 | 76.935 | +3.13% | +0.30% | 1.41x | 0.0 | 2026-12-24T21:05:35.697278+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 7 | VVV/USD | 33.5 | 78.460 | 75.307 | +3.40% | +0.12% | 1.25x | 5.7 | 2026-12-24T21:05:35.697278+00:00 | Not calibrated | MODERATE 64/100 | HIGH 55/100 | Watch | WATCH |
| 8 | XLM/USD | 0.11825 | 73.449 | 67.407 | +2.64% | +0.74% | 1.23x | 1.4 | 2026-12-24T21:05:35.697278+00:00 | Not calibrated | STRONG 72/100 | HIGH 62/100 | Watch | WATCH |
| 9 | BABY/USD | 0.005087 | 73.232 | 73.495 | +9.63% | +0.59% | 0.68x | 7.9 | 2026-12-24T21:05:35.697278+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 10 | SOL/USD | 60.19 | 70.586 | 65.525 | +1.74% | +0.30% | 1.36x | 3.3 | 2026-12-24T21:05:35.697278+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 11 | ETH/USD | 1543.4 | 60.746 | 63.623 | +1.24% | +0.20% | 0.61x | 0.1 | 2026-12-24T21:05:35.697278+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | LINK/USD | 7.80709 | 57.733 | 58.597 | +1.25% | +0.19% | 0.82x | 1.1 | 2026-12-24T21:05:35.697278+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 96.633 | 757.69 | +0.65% | 3.00x |
| 2 | PUMP/USD | 84.281 | 0.003029 | +0.30% | 2.59x |
| 3 | XBT/USD | 76.935 | 48478.2 | +0.30% | 1.41x |
| 4 | XRP/USD | 75.507 | 0.7973 | +0.34% | 2.42x |
| 5 | VVV/USD | 75.307 | 33.5 | +0.12% | 1.25x |
| 6 | BABY/USD | 73.495 | 0.005087 | +0.59% | 0.68x |
| 7 | MON/USD | 67.415 | 0.00882 | +0.68% | 2.63x |
| 8 | XLM/USD | 67.407 | 0.11825 | +0.74% | 1.23x |
| 9 | SOL/USD | 65.525 | 60.19 | +0.30% | 1.36x |
| 10 | ENA/USD | 63.630 | 0.1283 | +1.02% | 2.58x |
| 11 | ETH/USD | 63.623 | 1543.4 | +0.20% | 0.61x |
| 12 | LINK/USD | 58.597 | 7.80709 | +0.19% | 0.82x |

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

- Persisted scans: 5311; predictions: 51474; observations: 3207345.
- Matured sampled outcomes across 1/6/24/48h: 152616; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1127 (sampled only; not a success-rate estimate).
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

**Writer:** 51666005793 · **Generation:** 5311 · **Legacy run:** 51666005793
**Main quote time:** 2026-12-24T21:05:44.540829+00:00 · **Legacy report time:** 2026-12-24T21:06:12.324124+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 757.69 | 114.86 | +0.65% | 3.00x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PUMP/USD ⭐ | 0.003029 | 100.77 | +0.30% | 2.59x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XRP/USD ⭐ | 0.7973 | 91.43 | +0.34% | 2.42x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | MON/USD ⭐ | 0.00882 | 85.84 | +0.68% | 2.63x | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 5 | ENA/USD | 0.1283 | 83.75 | +1.02% | 2.58x | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 6 | XBT/USD ⭐ | 48478.2 | 82.49 | +0.30% | 1.41x | STRONG 96/100 | HIGH 55/100 | Watch |
| 7 | VVV/USD ⭐ | 33.5 | 78.46 | +0.12% | 1.25x | STRONG 74/100 | HIGH 55/100 | Watch |
| 8 | XLM/USD ⭐ | 0.11825 | 73.45 | +0.74% | 1.23x | STRONG 82/100 | HIGH 62/100 | Watch |
| 9 | BABY/USD | 0.005087 | 73.23 | +0.59% | 0.68x | MODERATE 67/100 | VERY_HIGH 75/100 | Watch |
| 10 | SOL/USD ⭐ | 60.19 | 70.59 | +0.30% | 1.36x | STRONG 90/100 | HIGH 55/100 | Watch |
| 11 | ETH/USD | 1543.4 | 60.75 | +0.20% | 0.61x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 12 | LINK/USD | 7.80709 | 57.73 | +0.19% | 0.82x | MODERATE 49/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 757.69 | 100.00 | +0.65% | 3.00x | 46663 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XRP/USD ⭐ | 0.79729 | 93.39 | +0.34% | 2.42x | 49039 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XBT/USD ⭐ | 48473.1 | 91.97 | +0.30% | 1.41x | 160889 | STRONG 100/100 | HIGH 55/100 | Watch |
| 4 | PUMP/USD ⭐ | 0.003029 | 84.80 | +0.30% | 2.59x | 6641 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | BMT/USD | 0.01625 | 82.09 | +1.11% | 12.30x | 2680 | STRONG 91/100 | VERY_HIGH 73/100 | Watch |
| 6 | MON/USD ⭐ | 0.00882 | 81.33 | +0.68% | 2.63x | 3241 | STRONG 96/100 | VERY_HIGH 72/100 | Watch |
| 7 | VVV/USD ⭐ | 33.5 | 80.00 | +0.12% | 1.25x | 10014 | STRONG 75/100 | HIGH 55/100 | Watch |
| 8 | VIRTUAL/USD | 0.3252 | 77.39 | +0.46% | 2.06x | 2496 | STRONG 94/100 | HIGH 60/100 | Consider small entry |
| 9 | XLM/USD ⭐ | 0.118277 | 77.13 | +0.74% | 1.23x | 8734 | STRONG 84/100 | HIGH 62/100 | Watch |
| 10 | SOL/USD ⭐ | 60.17 | 71.49 | +0.30% | 1.36x | 33336 | STRONG 91/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ZEC/USD, PUMP/USD, XRP/USD, MON/USD, XBT/USD, VVV/USD, XLM/USD, SOL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
