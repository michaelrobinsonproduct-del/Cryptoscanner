# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T15:00:44.835394+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46672809353
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 9400b14f82050062368ebd58fdd1d397f9e75b2a (atomic ledger/results publication)
**Ledger generation:** 2601 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 25.482 | 104.389 | 83.059 | +4.54% | +1.27% | 19.34x | 7.5 | 2026-12-01T15:00:35.876724+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | PUMP/USD | 0.002934 | 103.743 | 86.011 | +4.67% | +0.55% | 3.89x | 3.4 | 2026-12-01T15:00:35.876724+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ENA/USD | 0.1093 | 97.865 | 78.248 | +5.30% | +0.92% | 4.20x | 18.4 | 2026-12-01T15:00:35.876724+00:00 | Not calibrated | STRONG 99/100 | HIGH 61/100 | Consider small entry | WATCH |
| 4 | XBT/USD | 60877.2 | 88.944 | 69.710 | +2.25% | +0.85% | 2.75x | 2.1 | 2026-12-01T15:00:35.876724+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | NEAR/USD | 3.2378 | 84.664 | 74.905 | +3.20% | +0.71% | 1.62x | 4.9 | 2026-12-01T15:00:35.876724+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | ETH/USD | 1700.54 | 83.017 | 68.860 | +2.23% | +0.63% | 2.10x | 3.5 | 2026-12-01T15:00:35.876724+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | XRP/USD | 0.95346 | 80.841 | 62.865 | +1.23% | +0.60% | 6.45x | 1.5 | 2026-12-01T15:00:35.876724+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | SKY/USD | 0.05389 | 76.006 | 76.099 | +8.15% | +1.01% | 0.49x | 9.3 | 2026-12-01T15:00:35.876724+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 9 | HYPE/USD | 69.92 | 69.223 | 72.935 | +2.87% | +0.26% | 0.50x | 4.3 | 2026-12-01T15:00:35.876724+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | SOL/USD | 73.36 | 65.399 | 62.719 | +1.20% | +0.62% | 0.96x | 1.4 | 2026-12-01T15:00:35.876724+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 11 | PAXG/USD | 3639.98 | 61.272 | 43.948 | +0.83% | +0.46% | 31.77x | 2.8 | 2026-12-01T15:00:35.876724+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 12 | BNB/USD | 561.72 | 49.845 | 45.479 | +1.45% | +0.41% | 1.23x | 2.8 | 2026-12-01T15:00:35.876724+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PUMP/USD | 86.011 | 0.002934 | +0.55% | 3.89x |
| 2 | VVV/USD | 83.059 | 25.482 | +1.27% | 19.34x |
| 3 | ENA/USD | 78.248 | 0.1093 | +0.92% | 4.20x |
| 4 | SKY/USD | 76.099 | 0.05389 | +1.01% | 0.49x |
| 5 | NEAR/USD | 74.905 | 3.2378 | +0.71% | 1.62x |
| 6 | HYPE/USD | 72.935 | 69.92 | +0.26% | 0.50x |
| 7 | XBT/USD | 69.710 | 60877.2 | +0.85% | 2.75x |
| 8 | ETH/USD | 68.860 | 1700.54 | +0.63% | 2.10x |
| 9 | XRP/USD | 62.865 | 0.95346 | +0.60% | 6.45x |
| 10 | SOL/USD | 62.719 | 73.36 | +0.62% | 0.96x |
| 11 | BNB/USD | 45.479 | 561.72 | +0.41% | 1.23x |
| 12 | PAXG/USD | 43.948 | 3639.98 | +0.46% | 31.77x |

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

- Persisted scans: 2601; predictions: 23408; observations: 1576554.
- Matured sampled outcomes across 1/6/24/48h: 62148; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 204 (sampled only; not a success-rate estimate).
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

**Writer:** 46672809353 · **Generation:** 2601 · **Legacy run:** 46672809353
**Main quote time:** 2026-12-01T15:00:44.835394+00:00 · **Legacy report time:** 2026-12-01T15:01:32.964199+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 25.482 | 104.39 | +1.27% | 19.34x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PUMP/USD ⭐ | 0.002934 | 103.74 | +0.55% | 3.89x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ENA/USD ⭐ | 0.1093 | 97.87 | +0.92% | 4.20x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 4 | XBT/USD ⭐ | 60877.2 | 88.94 | +0.85% | 2.75x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | NEAR/USD ⭐ | 3.2378 | 84.66 | +0.71% | 1.62x | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 6 | ETH/USD ⭐ | 1700.54 | 83.02 | +0.63% | 2.10x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | XRP/USD | 0.95346 | 80.84 | +0.60% | 6.45x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 8 | SKY/USD | 0.05389 | 76.01 | +1.01% | 0.49x | MODERATE 68/100 | VERY_HIGH 75/100 | Watch |
| 9 | HYPE/USD | 69.92 | 69.22 | +0.26% | 0.50x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 10 | SOL/USD | 73.36 | 65.40 | +0.62% | 0.96x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 11 | PAXG/USD | 3639.98 | 61.27 | +0.46% | 31.77x | STRONG 86/100 | HIGH 55/100 | Watch |
| 12 | BNB/USD | 561.72 | 49.85 | +0.41% | 1.23x | MODERATE 60/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 25.375 | 96.80 | +1.27% | 19.34x | 11179 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | PUMP/USD ⭐ | 0.002924 | 94.64 | +0.55% | 3.89x | 8138 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | ENA/USD ⭐ | 0.1087 | 92.91 | +0.92% | 4.20x | 4854 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | USELESS/USD | 0.09392 | 84.16 | +0.67% | 2.52x | 4763 | STRONG 82/100 | HIGH 67/100 | Consider small entry |
| 5 | NEAR/USD ⭐ | 3.2289 | 83.52 | +0.71% | 1.62x | 18254 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 6 | ETH/USD ⭐ | 1698.35 | 83.33 | +0.63% | 2.10x | 50296 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | XBT/USD ⭐ | 60743.7 | 78.97 | +0.85% | 2.75x | 179269 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | CC/USD | 0.07719 | 76.11 | +0.82% | 2.37x | 3951 | STRONG 93/100 | HIGH 60/100 | Consider small entry |
| 9 | SENT/USD | 0.026024 | 71.72 | +0.12% | 1.22x | 4371 | MODERATE 61/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** VVV/USD, PUMP/USD, ENA/USD, XBT/USD, NEAR/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
