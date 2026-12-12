# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T12:41:10.348408+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48974805006
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7524b6b7834c33396701fcbc482abf66dd9a0c79 (atomic ledger/results publication)
**Ledger generation:** 3900 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | FLR/USD | 0.004187 | 74.444 | 56.558 | +4.34% | +0.58% | 3.85x | 9.6 | 2026-12-12T12:41:01.379485+00:00 | Not calibrated | STRONG 92/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | ETH/USD | 1461.13 | 74.366 | 60.923 | +0.85% | -0.31% | 5.64x | 0.1 | 2026-12-12T12:41:01.379485+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XRP/USD | 0.78043 | 73.822 | 60.477 | +0.82% | -0.33% | 2.66x | 0.5 | 2026-12-12T12:41:01.379485+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ZEC/USD | 738.75 | 73.793 | 72.908 | +3.04% | -1.11% | 1.65x | 6.8 | 2026-12-12T12:41:01.379485+00:00 | Not calibrated | MODERATE 57/100 | HIGH 65/100 | Watch | WATCH |
| 5 | SOL/USD | 57.79 | 71.329 | 60.244 | +0.87% | -0.52% | 2.37x | 1.7 | 2026-12-12T12:41:01.379485+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 6 | HYPE/USD | 60.01 | 70.676 | 55.676 | +0.33% | +0.00% | 11.29x | 3.3 | 2026-12-12T12:41:01.379485+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 7 | XBT/USD | 47587.9 | 70.143 | 64.762 | +1.40% | -0.22% | 1.65x | 0.0 | 2026-12-12T12:41:01.379485+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 8 | ENA/USD | 0.0982 | 68.737 | 54.245 | +1.97% | -0.10% | 2.86x | 10.2 | 2026-12-12T12:41:01.379485+00:00 | Not calibrated | MODERATE 59/100 | HIGH 67/100 | Watch | WATCH |
| 9 | AVAX/USD | 5.796 | 68.604 | 53.259 | +2.04% | +0.07% | 3.94x | 3.5 | 2026-12-12T12:41:01.379485+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 10 | LTC/USD | 38.94 | 67.477 | 57.501 | +0.72% | +0.28% | 1.86x | 5.1 | 2026-12-12T12:41:01.379485+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 11 | SUI/USD | 0.5817 | 65.224 | 51.680 | +0.78% | -0.29% | 5.14x | 1.7 | 2026-12-12T12:41:01.379485+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 12 | XDG/USD | 0.0475651 | 56.605 | 42.667 | +0.60% | -0.21% | 3.33x | 1.0 | 2026-12-12T12:41:01.379485+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 72.908 | 738.75 | -1.11% | 1.65x |
| 2 | XBT/USD | 64.762 | 47587.9 | -0.22% | 1.65x |
| 3 | ETH/USD | 60.923 | 1461.13 | -0.31% | 5.64x |
| 4 | XRP/USD | 60.477 | 0.78043 | -0.33% | 2.66x |
| 5 | SOL/USD | 60.244 | 57.79 | -0.52% | 2.37x |
| 6 | LTC/USD | 57.501 | 38.94 | +0.28% | 1.86x |
| 7 | FLR/USD | 56.558 | 0.004187 | +0.58% | 3.85x |
| 8 | HYPE/USD | 55.676 | 60.01 | +0.00% | 11.29x |
| 9 | ENA/USD | 54.245 | 0.0982 | -0.10% | 2.86x |
| 10 | AVAX/USD | 53.259 | 5.796 | +0.07% | 3.94x |
| 11 | SUI/USD | 51.680 | 0.5817 | -0.29% | 5.14x |
| 12 | XDG/USD | 42.667 | 0.0475651 | -0.21% | 3.33x |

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

- Persisted scans: 3900; predictions: 37037; observations: 2360185.
- Matured sampled outcomes across 1/6/24/48h: 107260; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 815 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48974805006 · **Generation:** 3900 · **Legacy run:** 48974805006
**Main quote time:** 2026-12-12T12:41:10.348408+00:00 · **Legacy report time:** 2026-12-12T12:42:01.255375+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | FLR/USD ⭐ | 0.004187 | 74.44 | +0.58% | 3.85x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | ETH/USD | 1461.13 | 74.37 | -0.31% | 5.64x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 3 | XRP/USD | 0.78043 | 73.82 | -0.33% | 2.66x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 4 | ZEC/USD | 738.75 | 73.79 | -1.11% | 1.65x | MODERATE 57/100 | HIGH 65/100 | Watch |
| 5 | SOL/USD | 57.79 | 71.33 | -0.52% | 2.37x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 6 | HYPE/USD | 60.01 | 70.68 | +0.00% | 11.29x | STRONG 80/100 | HIGH 55/100 | Watch |
| 7 | XBT/USD | 47587.9 | 70.14 | -0.22% | 1.65x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 8 | ENA/USD | 0.0982 | 68.74 | -0.10% | 2.86x | MODERATE 59/100 | HIGH 67/100 | Watch |
| 9 | AVAX/USD ⭐ | 5.796 | 68.60 | +0.07% | 3.94x | STRONG 89/100 | HIGH 55/100 | Watch |
| 10 | LTC/USD ⭐ | 38.94 | 67.48 | +0.28% | 1.86x | STRONG 89/100 | HIGH 55/100 | Consider small entry |
| 11 | SUI/USD | 0.5817 | 65.22 | -0.29% | 5.14x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 12 | XDG/USD | 0.0475651 | 56.61 | -0.21% | 3.33x | MODERATE 58/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FLR/USD ⭐ | 0.004192 | 70.46 | +0.58% | 3.85x | 1457 | STRONG 95/100 | VERY_HIGH 73/100 | Watch |
| 2 | AVAX/USD ⭐ | 5.797 | 69.44 | +0.07% | 3.94x | 4322 | STRONG 90/100 | HIGH 55/100 | Watch |
| 3 | LTC/USD ⭐ | 38.91 | 58.89 | +0.28% | 1.86x | 21564 | STRONG 84/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** FLR/USD, AVAX/USD, LTC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
