# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T03:14:36.181719+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49707602432
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b2751145ec27c45b9033a1b5933cec64e982d569 (atomic ledger/results publication)
**Ledger generation:** 4329 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 597; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 149.9993 | 98.162 | 80.186 | +3.87% | +0.60% | 5.50x | 3.8 | 2026-12-16T03:14:27.446275+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | VVV/USD | 23.851 | 87.922 | 70.957 | +3.62% | +0.39% | 11.05x | 3.8 | 2026-12-16T03:14:27.446275+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ETH/USD | 1398.59 | 73.977 | 64.826 | +1.41% | -0.27% | 2.05x | 0.1 | 2026-12-16T03:14:27.446275+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 4 | HYPE/USD | 62.79 | 73.799 | 62.780 | +1.23% | +0.32% | 1.94x | 1.6 | 2026-12-16T03:14:27.446275+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | BNB/USD | 434.07 | 73.498 | 58.867 | +0.92% | -0.07% | 9.49x | 1.8 | 2026-12-16T03:14:27.446275+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XBT/USD | 44775.1 | 72.673 | 63.476 | +1.21% | -0.31% | 2.08x | 0.0 | 2026-12-16T03:14:27.446275+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 7 | LTC/USD | 42.13 | 71.953 | 78.825 | +3.74% | -0.78% | 0.70x | 4.8 | 2026-12-16T03:14:27.446275+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | XDG/USD | 0.0447577 | 70.368 | 55.370 | +1.53% | -0.00% | 2.64x | 0.4 | 2026-12-16T03:14:27.446275+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 9 | LINK/USD | 7.04405 | 64.964 | 64.409 | +1.75% | -0.24% | 1.17x | 3.0 | 2026-12-16T03:14:27.446275+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 10 | SOL/USD | 55.68 | 58.689 | 65.083 | +1.57% | -0.04% | 0.38x | 1.8 | 2026-12-16T03:14:27.446275+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | ZEC/USD | 626.53 | 55.964 | 63.178 | +1.54% | +0.03% | 0.26x | 5.3 | 2026-12-16T03:14:27.446275+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XLM/USD | 0.1175 | 55.742 | 54.072 | +0.77% | -0.27% | 1.30x | 2.0 | 2026-12-16T03:14:27.446275+00:00 | Not calibrated | WEAK 38/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 80.186 | 149.9993 | +0.60% | 5.50x |
| 2 | LTC/USD | 78.825 | 42.13 | -0.78% | 0.70x |
| 3 | VVV/USD | 70.957 | 23.851 | +0.39% | 11.05x |
| 4 | SOL/USD | 65.083 | 55.68 | -0.04% | 0.38x |
| 5 | ETH/USD | 64.826 | 1398.59 | -0.27% | 2.05x |
| 6 | LINK/USD | 64.409 | 7.04405 | -0.24% | 1.17x |
| 7 | XBT/USD | 63.476 | 44775.1 | -0.31% | 2.08x |
| 8 | ZEC/USD | 63.178 | 626.53 | +0.03% | 0.26x |
| 9 | HYPE/USD | 62.780 | 62.79 | +0.32% | 1.94x |
| 10 | BNB/USD | 58.867 | 434.07 | -0.07% | 9.49x |
| 11 | XDG/USD | 55.370 | 0.0447577 | -0.00% | 2.64x |
| 12 | XLM/USD | 54.072 | 0.1175 | -0.27% | 1.30x |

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

- Persisted scans: 4329; predictions: 41842; observations: 2617512.
- Matured sampled outcomes across 1/6/24/48h: 123371; gap abstentions: 38925. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49707602432 · **Generation:** 4329 · **Legacy run:** 49707602432
**Main quote time:** 2026-12-16T03:14:36.181719+00:00 · **Legacy report time:** 2026-12-16T03:15:03.923441+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 149.9993 | 98.16 | +0.60% | 5.50x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 23.851 | 87.92 | +0.39% | 11.05x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ETH/USD ⭐ | 1398.59 | 73.98 | -0.27% | 2.05x | STRONG 77/100 | HIGH 61/100 | Watch |
| 4 | HYPE/USD | 62.79 | 73.80 | +0.32% | 1.94x | STRONG 82/100 | HIGH 55/100 | Consider small entry |
| 5 | BNB/USD | 434.07 | 73.50 | -0.07% | 9.49x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 6 | XBT/USD | 44775.1 | 72.67 | -0.31% | 2.08x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 7 | LTC/USD | 42.13 | 71.95 | -0.78% | 0.70x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 8 | XDG/USD | 0.0447577 | 70.37 | -0.00% | 2.64x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 9 | LINK/USD ⭐ | 7.04405 | 64.96 | -0.24% | 1.17x | MODERATE 52/100 | HIGH 68/100 | Watch |
| 10 | SOL/USD | 55.68 | 58.69 | -0.04% | 0.38x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | ZEC/USD | 626.53 | 55.96 | +0.03% | 0.26x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 12 | XLM/USD | 0.1175 | 55.74 | -0.27% | 1.30x | WEAK 38/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 23.885 | 96.87 | +0.39% | 11.05x | 8934 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | TAO/USD ⭐ | 149.9993 | 95.79 | +0.60% | 5.50x | 7939 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | FARTCOIN/USD | 0.06148 | 87.41 | +1.04% | 7.02x | 3466 | STRONG 94/100 | HIGH 61/100 | Consider small entry |
| 4 | ZBCN/USD | 0.001496 | 82.92 | +3.24% | 1.79x | 6230 | STRONG 76/100 | VERY_HIGH 82/100 | Watch |
| 5 | DOT/USD | 0.5508 | 79.16 | +0.07% | 1.81x | 12328 | STRONG 75/100 | HIGH 60/100 | Watch |
| 6 | ETH/USD ⭐ | 1398.74 | 69.60 | +0.16% | 1.05x | 45433 | STRONG 70/100 | HIGH 62/100 | Watch |
| 7 | LINK/USD ⭐ | 7.04405 | 68.62 | +0.22% | 1.02x | 7424 | STRONG 79/100 | HIGH 62/100 | Watch |

**Same-run overlap:** TAO/USD, VVV/USD, ETH/USD, LINK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
