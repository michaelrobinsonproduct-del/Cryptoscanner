# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T00:22:27.597642+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50416530808
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9aaad395950b6de3742bae7160071a455d7c5bc9 (atomic ledger/results publication)
**Ledger generation:** 4631 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | AAVE/USD | 99 | 78.839 | 55.046 | +2.78% | +1.76% | 21.17x | 9.1 | 2026-12-19T00:22:20.676114+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | SUI/USD | 0.5936 | 74.150 | 57.713 | +0.51% | +0.29% | 4.74x | 1.7 | 2026-12-19T00:22:20.676114+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ETH/USD | 1520.11 | 73.601 | 57.514 | +0.36% | +0.22% | 3.21x | 0.1 | 2026-12-19T00:22:20.676114+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | LINK/USD | 7.87502 | 73.476 | 56.991 | +0.51% | +0.30% | 3.54x | 3.2 | 2026-12-19T00:22:20.676114+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | VVV/USD | 28.369 | 72.624 | 56.192 | +0.65% | +0.29% | 4.56x | 6.7 | 2026-12-19T00:22:20.676114+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | ADA/USD | 0.132275 | 71.854 | 52.978 | +0.90% | +0.78% | 3.65x | 5.2 | 2026-12-19T00:22:20.676114+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | ALGO/USD | 0.10496 | 71.299 | 54.338 | +0.38% | +0.39% | 5.31x | 6.7 | 2026-12-19T00:22:20.676114+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | XMR/USD | 359.29 | 61.355 | 53.544 | +0.37% | +0.46% | 1.55x | 8.1 | 2026-12-19T00:22:20.676114+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 9 | SOL/USD | 58.02 | 60.174 | 58.142 | +0.57% | +0.16% | 1.13x | 1.7 | 2026-12-19T00:22:20.676114+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 10 | XRP/USD | 0.77272 | 57.829 | 57.362 | +0.35% | +0.14% | 0.98x | 0.1 | 2026-12-19T00:22:20.676114+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |
| 11 | UNI/USD | 4.3888 | 57.803 | 45.646 | +0.90% | +0.43% | 2.00x | 4.1 | 2026-12-19T00:22:20.676114+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 12 | AVAX/USD | 6.068 | 56.239 | 40.083 | +0.26% | +0.23% | 8.55x | 1.6 | 2026-12-19T00:22:20.676114+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SOL/USD | 58.142 | 58.02 | +0.16% | 1.13x |
| 2 | SUI/USD | 57.713 | 0.5936 | +0.29% | 4.74x |
| 3 | ETH/USD | 57.514 | 1520.11 | +0.22% | 3.21x |
| 4 | XRP/USD | 57.362 | 0.77272 | +0.14% | 0.98x |
| 5 | LINK/USD | 56.991 | 7.87502 | +0.30% | 3.54x |
| 6 | VVV/USD | 56.192 | 28.369 | +0.29% | 4.56x |
| 7 | AAVE/USD | 55.046 | 99 | +1.76% | 21.17x |
| 8 | ALGO/USD | 54.338 | 0.10496 | +0.39% | 5.31x |
| 9 | XMR/USD | 53.544 | 359.29 | +0.46% | 1.55x |
| 10 | ADA/USD | 52.978 | 0.132275 | +0.78% | 3.65x |
| 11 | UNI/USD | 45.646 | 4.3888 | +0.43% | 2.00x |
| 12 | AVAX/USD | 40.083 | 6.068 | +0.23% | 8.55x |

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

- Persisted scans: 4631; predictions: 45436; observations: 2798601.
- Matured sampled outcomes across 1/6/24/48h: 134986; gap abstentions: 42871. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50416530808 · **Generation:** 4631 · **Legacy run:** 50416530808
**Main quote time:** 2026-12-19T00:22:27.597642+00:00 · **Legacy report time:** 2026-12-19T00:23:05.953618+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | AAVE/USD ⭐ | 99 | 78.84 | +1.76% | 21.17x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SUI/USD ⭐ | 0.5936 | 74.15 | +0.29% | 4.74x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ETH/USD ⭐ | 1520.11 | 73.60 | +0.22% | 3.21x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | LINK/USD ⭐ | 7.87502 | 73.48 | +0.30% | 3.54x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | VVV/USD ⭐ | 28.369 | 72.62 | +0.29% | 4.56x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | ADA/USD ⭐ | 0.132275 | 71.85 | +0.78% | 3.65x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | ALGO/USD | 0.10496 | 71.30 | +0.39% | 5.31x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 8 | XMR/USD ⭐ | 359.29 | 61.35 | +0.46% | 1.55x | STRONG 86/100 | HIGH 55/100 | Consider small entry |
| 9 | SOL/USD ⭐ | 58.02 | 60.17 | +0.16% | 1.13x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 10 | XRP/USD | 0.77272 | 57.83 | +0.14% | 0.98x | MODERATE 49/100 | HIGH 62/100 | Watch |
| 11 | UNI/USD | 4.3888 | 57.80 | +0.43% | 2.00x | STRONG 74/100 | HIGH 55/100 | Watch |
| 12 | AVAX/USD | 6.068 | 56.24 | +0.23% | 8.55x | STRONG 83/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | AAVE/USD ⭐ | 99.12 | 76.22 | +1.76% | 21.17x | 4167 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ETH/USD ⭐ | 1521 | 62.83 | +0.22% | 3.21x | 52974 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 3 | ZEC/USD | 675.75 | 62.25 | +0.33% | 4.98x | 24028 | STRONG 86/100 | HIGH 55/100 | Watch |
| 4 | SUI/USD ⭐ | 0.5937 | 60.42 | +0.29% | 4.74x | 6099 | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 5 | ADA/USD ⭐ | 0.132268 | 59.18 | +0.78% | 3.65x | 7917 | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 6 | SOL/USD ⭐ | 58.07 | 57.43 | +0.16% | 1.13x | 38411 | MODERATE 64/100 | HIGH 62/100 | Watch |
| 7 | USELESS/USD | 0.09349 | 56.97 | +1.58% | 3.17x | 2747 | STRONG 73/100 | HIGH 67/100 | Watch |
| 8 | LINK/USD ⭐ | 7.87502 | 56.52 | +0.30% | 3.54x | 6648 | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 9 | VVV/USD ⭐ | 28.369 | 53.65 | +0.29% | 4.56x | 11506 | STRONG 87/100 | HIGH 61/100 | Consider small entry |
| 10 | XMR/USD ⭐ | 359.33 | 50.68 | +0.46% | 1.55x | 10760 | STRONG 80/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** AAVE/USD, SUI/USD, ETH/USD, LINK/USD, VVV/USD, ADA/USD, XMR/USD, SOL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
