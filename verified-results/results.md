# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T08:39:35.923479+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51546705279
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 309dd33ce3401dbd547db9b864c0f984996cf0f9 (atomic ledger/results publication)
**Ledger generation:** 5255 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ENA/USD | 0.132 | 96.508 | 70.215 | +4.76% | +2.26% | 4.73x | 15.2 | 2026-12-24T08:39:28.009325+00:00 | Not calibrated | STRONG 98/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | ZEC/USD | 730.73 | 90.813 | 71.154 | +2.67% | +0.93% | 4.67x | 5.1 | 2026-12-24T08:39:28.009325+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | HYPE/USD | 69.63 | 88.522 | 69.693 | +2.20% | +0.77% | 2.72x | 1.4 | 2026-12-24T08:39:28.009325+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | NEAR/USD | 2.2639 | 85.817 | 67.278 | +2.29% | +0.71% | 5.13x | 7.5 | 2026-12-24T08:39:28.009325+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | XDG/USD | 0.0504948 | 82.877 | 65.641 | +1.52% | +0.45% | 3.77x | 0.0 | 2026-12-24T08:39:28.009325+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | ETH/USD | 1566.81 | 80.595 | 73.638 | +2.77% | +0.39% | 1.50x | 1.5 | 2026-12-24T08:39:28.009325+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 7 | SUI/USD | 0.5815 | 75.171 | 58.097 | +1.47% | +0.41% | 7.01x | 3.4 | 2026-12-24T08:39:28.009325+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | SOL/USD | 60.29 | 74.898 | 67.541 | +1.91% | +0.55% | 1.46x | 1.7 | 2026-12-24T08:39:28.009325+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 9 | VVV/USD | 33.663 | 73.812 | 74.509 | +3.90% | +0.61% | 0.63x | 13.1 | 2026-12-24T08:39:28.009325+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | XBT/USD | 48102.5 | 72.362 | 71.340 | +2.34% | +0.46% | 0.87x | 0.0 | 2026-12-24T08:39:28.009325+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 11 | NIGHT/USD | 0.03788 | 71.585 | 69.012 | +3.95% | +0.48% | 1.02x | 2.6 | 2026-12-24T08:39:28.009325+00:00 | Not calibrated | STRONG 71/100 | HIGH 62/100 | Watch | WATCH |
| 12 | XRP/USD | 0.79164 | 70.460 | 70.641 | +2.24% | -0.10% | 1.03x | 0.1 | 2026-12-24T08:39:28.009325+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 74.509 | 33.663 | +0.61% | 0.63x |
| 2 | ETH/USD | 73.638 | 1566.81 | +0.39% | 1.50x |
| 3 | XBT/USD | 71.340 | 48102.5 | +0.46% | 0.87x |
| 4 | ZEC/USD | 71.154 | 730.73 | +0.93% | 4.67x |
| 5 | XRP/USD | 70.641 | 0.79164 | -0.10% | 1.03x |
| 6 | ENA/USD | 70.215 | 0.132 | +2.26% | 4.73x |
| 7 | HYPE/USD | 69.693 | 69.63 | +0.77% | 2.72x |
| 8 | NIGHT/USD | 69.012 | 0.03788 | +0.48% | 1.02x |
| 9 | SOL/USD | 67.541 | 60.29 | +0.55% | 1.46x |
| 10 | NEAR/USD | 67.278 | 2.2639 | +0.71% | 5.13x |
| 11 | XDG/USD | 65.641 | 0.0504948 | +0.45% | 3.77x |
| 12 | SUI/USD | 58.097 | 0.5815 | +0.41% | 7.01x |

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

- Persisted scans: 5255; predictions: 50802; observations: 3173578.
- Matured sampled outcomes across 1/6/24/48h: 150026; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1091 (sampled only; not a success-rate estimate).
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

**Writer:** 51546705279 · **Generation:** 5255 · **Legacy run:** 51546705279
**Main quote time:** 2026-12-24T08:39:35.923479+00:00 · **Legacy report time:** 2026-12-24T08:40:15.259003+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD ⭐ | 0.132 | 96.51 | +2.26% | 4.73x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | ZEC/USD | 730.73 | 90.81 | +0.93% | 4.67x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | HYPE/USD ⭐ | 69.63 | 88.52 | +0.77% | 2.72x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | NEAR/USD | 2.2639 | 85.82 | +0.71% | 5.13x | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 5 | XDG/USD | 0.0504948 | 82.88 | +0.45% | 3.77x | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 6 | ETH/USD ⭐ | 1566.81 | 80.60 | +0.39% | 1.50x | STRONG 95/100 | HIGH 55/100 | Watch |
| 7 | SUI/USD | 0.5815 | 75.17 | +0.41% | 7.01x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 8 | SOL/USD | 60.29 | 74.90 | +0.55% | 1.46x | STRONG 82/100 | HIGH 55/100 | Watch |
| 9 | VVV/USD | 33.663 | 73.81 | +0.61% | 0.63x | MODERATE 62/100 | VERY_HIGH 76/100 | Watch |
| 10 | XBT/USD | 48102.5 | 72.36 | +0.46% | 0.87x | MODERATE 66/100 | HIGH 62/100 | Watch |
| 11 | NIGHT/USD | 0.03788 | 71.58 | +0.48% | 1.02x | STRONG 71/100 | HIGH 62/100 | Watch |
| 12 | XRP/USD | 0.79164 | 70.46 | -0.10% | 1.03x | MODERATE 45/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD ⭐ | 0.1321 | 84.98 | +2.01% | 1.07x | 4980 | STRONG 87/100 | HIGH 62/100 | Watch |
| 2 | HYPE/USD ⭐ | 69.62 | 84.15 | +0.26% | 13.73x | 11868 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ETH/USD ⭐ | 1566.3 | 83.40 | +0.32% | 1.16x | 44854 | STRONG 87/100 | HIGH 62/100 | Watch |
| 4 | CC/USD | 0.08248 | 83.10 | +0.30% | 1.25x | 5750 | STRONG 77/100 | HIGH 60/100 | Watch |
| 5 | UNI/USD | 4.5388 | 83.04 | +0.76% | 1.10x | 3719 | STRONG 77/100 | HIGH 62/100 | Watch |
| 6 | INJ/USD | 5.236 | 73.50 | +0.75% | 1.01x | 2530 | STRONG 72/100 | HIGH 67/100 | Watch |

**Same-run overlap:** ENA/USD, HYPE/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
