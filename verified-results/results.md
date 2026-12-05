# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T06:25:47.032651+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47488329063
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 41e99601b64066d9a9de29824839017aa5bc78ed (atomic ledger/results publication)
**Ledger generation:** 3093 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ENA/USD | 0.0898 | 100.036 | 83.356 | +5.65% | +0.34% | 9.07x | 22.3 | 2026-12-05T06:25:38.739564+00:00 | Not calibrated | STRONG 95/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | PUMP/USD | 0.002299 | 94.528 | 77.788 | +4.41% | +0.35% | 2.86x | 8.7 | 2026-12-05T06:25:38.739564+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | SKY/USD | 0.04254 | 89.669 | 70.640 | +6.35% | +0.81% | 5.61x | 16.5 | 2026-12-05T06:25:38.739564+00:00 | Not calibrated | STRONG 95/100 | HIGH 66/100 | Consider small entry | WATCH |
| 4 | TON/USD | 0.732 | 81.692 | 78.462 | +6.55% | -0.14% | 1.39x | 13.7 | 2026-12-05T06:25:38.739564+00:00 | Not calibrated | MODERATE 56/100 | HIGH 67/100 | Watch | WATCH |
| 5 | CC/USD | 0.06839 | 80.004 | 77.801 | +5.95% | +1.08% | 0.68x | 11.7 | 2026-12-05T06:25:38.739564+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | TRUMP/USD | 0.7375 | 74.606 | 77.882 | +7.01% | +0.49% | 0.43x | 13.6 | 2026-12-05T06:25:38.739564+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | HBAR/USD | 0.045 | 70.089 | 68.359 | +2.23% | +0.65% | 0.85x | 4.5 | 2026-12-05T06:25:38.739564+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 8 | XLM/USD | 0.106445 | 69.396 | 71.122 | +2.61% | +0.20% | 0.73x | 4.2 | 2026-12-05T06:25:38.739564+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | UNI/USD | 3.8154 | 68.251 | 70.974 | +2.60% | +0.35% | 0.55x | 4.5 | 2026-12-05T06:25:38.739564+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | VVV/USD | 22.654 | 67.832 | 84.755 | +4.79% | -1.87% | 0.24x | 7.5 | 2026-12-05T06:25:38.739564+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 11 | BNB/USD | 441.66 | 67.672 | 71.403 | +2.78% | +0.18% | 0.54x | 6.1 | 2026-12-05T06:25:38.739564+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | LTC/USD | 34.26 | 66.146 | 66.441 | +1.84% | +0.35% | 0.79x | 2.9 | 2026-12-05T06:25:38.739564+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 84.755 | 22.654 | -1.87% | 0.24x |
| 2 | ENA/USD | 83.356 | 0.0898 | +0.34% | 9.07x |
| 3 | TON/USD | 78.462 | 0.732 | -0.14% | 1.39x |
| 4 | TRUMP/USD | 77.882 | 0.7375 | +0.49% | 0.43x |
| 5 | CC/USD | 77.801 | 0.06839 | +1.08% | 0.68x |
| 6 | PUMP/USD | 77.788 | 0.002299 | +0.35% | 2.86x |
| 7 | BNB/USD | 71.403 | 441.66 | +0.18% | 0.54x |
| 8 | XLM/USD | 71.122 | 0.106445 | +0.20% | 0.73x |
| 9 | UNI/USD | 70.974 | 3.8154 | +0.35% | 0.55x |
| 10 | SKY/USD | 70.640 | 0.04254 | +0.81% | 5.61x |
| 11 | HBAR/USD | 68.359 | 0.045 | +0.65% | 0.85x |
| 12 | LTC/USD | 66.441 | 34.26 | +0.35% | 0.79x |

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

- Persisted scans: 3093; predictions: 28115; observations: 1875801.
- Matured sampled outcomes across 1/6/24/48h: 77638; gap abstentions: 31058. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 408 (sampled only; not a success-rate estimate).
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

**Writer:** 47488329063 · **Generation:** 3093 · **Legacy run:** 47488329063
**Main quote time:** 2026-12-05T06:25:47.032651+00:00 · **Legacy report time:** 2026-12-05T06:26:15.157332+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD ⭐ | 0.0898 | 100.04 | +0.34% | 9.07x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | PUMP/USD ⭐ | 0.002299 | 94.53 | +0.35% | 2.86x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | SKY/USD ⭐ | 0.04254 | 89.67 | +0.81% | 5.61x | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 4 | TON/USD | 0.732 | 81.69 | -0.14% | 1.39x | MODERATE 56/100 | HIGH 67/100 | Watch |
| 5 | CC/USD | 0.06839 | 80.00 | +1.08% | 0.68x | MODERATE 65/100 | VERY_HIGH 76/100 | Watch |
| 6 | TRUMP/USD | 0.7375 | 74.61 | +0.49% | 0.43x | MODERATE 62/100 | VERY_HIGH 76/100 | Watch |
| 7 | HBAR/USD | 0.045 | 70.09 | +0.65% | 0.85x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 8 | XLM/USD | 0.106445 | 69.40 | +0.20% | 0.73x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 9 | UNI/USD | 3.8154 | 68.25 | +0.35% | 0.55x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 10 | VVV/USD | 22.654 | 67.83 | -1.87% | 0.24x | WEAK 39/100 | VERY_HIGH 80/100 | Do nothing |
| 11 | BNB/USD | 441.66 | 67.67 | +0.18% | 0.54x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 12 | LTC/USD | 34.26 | 66.15 | +0.35% | 0.79x | MODERATE 63/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD ⭐ | 0.0898 | 94.01 | +0.34% | 9.07x | 10505 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | PUMP/USD ⭐ | 0.002299 | 91.27 | +0.35% | 2.86x | 9578 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | SKY/USD ⭐ | 0.04254 | 83.09 | +0.81% | 5.61x | 5478 | STRONG 100/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** ENA/USD, PUMP/USD, SKY/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
