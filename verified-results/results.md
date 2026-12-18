# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T19:41:57.042780+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50372778951
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a5156b2f589c4757a75b6b5afdb69c5c3f8a129d (atomic ledger/results publication)
**Ledger generation:** 4614 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1501.53 | 103.426 | 87.201 | +4.60% | +0.25% | 2.70x | 0.1 | 2026-12-18T19:41:49.158776+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ALGO/USD | 0.10724 | 102.587 | 86.795 | +5.08% | +0.16% | 6.53x | 7.5 | 2026-12-18T19:41:49.158776+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 3 | SUI/USD | 0.5877 | 94.758 | 91.407 | +5.32% | +0.12% | 1.28x | 1.7 | 2026-12-18T19:41:49.158776+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 4 | LINK/USD | 7.77717 | 92.859 | 84.685 | +4.40% | +0.41% | 1.61x | 2.2 | 2026-12-18T19:41:49.158776+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | PUMP/USD | 0.002774 | 89.852 | 78.454 | +10.08% | +0.54% | 1.87x | 7.2 | 2026-12-18T19:41:49.158776+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | MON/USD | 0.00869 | 88.200 | 89.326 | +9.03% | +0.00% | 0.89x | 11.5 | 2026-12-18T19:41:49.158776+00:00 | Not calibrated | MODERATE 59/100 | HIGH 68/100 | Watch | WATCH |
| 7 | XDG/USD | 0.0476053 | 83.489 | 80.203 | +4.34% | +0.07% | 1.30x | 3.4 | 2026-12-18T19:41:49.158776+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 8 | NEAR/USD | 2.3399 | 81.716 | 87.426 | +4.94% | +0.30% | 0.28x | 4.3 | 2026-12-18T19:41:49.158776+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | HYPE/USD | 65.22 | 81.370 | 84.581 | +4.34% | -0.05% | 0.70x | 1.5 | 2026-12-18T19:41:49.158776+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | SOL/USD | 57.93 | 77.825 | 77.874 | +3.39% | +0.28% | 0.86x | 1.7 | 2026-12-18T19:41:49.158776+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 11 | VVV/USD | 27.338 | 76.236 | 85.675 | +4.80% | -0.88% | 0.50x | 5.8 | 2026-12-18T19:41:49.158776+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | XMR/USD | 368.98 | 74.467 | 72.655 | +3.14% | +0.24% | 1.06x | 8.7 | 2026-12-18T19:41:49.158776+00:00 | Not calibrated | STRONG 72/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SUI/USD | 91.407 | 0.5877 | +0.12% | 1.28x |
| 2 | MON/USD | 89.326 | 0.00869 | +0.00% | 0.89x |
| 3 | NEAR/USD | 87.426 | 2.3399 | +0.30% | 0.28x |
| 4 | ETH/USD | 87.201 | 1501.53 | +0.25% | 2.70x |
| 5 | ALGO/USD | 86.795 | 0.10724 | +0.16% | 6.53x |
| 6 | VVV/USD | 85.675 | 27.338 | -0.88% | 0.50x |
| 7 | LINK/USD | 84.685 | 7.77717 | +0.41% | 1.61x |
| 8 | HYPE/USD | 84.581 | 65.22 | -0.05% | 0.70x |
| 9 | XDG/USD | 80.203 | 0.0476053 | +0.07% | 1.30x |
| 10 | PUMP/USD | 78.454 | 0.002774 | +0.54% | 1.87x |
| 11 | SOL/USD | 77.874 | 57.93 | +0.28% | 0.86x |
| 12 | XMR/USD | 72.655 | 368.98 | +0.24% | 1.06x |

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

- Persisted scans: 4614; predictions: 45232; observations: 2788367.
- Matured sampled outcomes across 1/6/24/48h: 134796; gap abstentions: 42134. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50372778951 · **Generation:** 4614 · **Legacy run:** 50372778951
**Main quote time:** 2026-12-18T19:41:57.042780+00:00 · **Legacy report time:** 2026-12-18T19:42:28.129480+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1501.53 | 103.43 | +0.25% | 2.70x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ALGO/USD ⭐ | 0.10724 | 102.59 | +0.16% | 6.53x | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | SUI/USD ⭐ | 0.5877 | 94.76 | +0.12% | 1.28x | STRONG 82/100 | HIGH 55/100 | Watch |
| 4 | LINK/USD ⭐ | 7.77717 | 92.86 | +0.41% | 1.61x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | PUMP/USD ⭐ | 0.002774 | 89.85 | +0.54% | 1.87x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | MON/USD | 0.00869 | 88.20 | +0.00% | 0.89x | MODERATE 59/100 | HIGH 68/100 | Watch |
| 7 | XDG/USD ⭐ | 0.0476053 | 83.49 | +0.07% | 1.30x | STRONG 77/100 | HIGH 55/100 | Watch |
| 8 | NEAR/USD | 2.3399 | 81.72 | +0.30% | 0.28x | STRONG 71/100 | VERY_HIGH 70/100 | Watch |
| 9 | HYPE/USD | 65.22 | 81.37 | -0.05% | 0.70x | MODERATE 46/100 | VERY_HIGH 76/100 | Watch |
| 10 | SOL/USD | 57.93 | 77.83 | +0.28% | 0.86x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 11 | VVV/USD | 27.338 | 76.24 | -0.88% | 0.50x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 12 | XMR/USD ⭐ | 368.98 | 74.47 | +0.24% | 1.06x | STRONG 82/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1502.98 | 100.00 | +0.25% | 2.70x | 53706 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SUI/USD ⭐ | 0.587 | 98.05 | +0.12% | 1.28x | 6887 | STRONG 84/100 | HIGH 55/100 | Watch |
| 3 | XDG/USD ⭐ | 0.0475912 | 96.64 | +0.07% | 1.30x | 7679 | STRONG 83/100 | HIGH 55/100 | Watch |
| 4 | LINK/USD ⭐ | 7.77944 | 95.43 | +0.41% | 1.61x | 6023 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | ALGO/USD ⭐ | 0.10713 | 93.48 | +0.16% | 6.53x | 10383 | STRONG 100/100 | HIGH 55/100 | Watch |
| 6 | PUMP/USD ⭐ | 0.002771 | 87.12 | +0.54% | 1.87x | 3153 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 7 | XMR/USD ⭐ | 368.98 | 81.45 | +0.24% | 1.06x | 11309 | STRONG 86/100 | HIGH 62/100 | Watch |

**Same-run overlap:** ETH/USD, ALGO/USD, SUI/USD, LINK/USD, PUMP/USD, XDG/USD, XMR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
