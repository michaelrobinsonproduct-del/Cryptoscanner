# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T04:42:10.461320+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50444019452
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e9d8ebe10196d3f0814bf85c17e9ae666964b6d5 (atomic ledger/results publication)
**Ledger generation:** 4648 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 170.8735 | 89.945 | 81.158 | +4.05% | +0.39% | 1.68x | 4.4 | 2026-12-19T04:42:02.748938+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | PUMP/USD | 0.00289 | 89.621 | 80.822 | +5.36% | -0.03% | 1.90x | 3.5 | 2026-12-19T04:42:02.748938+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 3 | SOL/USD | 59.71 | 84.017 | 77.835 | +3.50% | +0.05% | 1.59x | 3.4 | 2026-12-19T04:42:02.748938+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 4 | XMR/USD | 368.34 | 82.338 | 70.661 | +2.90% | +0.44% | 1.95x | 9.2 | 2026-12-19T04:42:02.748938+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | XRP/USD | 0.79305 | 79.236 | 75.845 | +2.99% | +0.18% | 1.25x | 0.1 | 2026-12-19T04:42:02.748938+00:00 | Not calibrated | MODERATE 65/100 | HIGH 55/100 | Watch | WATCH |
| 6 | NEAR/USD | 2.4376 | 78.879 | 78.219 | +3.55% | +0.06% | 1.04x | 3.3 | 2026-12-19T04:42:02.748938+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 7 | WLD/USD | 0.2557 | 77.435 | 76.706 | +8.99% | -0.04% | 1.09x | 11.7 | 2026-12-19T04:42:02.748938+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 8 | NIGHT/USD | 0.03764 | 73.508 | 77.476 | +4.91% | -0.37% | 0.79x | 10.6 | 2026-12-19T04:42:02.748938+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 9 | XBT/USD | 46971.7 | 71.159 | 74.467 | +2.78% | +0.03% | 0.65x | 0.0 | 2026-12-19T04:42:02.748938+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | SUI/USD | 0.6095 | 68.746 | 76.581 | +3.20% | +0.13% | 0.15x | 1.6 | 2026-12-19T04:42:02.748938+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | ETH/USD | 1557.23 | 67.085 | 74.670 | +2.81% | +0.15% | 0.17x | 0.1 | 2026-12-19T04:42:02.748938+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XLM/USD | 0.120857 | 66.861 | 69.990 | +2.38% | -0.27% | 0.82x | 3.4 | 2026-12-19T04:42:02.748938+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 81.158 | 170.8735 | +0.39% | 1.68x |
| 2 | PUMP/USD | 80.822 | 0.00289 | -0.03% | 1.90x |
| 3 | NEAR/USD | 78.219 | 2.4376 | +0.06% | 1.04x |
| 4 | SOL/USD | 77.835 | 59.71 | +0.05% | 1.59x |
| 5 | NIGHT/USD | 77.476 | 0.03764 | -0.37% | 0.79x |
| 6 | WLD/USD | 76.706 | 0.2557 | -0.04% | 1.09x |
| 7 | SUI/USD | 76.581 | 0.6095 | +0.13% | 0.15x |
| 8 | XRP/USD | 75.845 | 0.79305 | +0.18% | 1.25x |
| 9 | ETH/USD | 74.670 | 1557.23 | +0.15% | 0.17x |
| 10 | XBT/USD | 74.467 | 46971.7 | +0.03% | 0.65x |
| 11 | XMR/USD | 70.661 | 368.34 | +0.44% | 1.95x |
| 12 | XLM/USD | 69.990 | 0.120857 | -0.27% | 0.82x |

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

- Persisted scans: 4648; predictions: 45640; observations: 2808835.
- Matured sampled outcomes across 1/6/24/48h: 135250; gap abstentions: 43413. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50444019452 · **Generation:** 4648 · **Legacy run:** 50444019452
**Main quote time:** 2026-12-19T04:42:10.461320+00:00 · **Legacy report time:** 2026-12-19T04:42:41.797384+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 170.8735 | 89.95 | +0.39% | 1.68x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PUMP/USD | 0.00289 | 89.62 | -0.03% | 1.90x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 3 | SOL/USD ⭐ | 59.71 | 84.02 | +0.05% | 1.59x | STRONG 87/100 | HIGH 55/100 | Watch |
| 4 | XMR/USD | 368.34 | 82.34 | +0.44% | 1.95x | STRONG 86/100 | HIGH 55/100 | Consider small entry |
| 5 | XRP/USD ⭐ | 0.79305 | 79.24 | +0.18% | 1.25x | STRONG 75/100 | HIGH 55/100 | Watch |
| 6 | NEAR/USD ⭐ | 2.4376 | 78.88 | +0.06% | 1.04x | STRONG 74/100 | HIGH 62/100 | Watch |
| 7 | WLD/USD | 0.2557 | 77.44 | -0.04% | 1.09x | WEAK 44/100 | VERY_HIGH 74/100 | Watch |
| 8 | NIGHT/USD | 0.03764 | 73.51 | -0.37% | 0.79x | WEAK 37/100 | VERY_HIGH 74/100 | Watch |
| 9 | XBT/USD | 46971.7 | 71.16 | +0.03% | 0.65x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 10 | SUI/USD | 0.6095 | 68.75 | +0.13% | 0.15x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 11 | ETH/USD | 1557.23 | 67.09 | +0.15% | 0.17x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 12 | XLM/USD | 0.120857 | 66.86 | -0.27% | 0.82x | WEAK 38/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD ⭐ | 59.7 | 92.98 | +0.05% | 1.59x | 41697 | STRONG 91/100 | HIGH 55/100 | Watch |
| 2 | XRP/USD ⭐ | 0.79302 | 89.08 | +0.18% | 1.25x | 44569 | STRONG 80/100 | HIGH 55/100 | Watch |
| 3 | TAO/USD ⭐ | 171.1275 | 88.90 | +0.39% | 1.68x | 9706 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 4 | INJ/USD | 5.071 | 88.11 | +0.12% | 5.31x | 4348 | STRONG 89/100 | HIGH 55/100 | Watch |
| 5 | NEAR/USD ⭐ | 2.4376 | 87.56 | +0.06% | 1.04x | 14843 | STRONG 79/100 | HIGH 62/100 | Watch |

**Same-run overlap:** TAO/USD, SOL/USD, XRP/USD, NEAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
