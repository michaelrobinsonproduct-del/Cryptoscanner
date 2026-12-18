# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T16:34:30.284819+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50337579849
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4add73e1d01a7e24d03412c7ade96e5f117af27a (atomic ledger/results publication)
**Ledger generation:** 4601 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 28.097 | 119.198 | 95.702 | +7.71% | +1.70% | 3.86x | 7.5 | 2026-12-18T16:34:22.352880+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | MON/USD | 0.00861 | 101.581 | 92.892 | +8.03% | +0.59% | 1.57x | 11.6 | 2026-12-18T16:34:22.352880+00:00 | Not calibrated | STRONG 90/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | NEAR/USD | 2.3163 | 99.029 | 78.914 | +3.88% | +1.02% | 3.13x | 6.5 | 2026-12-18T16:34:22.352880+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | XDG/USD | 0.0471394 | 96.651 | 76.149 | +3.32% | +1.10% | 6.27x | 0.7 | 2026-12-18T16:34:22.352880+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | HYPE/USD | 65.52 | 95.700 | 87.943 | +4.82% | +0.34% | 1.61x | 1.5 | 2026-12-18T16:34:22.352880+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | LINK/USD | 7.75588 | 90.506 | 79.132 | +4.12% | +0.83% | 1.72x | 7.4 | 2026-12-18T16:34:22.352880+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | SUI/USD | 0.5802 | 88.902 | 81.124 | +3.98% | +1.17% | 1.20x | 3.5 | 2026-12-18T16:34:22.352880+00:00 | Not calibrated | STRONG 79/100 | HIGH 62/100 | Watch | WATCH |
| 8 | ETH/USD | 1491.71 | 80.635 | 81.037 | +3.92% | +0.75% | 0.58x | 2.8 | 2026-12-18T16:34:22.352880+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | XRP/USD | 0.76625 | 77.093 | 59.337 | +0.65% | +0.96% | 2.29x | 0.4 | 2026-12-18T16:34:22.352880+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 10 | TAO/USD | 163.2326 | 74.004 | 70.233 | +2.59% | +1.16% | 0.80x | 5.8 | 2026-12-18T16:34:22.352880+00:00 | Not calibrated | MODERATE 67/100 | HIGH 62/100 | Watch | WATCH |
| 11 | PEPE/USD | 3.812e-06 | 73.827 | 54.040 | +1.65% | +1.08% | 2.44x | 5.3 | 2026-12-18T16:34:22.352880+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 12 | XBT/USD | 45468.5 | 71.740 | 65.826 | +1.55% | +1.08% | 1.05x | 0.0 | 2026-12-18T16:34:22.352880+00:00 | Not calibrated | STRONG 71/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 95.702 | 28.097 | +1.70% | 3.86x |
| 2 | MON/USD | 92.892 | 0.00861 | +0.59% | 1.57x |
| 3 | HYPE/USD | 87.943 | 65.52 | +0.34% | 1.61x |
| 4 | SUI/USD | 81.124 | 0.5802 | +1.17% | 1.20x |
| 5 | ETH/USD | 81.037 | 1491.71 | +0.75% | 0.58x |
| 6 | LINK/USD | 79.132 | 7.75588 | +0.83% | 1.72x |
| 7 | NEAR/USD | 78.914 | 2.3163 | +1.02% | 3.13x |
| 8 | XDG/USD | 76.149 | 0.0471394 | +1.10% | 6.27x |
| 9 | TAO/USD | 70.233 | 163.2326 | +1.16% | 0.80x |
| 10 | XBT/USD | 65.826 | 45468.5 | +1.08% | 1.05x |
| 11 | XRP/USD | 59.337 | 0.76625 | +0.96% | 2.29x |
| 12 | PEPE/USD | 54.040 | 3.812e-06 | +1.08% | 2.44x |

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

- Persisted scans: 4601; predictions: 45076; observations: 2780541.
- Matured sampled outcomes across 1/6/24/48h: 134616; gap abstentions: 41734. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 50337579849 · **Generation:** 4601 · **Legacy run:** 50337579849
**Main quote time:** 2026-12-18T16:34:30.284819+00:00 · **Legacy report time:** 2026-12-18T16:35:08.392227+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 28.097 | 119.20 | +1.70% | 3.86x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | MON/USD ⭐ | 0.00861 | 101.58 | +0.59% | 1.57x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | NEAR/USD ⭐ | 2.3163 | 99.03 | +1.02% | 3.13x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XDG/USD ⭐ | 0.0471394 | 96.65 | +1.10% | 6.27x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | HYPE/USD | 65.52 | 95.70 | +0.34% | 1.61x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 6 | LINK/USD | 7.75588 | 90.51 | +0.83% | 1.72x | STRONG 90/100 | HIGH 55/100 | Consider small entry |
| 7 | SUI/USD ⭐ | 0.5802 | 88.90 | +1.17% | 1.20x | STRONG 89/100 | HIGH 62/100 | Watch |
| 8 | ETH/USD | 1491.71 | 80.63 | +0.75% | 0.58x | STRONG 70/100 | VERY_HIGH 70/100 | Watch |
| 9 | XRP/USD | 0.76625 | 77.09 | +0.96% | 2.29x | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 10 | TAO/USD | 163.2326 | 74.00 | +1.16% | 0.80x | MODERATE 67/100 | HIGH 62/100 | Watch |
| 11 | PEPE/USD | 3.812e-06 | 73.83 | +1.08% | 2.44x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 12 | XBT/USD | 45468.5 | 71.74 | +1.08% | 1.05x | STRONG 71/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.3163 | 99.79 | +0.05% | 3.09x | 15496 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | SUI/USD ⭐ | 0.5802 | 95.09 | +0.73% | 1.01x | 7535 | STRONG 93/100 | HIGH 62/100 | Watch |
| 3 | VVV/USD ⭐ | 28.065 | 94.15 | +0.50% | 3.58x | 9774 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 4 | MON/USD ⭐ | 0.00864 | 92.94 | +1.77% | 1.84x | 11925 | STRONG 96/100 | HIGH 61/100 | Consider small entry |
| 5 | XDG/USD ⭐ | 0.0471394 | 87.44 | +0.78% | 1.37x | 8376 | STRONG 99/100 | HIGH 55/100 | Watch |
| 6 | CC/USD | 0.07595 | 80.77 | +0.82% | 1.14x | 7595 | STRONG 75/100 | HIGH 62/100 | Watch |
| 7 | PONS/USD | 0.1454 | 77.38 | +0.69% | 1.84x | 3758 | STRONG 84/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** VVV/USD, MON/USD, NEAR/USD, XDG/USD, SUI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
