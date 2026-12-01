# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T04:26:31.062529+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46575515753
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** ab31a9448b89b97a283ab7f7264438d6ac62d5a5 (atomic ledger/results publication)
**Ledger generation:** 2538 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 26.134 | 104.447 | 96.553 | +7.22% | -1.42% | 3.12x | 6.9 | 2026-12-01T04:26:23.168988+00:00 | Not calibrated | STRONG 80/100 | HIGH 65/100 | Do nothing | WATCH |
| 2 | NEAR/USD | 3.2822 | 93.692 | 85.302 | +4.61% | -1.32% | 4.02x | 4.0 | 2026-12-01T04:26:23.168988+00:00 | Not calibrated | STRONG 77/100 | HIGH 65/100 | Do nothing | WATCH |
| 3 | SENT/USD | 0.02663 | 90.674 | 72.198 | +6.58% | +0.70% | 3.61x | 7.1 | 2026-12-01T04:26:23.168988+00:00 | Not calibrated | STRONG 100/100 | HIGH 67/100 | Consider small entry | WATCH |
| 4 | PUMP/USD | 0.002967 | 87.099 | 84.088 | +5.85% | -1.00% | 1.80x | 13.5 | 2026-12-01T04:26:23.168988+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 71/100 | Watch | WATCH |
| 5 | ICNT/USD | 0.3196 | 83.055 | 72.388 | +8.97% | +0.56% | 1.79x | 12.5 | 2026-12-01T04:26:23.168988+00:00 | Not calibrated | STRONG 82/100 | HIGH 66/100 | Consider small entry | WATCH |
| 6 | TRUMP/USD | 0.791 | 80.965 | 76.172 | +6.07% | -0.99% | 1.97x | 6.3 | 2026-12-01T04:26:23.168988+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 7 | PEPE/USD | 3.827e-06 | 76.729 | 84.687 | +6.31% | -0.08% | 0.24x | 7.8 | 2026-12-01T04:26:23.168988+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | USELESS/USD | 0.09095 | 75.564 | 67.290 | +8.95% | -1.22% | 2.44x | 29.8 | 2026-12-01T04:26:23.168988+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 9 | ETH/USD | 1695.39 | 73.145 | 68.398 | +1.92% | -0.43% | 1.69x | 0.1 | 2026-12-01T04:26:23.168988+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 10 | SOL/USD | 73.54 | 72.948 | 64.460 | +1.45% | -0.35% | 2.03x | 1.4 | 2026-12-01T04:26:23.168988+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 11 | NIGHT/USD | 0.05261 | 72.387 | 58.152 | +1.45% | -0.15% | 2.50x | 1.9 | 2026-12-01T04:26:23.168988+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 12 | XRP/USD | 0.95112 | 64.505 | 61.807 | +0.98% | -0.32% | 1.43x | 0.1 | 2026-12-01T04:26:23.168988+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 96.553 | 26.134 | -1.42% | 3.12x |
| 2 | NEAR/USD | 85.302 | 3.2822 | -1.32% | 4.02x |
| 3 | PEPE/USD | 84.687 | 3.827e-06 | -0.08% | 0.24x |
| 4 | PUMP/USD | 84.088 | 0.002967 | -1.00% | 1.80x |
| 5 | TRUMP/USD | 76.172 | 0.791 | -0.99% | 1.97x |
| 6 | ICNT/USD | 72.388 | 0.3196 | +0.56% | 1.79x |
| 7 | SENT/USD | 72.198 | 0.02663 | +0.70% | 3.61x |
| 8 | ETH/USD | 68.398 | 1695.39 | -0.43% | 1.69x |
| 9 | USELESS/USD | 67.290 | 0.09095 | -1.22% | 2.44x |
| 10 | SOL/USD | 64.460 | 73.54 | -0.35% | 2.03x |
| 11 | XRP/USD | 61.807 | 0.95112 | -0.32% | 1.43x |
| 12 | NIGHT/USD | 58.152 | 0.05261 | -0.15% | 2.50x |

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

- Persisted scans: 2538; predictions: 22652; observations: 1538125.
- Matured sampled outcomes across 1/6/24/48h: 59598; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 196 (sampled only; not a success-rate estimate).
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

**Writer:** 46575515753 · **Generation:** 2538 · **Legacy run:** 46575515753
**Main quote time:** 2026-12-01T04:26:31.062529+00:00 · **Legacy report time:** 2026-12-01T04:27:18.416880+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 26.134 | 104.45 | -1.42% | 3.12x | STRONG 80/100 | HIGH 65/100 | Do nothing |
| 2 | NEAR/USD | 3.2822 | 93.69 | -1.32% | 4.02x | STRONG 77/100 | HIGH 65/100 | Do nothing |
| 3 | SENT/USD ⭐ | 0.02663 | 90.67 | +0.70% | 3.61x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 4 | PUMP/USD | 0.002967 | 87.10 | -1.00% | 1.80x | MODERATE 59/100 | VERY_HIGH 71/100 | Watch |
| 5 | ICNT/USD ⭐ | 0.3196 | 83.05 | +0.56% | 1.79x | STRONG 92/100 | HIGH 66/100 | Consider small entry |
| 6 | TRUMP/USD | 0.791 | 80.97 | -0.99% | 1.97x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 7 | PEPE/USD | 3.827e-06 | 76.73 | -0.08% | 0.24x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 8 | USELESS/USD | 0.09095 | 75.56 | -1.22% | 2.44x | MODERATE 58/100 | VERY_HIGH 77/100 | Do nothing |
| 9 | ETH/USD | 1695.39 | 73.15 | -0.43% | 1.69x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 10 | SOL/USD | 73.54 | 72.95 | -0.35% | 2.03x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 11 | NIGHT/USD | 0.05261 | 72.39 | -0.15% | 2.50x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 12 | XRP/USD | 0.95112 | 64.50 | -0.32% | 1.43x | MODERATE 52/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SENT/USD ⭐ | 0.02663 | 80.54 | +0.70% | 3.61x | 3559 | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | ICNT/USD ⭐ | 0.3196 | 74.31 | +0.56% | 1.79x | 2315 | STRONG 82/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** SENT/USD, ICNT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
