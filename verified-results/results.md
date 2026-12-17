# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-17T08:50:51.914590+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50013115850
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 8889bff3afde344e9f5a12378ef45ca13d196e72 (atomic ledger/results publication)
**Ledger generation:** 4476 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 158.1913 | 96.954 | 82.755 | +4.61% | -0.16% | 3.50x | 7.5 | 2026-12-17T08:50:46.151208+00:00 | Not calibrated | STRONG 78/100 | HIGH 61/100 | Watch | WATCH |
| 2 | SUI/USD | 0.5504 | 95.889 | 85.312 | +4.46% | -0.11% | 2.11x | 1.8 | 2026-12-17T08:50:46.151208+00:00 | Not calibrated | STRONG 78/100 | HIGH 61/100 | Watch | WATCH |
| 3 | LINK/USD | 7.412 | 95.026 | 99.993 | +6.56% | +0.17% | 0.42x | 0.0 | 2026-12-17T08:50:46.151208+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | FARTCOIN/USD | 0.06757 | 88.025 | 79.615 | +7.51% | -0.50% | 2.09x | 13.3 | 2026-12-17T08:50:46.151208+00:00 | Not calibrated | MODERATE 69/100 | HIGH 67/100 | Watch | WATCH |
| 5 | PEPE/USD | 3.777e-06 | 86.057 | 77.633 | +3.96% | +0.67% | 1.51x | 5.3 | 2026-12-17T08:50:46.151208+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | XLM/USD | 0.117145 | 82.411 | 77.471 | +3.28% | -0.04% | 1.52x | 1.0 | 2026-12-17T08:50:46.151208+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 7 | SOL/USD | 56.31 | 80.637 | 81.146 | +3.99% | +0.16% | 0.87x | 3.6 | 2026-12-17T08:50:46.151208+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 8 | ETH/USD | 1405.52 | 80.408 | 79.027 | +3.44% | +0.03% | 1.12x | 0.1 | 2026-12-17T08:50:46.151208+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 9 | XRP/USD | 0.75633 | 77.661 | 77.149 | +3.22% | +0.26% | 0.92x | 0.8 | 2026-12-17T08:50:46.151208+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 10 | ADA/USD | 0.125255 | 77.474 | 80.876 | +3.99% | +0.30% | 0.51x | 4.1 | 2026-12-17T08:50:46.151208+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XBT/USD | 45096.8 | 72.964 | 72.750 | +2.54% | +0.07% | 0.98x | 0.0 | 2026-12-17T08:50:46.151208+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 12 | DOT/USD | 0.5583 | 72.871 | 72.883 | +4.61% | +0.34% | 0.83x | 1.8 | 2026-12-17T08:50:46.151208+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LINK/USD | 99.993 | 7.412 | +0.17% | 0.42x |
| 2 | SUI/USD | 85.312 | 0.5504 | -0.11% | 2.11x |
| 3 | TAO/USD | 82.755 | 158.1913 | -0.16% | 3.50x |
| 4 | SOL/USD | 81.146 | 56.31 | +0.16% | 0.87x |
| 5 | ADA/USD | 80.876 | 0.125255 | +0.30% | 0.51x |
| 6 | FARTCOIN/USD | 79.615 | 0.06757 | -0.50% | 2.09x |
| 7 | ETH/USD | 79.027 | 1405.52 | +0.03% | 1.12x |
| 8 | PEPE/USD | 77.633 | 3.777e-06 | +0.67% | 1.51x |
| 9 | XLM/USD | 77.471 | 0.117145 | -0.04% | 1.52x |
| 10 | XRP/USD | 77.149 | 0.75633 | +0.26% | 0.92x |
| 11 | DOT/USD | 72.883 | 0.5583 | +0.34% | 0.83x |
| 12 | XBT/USD | 72.750 | 45096.8 | +0.07% | 0.98x |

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

- Persisted scans: 4476; predictions: 43584; observations: 2705730.
- Matured sampled outcomes across 1/6/24/48h: 128499; gap abstentions: 40983. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 983 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50013115850 · **Generation:** 4476 · **Legacy run:** 50013115850
**Main quote time:** 2026-12-17T08:50:51.914590+00:00 · **Legacy report time:** 2026-12-17T08:51:19.081347+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 158.1913 | 96.95 | -0.16% | 3.50x | STRONG 78/100 | HIGH 61/100 | Watch |
| 2 | SUI/USD | 0.5504 | 95.89 | -0.11% | 2.11x | STRONG 78/100 | HIGH 61/100 | Watch |
| 3 | LINK/USD | 7.412 | 95.03 | +0.17% | 0.42x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 4 | FARTCOIN/USD | 0.06757 | 88.02 | -0.50% | 2.09x | MODERATE 69/100 | HIGH 67/100 | Watch |
| 5 | PEPE/USD ⭐ | 3.777e-06 | 86.06 | +0.67% | 1.51x | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 6 | XLM/USD | 0.117145 | 82.41 | -0.04% | 1.52x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 7 | SOL/USD | 56.31 | 80.64 | +0.16% | 0.87x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 8 | ETH/USD | 1405.52 | 80.41 | +0.03% | 1.12x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 9 | XRP/USD | 0.75633 | 77.66 | +0.26% | 0.92x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 10 | ADA/USD | 0.125255 | 77.47 | +0.30% | 0.51x | MODERATE 69/100 | VERY_HIGH 70/100 | Watch |
| 11 | XBT/USD | 45096.8 | 72.96 | +0.07% | 0.98x | MODERATE 56/100 | HIGH 62/100 | Watch |
| 12 | DOT/USD | 0.5583 | 72.87 | +0.34% | 0.83x | MODERATE 66/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 3.776e-06 | 91.20 | +0.67% | 1.51x | 7187 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** PEPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
