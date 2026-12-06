# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T06:25:45.628737+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47617340736
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** ac31999da0109a2119dae9866460d2a6f623fae6 (atomic ledger/results publication)
**Ledger generation:** 3207 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 258.96 | 98.761 | 81.140 | +4.62% | +0.52% | 2.76x | 12.4 | 2026-12-06T06:25:37.231151+00:00 | Not calibrated | STRONG 99/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | ETH/USD | 1390.33 | 95.134 | 87.340 | +4.70% | +0.05% | 1.76x | 1.2 | 2026-12-06T06:25:37.231151+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 3 | SOL/USD | 58.67 | 93.686 | 79.537 | +3.75% | -0.17% | 2.53x | 3.4 | 2026-12-06T06:25:37.231151+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Watch | WATCH |
| 4 | PEAQ/USD | 0.02036 | 83.686 | 73.486 | +7.90% | +1.24% | 1.40x | 4.9 | 2026-12-06T06:25:37.231151+00:00 | Not calibrated | STRONG 87/100 | HIGH 67/100 | Watch | WATCH |
| 5 | DRV/USD | 0.34609 | 78.207 | 64.230 | +5.01% | -0.20% | 12.58x | 15.3 | 2026-12-06T06:25:37.231151+00:00 | Not calibrated | MODERATE 64/100 | HIGH 67/100 | Watch | WATCH |
| 6 | XDG/USD | 0.0455629 | 77.889 | 71.769 | +2.41% | -0.01% | 1.62x | 0.2 | 2026-12-06T06:25:37.231151+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 7 | UNI/USD | 3.7901 | 75.490 | 61.754 | +1.21% | -0.25% | 4.95x | 3.4 | 2026-12-06T06:25:37.231151+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 8 | AVAX/USD | 5.419 | 74.067 | 58.975 | +1.35% | +0.02% | 7.47x | 3.7 | 2026-12-06T06:25:37.231151+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 9 | BNB/USD | 437.7 | 73.375 | 71.396 | +3.05% | -0.12% | 1.26x | 1.8 | 2026-12-06T06:25:37.231151+00:00 | Not calibrated | MODERATE 47/100 | HIGH 61/100 | Watch | WATCH |
| 10 | SUI/USD | 0.5635 | 73.211 | 57.233 | +0.45% | +0.20% | 4.86x | 1.8 | 2026-12-06T06:25:37.231151+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 11 | XRP/USD | 0.74061 | 72.832 | 57.947 | +0.48% | -0.02% | 4.02x | 0.8 | 2026-12-06T06:25:37.231151+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 12 | BCH/USD | 163.85 | 72.429 | 68.106 | +3.79% | +0.36% | 1.25x | 6.7 | 2026-12-06T06:25:37.231151+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 87.340 | 1390.33 | +0.05% | 1.76x |
| 2 | XMR/USD | 81.140 | 258.96 | +0.52% | 2.76x |
| 3 | SOL/USD | 79.537 | 58.67 | -0.17% | 2.53x |
| 4 | PEAQ/USD | 73.486 | 0.02036 | +1.24% | 1.40x |
| 5 | XDG/USD | 71.769 | 0.0455629 | -0.01% | 1.62x |
| 6 | BNB/USD | 71.396 | 437.7 | -0.12% | 1.26x |
| 7 | BCH/USD | 68.106 | 163.85 | +0.36% | 1.25x |
| 8 | DRV/USD | 64.230 | 0.34609 | -0.20% | 12.58x |
| 9 | UNI/USD | 61.754 | 3.7901 | -0.25% | 4.95x |
| 10 | AVAX/USD | 58.975 | 5.419 | +0.02% | 7.47x |
| 11 | XRP/USD | 57.947 | 0.74061 | -0.02% | 4.02x |
| 12 | SUI/USD | 57.233 | 0.5635 | +0.20% | 4.86x |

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

- Persisted scans: 3207; predictions: 29445; observations: 1944995.
- Matured sampled outcomes across 1/6/24/48h: 82474; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 491 (sampled only; not a success-rate estimate).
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

**Writer:** 47617340736 · **Generation:** 3207 · **Legacy run:** 47617340736
**Main quote time:** 2026-12-06T06:25:45.628737+00:00 · **Legacy report time:** 2026-12-06T06:26:15.206760+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 258.96 | 98.76 | +0.52% | 2.76x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | ETH/USD | 1390.33 | 95.13 | +0.05% | 1.76x | STRONG 83/100 | HIGH 55/100 | Watch |
| 3 | SOL/USD | 58.67 | 93.69 | -0.17% | 2.53x | STRONG 77/100 | HIGH 61/100 | Watch |
| 4 | PEAQ/USD ⭐ | 0.02036 | 83.69 | +1.24% | 1.40x | STRONG 97/100 | HIGH 67/100 | Watch |
| 5 | DRV/USD | 0.34609 | 78.21 | -0.20% | 12.58x | MODERATE 64/100 | HIGH 67/100 | Watch |
| 6 | XDG/USD | 0.0455629 | 77.89 | -0.01% | 1.62x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 7 | UNI/USD | 3.7901 | 75.49 | -0.25% | 4.95x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 8 | AVAX/USD | 5.419 | 74.07 | +0.02% | 7.47x | STRONG 82/100 | HIGH 55/100 | Watch |
| 9 | BNB/USD | 437.7 | 73.38 | -0.12% | 1.26x | MODERATE 47/100 | HIGH 61/100 | Watch |
| 10 | SUI/USD | 0.5635 | 73.21 | +0.20% | 4.86x | STRONG 82/100 | HIGH 55/100 | Watch |
| 11 | XRP/USD | 0.74061 | 72.83 | -0.02% | 4.02x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 12 | BCH/USD ⭐ | 163.85 | 72.43 | +0.36% | 1.25x | STRONG 81/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 258.68 | 93.62 | +0.52% | 2.76x | 14491 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | BCH/USD ⭐ | 163.85 | 80.14 | +0.36% | 1.25x | 8153 | STRONG 85/100 | HIGH 55/100 | Watch |
| 3 | PEAQ/USD ⭐ | 0.02036 | 75.88 | +1.24% | 1.40x | 5122 | STRONG 93/100 | HIGH 67/100 | Watch |

**Same-run overlap:** XMR/USD, PEAQ/USD, BCH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
