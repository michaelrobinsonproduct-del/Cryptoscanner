# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-17T14:51:19.260635+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50079331367
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ab22e35424bd72f1a0fa8fa85e7a0e41cdb8b106 (atomic ledger/results publication)
**Ledger generation:** 4501 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 595; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1447.4 | 110.868 | 97.892 | +6.52% | +0.35% | 2.12x | 4.2 | 2026-12-17T14:51:10.301848+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XLM/USD | 0.119905 | 107.257 | 90.956 | +5.72% | +0.26% | 7.02x | 5.5 | 2026-12-17T14:51:10.301848+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | DOT/USD | 0.5748 | 103.212 | 83.985 | +7.70% | +0.85% | 3.86x | 7.0 | 2026-12-17T14:51:10.301848+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | PEPE/USD | 3.813e-06 | 102.552 | 86.633 | +4.95% | +0.18% | 2.53x | 5.2 | 2026-12-17T14:51:10.301848+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 5 | NIGHT/USD | 0.03418 | 100.987 | 86.572 | +5.14% | -0.12% | 7.02x | 2.9 | 2026-12-17T14:51:10.301848+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 6 | LINK/USD | 7.49999 | 100.075 | 95.480 | +7.82% | +0.27% | 1.32x | 9.0 | 2026-12-17T14:51:10.301848+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 7 | SOL/USD | 56.81 | 99.343 | 88.505 | +4.91% | +0.27% | 1.95x | 1.8 | 2026-12-17T14:51:10.301848+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | HYPE/USD | 65.84 | 99.196 | 78.818 | +3.62% | +1.08% | 7.69x | 3.0 | 2026-12-17T14:51:10.301848+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | ENA/USD | 0.1143 | 91.613 | 92.644 | +11.73% | -0.26% | 1.03x | 8.8 | 2026-12-17T14:51:10.301848+00:00 | Not calibrated | MODERATE 56/100 | HIGH 68/100 | Watch | WATCH |
| 10 | SUI/USD | 0.559 | 90.563 | 95.857 | +6.09% | +0.34% | 0.30x | 3.6 | 2026-12-17T14:51:10.301848+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | TAO/USD | 159.6638 | 90.369 | 91.545 | +5.59% | +0.07% | 0.85x | 5.1 | 2026-12-17T14:51:10.301848+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 12 | ADA/USD | 0.127797 | 88.517 | 93.732 | +6.10% | +0.55% | 0.20x | 7.9 | 2026-12-17T14:51:10.301848+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 97.892 | 1447.4 | +0.35% | 2.12x |
| 2 | SUI/USD | 95.857 | 0.559 | +0.34% | 0.30x |
| 3 | LINK/USD | 95.480 | 7.49999 | +0.27% | 1.32x |
| 4 | ADA/USD | 93.732 | 0.127797 | +0.55% | 0.20x |
| 5 | ENA/USD | 92.644 | 0.1143 | -0.26% | 1.03x |
| 6 | TAO/USD | 91.545 | 159.6638 | +0.07% | 0.85x |
| 7 | XLM/USD | 90.956 | 0.119905 | +0.26% | 7.02x |
| 8 | SOL/USD | 88.505 | 56.81 | +0.27% | 1.95x |
| 9 | PEPE/USD | 86.633 | 3.813e-06 | +0.18% | 2.53x |
| 10 | NIGHT/USD | 86.572 | 0.03418 | -0.12% | 7.02x |
| 11 | DOT/USD | 83.985 | 0.5748 | +0.85% | 3.86x |
| 12 | HYPE/USD | 78.818 | 65.84 | +1.08% | 7.69x |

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

- Persisted scans: 4501; predictions: 43884; observations: 2720627.
- Matured sampled outcomes across 1/6/24/48h: 129819; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 984 (sampled only; not a success-rate estimate).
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

**Writer:** 50079331367 · **Generation:** 4501 · **Legacy run:** 50079331367
**Main quote time:** 2026-12-17T14:51:19.260635+00:00 · **Legacy report time:** 2026-12-17T14:51:59.493461+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1447.4 | 110.87 | +0.35% | 2.12x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XLM/USD ⭐ | 0.119905 | 107.26 | +0.26% | 7.02x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | DOT/USD ⭐ | 0.5748 | 103.21 | +0.85% | 3.86x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | PEPE/USD ⭐ | 3.813e-06 | 102.55 | +0.18% | 2.53x | STRONG 100/100 | HIGH 55/100 | Watch |
| 5 | NIGHT/USD | 0.03418 | 100.99 | -0.12% | 7.02x | STRONG 80/100 | HIGH 61/100 | Watch |
| 6 | LINK/USD ⭐ | 7.49999 | 100.08 | +0.27% | 1.32x | STRONG 100/100 | HIGH 55/100 | Watch |
| 7 | SOL/USD ⭐ | 56.81 | 99.34 | +0.27% | 1.95x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | HYPE/USD ⭐ | 65.84 | 99.20 | +1.08% | 7.69x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 9 | ENA/USD | 0.1143 | 91.61 | -0.26% | 1.03x | MODERATE 56/100 | HIGH 68/100 | Watch |
| 10 | SUI/USD | 0.559 | 90.56 | +0.34% | 0.30x | STRONG 75/100 | VERY_HIGH 70/100 | Watch |
| 11 | TAO/USD | 159.6638 | 90.37 | +0.07% | 0.85x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 12 | ADA/USD | 0.127797 | 88.52 | +0.55% | 0.20x | STRONG 74/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 65.87 | 100.00 | +1.08% | 7.69x | 14888 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XLM/USD ⭐ | 0.12 | 100.00 | +0.26% | 7.02x | 8973 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | DOT/USD ⭐ | 0.5737 | 99.52 | +0.85% | 3.86x | 12762 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | SOL/USD ⭐ | 56.87 | 97.56 | +0.27% | 1.95x | 30733 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | XBT/USD | 45519 | 97.23 | +0.28% | 1.62x | 191143 | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 6 | PEPE/USD ⭐ | 3.823e-06 | 95.98 | +0.18% | 2.53x | 7554 | STRONG 100/100 | HIGH 55/100 | Watch |
| 7 | ETH/USD ⭐ | 1451.05 | 93.40 | +0.35% | 2.12x | 52687 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | LINK/USD ⭐ | 7.5 | 89.37 | +0.27% | 1.32x | 8856 | STRONG 100/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ETH/USD, XLM/USD, DOT/USD, PEPE/USD, LINK/USD, SOL/USD, HYPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
