# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T21:50:54.227775+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52846204688
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 27a07aa8bf1d5dd436c6f5f9b6bc5f3de4898366 (atomic ledger/results publication)
**Ledger generation:** 5986 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | UNI/USD | 4.8753 | 113.577 | 97.333 | +8.03% | +0.25% | 16.33x | 5.3 | 2026-12-30T21:50:47.884091+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | LIGHTER/USD | 2.435 | 109.283 | 81.635 | +10.73% | +2.53% | 5.30x | 12.3 | 2026-12-30T21:50:47.884091+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | ZEC/USD | 968.12 | 104.004 | 97.521 | +11.94% | +1.43% | 0.93x | 5.0 | 2026-12-30T21:50:47.884091+00:00 | Not calibrated | STRONG 80/100 | HIGH 62/100 | Watch | WATCH |
| 4 | CC/USD | 0.09647 | 103.939 | 98.444 | +7.69% | +0.89% | 1.10x | 3.1 | 2026-12-30T21:50:47.884091+00:00 | Not calibrated | STRONG 85/100 | HIGH 62/100 | Watch | WATCH |
| 5 | NEAR/USD | 2.5338 | 96.600 | 94.669 | +11.16% | +0.96% | 0.72x | 10.7 | 2026-12-30T21:50:47.884091+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | ENA/USD | 0.1247 | 96.215 | 76.345 | +6.76% | +0.97% | 5.11x | 16.1 | 2026-12-30T21:50:47.884091+00:00 | Not calibrated | STRONG 98/100 | HIGH 61/100 | Consider small entry | WATCH |
| 7 | XBT/USD | 48988.7 | 85.096 | 69.066 | +2.01% | +0.21% | 5.61x | 0.0 | 2026-12-30T21:50:47.884091+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | ETH/USD | 1573.08 | 77.971 | 71.238 | +2.40% | +0.22% | 1.56x | 1.1 | 2026-12-30T21:50:47.884091+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | HYPE/USD | 65.76 | 76.634 | 64.068 | +1.51% | +0.54% | 1.99x | 3.0 | 2026-12-30T21:50:47.884091+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Consider small entry | WATCH |
| 10 | NIGHT/USD | 0.04215 | 75.421 | 74.426 | +3.28% | -0.28% | 1.24x | 7.1 | 2026-12-30T21:50:47.884091+00:00 | Not calibrated | MODERATE 48/100 | HIGH 68/100 | Watch | WATCH |
| 11 | PEPE/USD | 3.859e-06 | 67.181 | 54.965 | +2.42% | +0.63% | 1.91x | 2.6 | 2026-12-30T21:50:47.884091+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 12 | DOT/USD | 0.5272 | 64.050 | 47.814 | +1.72% | +0.25% | 2.83x | 1.9 | 2026-12-30T21:50:47.884091+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 98.444 | 0.09647 | +0.89% | 1.10x |
| 2 | ZEC/USD | 97.521 | 968.12 | +1.43% | 0.93x |
| 3 | UNI/USD | 97.333 | 4.8753 | +0.25% | 16.33x |
| 4 | NEAR/USD | 94.669 | 2.5338 | +0.96% | 0.72x |
| 5 | LIGHTER/USD | 81.635 | 2.435 | +2.53% | 5.30x |
| 6 | ENA/USD | 76.345 | 0.1247 | +0.97% | 5.11x |
| 7 | NIGHT/USD | 74.426 | 0.04215 | -0.28% | 1.24x |
| 8 | ETH/USD | 71.238 | 1573.08 | +0.22% | 1.56x |
| 9 | XBT/USD | 69.066 | 48988.7 | +0.21% | 5.61x |
| 10 | HYPE/USD | 64.068 | 65.76 | +0.54% | 1.99x |
| 11 | PEPE/USD | 54.965 | 3.859e-06 | +0.63% | 1.91x |
| 12 | DOT/USD | 47.814 | 0.5272 | +0.25% | 2.83x |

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

- Persisted scans: 5986; predictions: 57858; observations: 3615051.
- Matured sampled outcomes across 1/6/24/48h: 176840; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1179 (sampled only; not a success-rate estimate).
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

**Writer:** 52846204688 · **Generation:** 5986 · **Legacy run:** 52846204688
**Main quote time:** 2026-12-30T21:50:54.227775+00:00 · **Legacy report time:** 2026-12-30T21:51:41.613016+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD ⭐ | 4.8753 | 113.58 | +0.25% | 16.33x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | LIGHTER/USD ⭐ | 2.435 | 109.28 | +2.53% | 5.30x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | ZEC/USD | 968.12 | 104.00 | +1.43% | 0.93x | STRONG 80/100 | HIGH 62/100 | Watch |
| 4 | CC/USD ⭐ | 0.09647 | 103.94 | +0.89% | 1.10x | STRONG 95/100 | HIGH 62/100 | Watch |
| 5 | NEAR/USD | 2.5338 | 96.60 | +0.96% | 0.72x | STRONG 73/100 | VERY_HIGH 76/100 | Watch |
| 6 | ENA/USD ⭐ | 0.1247 | 96.22 | +0.97% | 5.11x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 7 | XBT/USD ⭐ | 48988.7 | 85.10 | +0.21% | 5.61x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | ETH/USD ⭐ | 1573.08 | 77.97 | +0.22% | 1.56x | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 9 | HYPE/USD | 65.76 | 76.63 | +0.54% | 1.99x | STRONG 83/100 | HIGH 55/100 | Consider small entry |
| 10 | NIGHT/USD | 0.04215 | 75.42 | -0.28% | 1.24x | MODERATE 48/100 | HIGH 68/100 | Watch |
| 11 | PEPE/USD | 3.859e-06 | 67.18 | +0.63% | 1.91x | STRONG 79/100 | HIGH 55/100 | Watch |
| 12 | DOT/USD | 0.5272 | 64.05 | +0.25% | 2.83x | STRONG 87/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD ⭐ | 4.8738 | 95.20 | +0.25% | 16.33x | 8380 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | LIGHTER/USD ⭐ | 2.439 | 93.28 | +2.53% | 5.30x | 5779 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | CC/USD ⭐ | 0.09633 | 90.63 | +0.89% | 1.10x | 16557 | STRONG 90/100 | HIGH 62/100 | Watch |
| 4 | ENA/USD ⭐ | 0.1243 | 86.53 | +0.97% | 5.11x | 4294 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 5 | XBT/USD ⭐ | 48946.5 | 83.65 | +0.21% | 5.61x | 126411 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | ETH/USD ⭐ | 1572.06 | 82.81 | +0.22% | 1.56x | 40068 | STRONG 96/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** UNI/USD, LIGHTER/USD, CC/USD, ENA/USD, XBT/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
