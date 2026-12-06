# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T09:56:24.300436+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47635592009
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 8f0a3f7517f901539148c88933d3864b592515d4 (atomic ledger/results publication)
**Ledger generation:** 3228 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | INJ/USD | 5.221 | 113.570 | 96.168 | +7.01% | +0.48% | 3.06x | 7.7 | 2026-12-06T09:56:16.196035+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ETH/USD | 1405.08 | 112.276 | 94.908 | +5.81% | +0.47% | 3.92x | 1.6 | 2026-12-06T09:56:16.196035+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | SOL/USD | 59.4 | 106.893 | 88.594 | +5.04% | +0.66% | 2.91x | 3.4 | 2026-12-06T09:56:16.196035+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | HYPE/USD | 61.34 | 103.150 | 85.293 | +4.44% | +0.61% | 2.48x | 1.6 | 2026-12-06T09:56:16.196035+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | BCH/USD | 170.36 | 99.951 | 85.835 | +7.92% | +0.76% | 2.03x | 11.8 | 2026-12-06T09:56:16.196035+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 6 | XBT/USD | 44517.4 | 99.230 | 79.222 | +3.46% | +1.00% | 2.88x | 0.0 | 2026-12-06T09:56:16.196035+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | TAO/USD | 150.5483 | 95.895 | 80.686 | +4.45% | +0.65% | 2.20x | 11.0 | 2026-12-06T09:56:16.196035+00:00 | Not calibrated | STRONG 98/100 | HIGH 61/100 | Consider small entry | WATCH |
| 8 | XDG/USD | 0.0464495 | 93.020 | 83.179 | +4.40% | +1.07% | 1.45x | 5.3 | 2026-12-06T09:56:16.196035+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Watch | WATCH |
| 9 | PEPE/USD | 3.175e-06 | 92.190 | 87.631 | +5.62% | -0.72% | 1.81x | 6.3 | 2026-12-06T09:56:16.196035+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 10 | DRV/USD | 0.35343 | 87.589 | 77.802 | +7.24% | +0.65% | 1.66x | 7.1 | 2026-12-06T09:56:16.196035+00:00 | Not calibrated | STRONG 89/100 | HIGH 60/100 | Consider small entry | WATCH |
| 11 | SUI/USD | 0.5725 | 86.808 | 68.476 | +2.05% | +0.67% | 29.19x | 1.7 | 2026-12-06T09:56:16.196035+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 12 | BNB/USD | 442.26 | 80.911 | 77.632 | +4.12% | +0.68% | 0.99x | 3.2 | 2026-12-06T09:56:16.196035+00:00 | Not calibrated | STRONG 70/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | INJ/USD | 96.168 | 5.221 | +0.48% | 3.06x |
| 2 | ETH/USD | 94.908 | 1405.08 | +0.47% | 3.92x |
| 3 | SOL/USD | 88.594 | 59.4 | +0.66% | 2.91x |
| 4 | PEPE/USD | 87.631 | 3.175e-06 | -0.72% | 1.81x |
| 5 | BCH/USD | 85.835 | 170.36 | +0.76% | 2.03x |
| 6 | HYPE/USD | 85.293 | 61.34 | +0.61% | 2.48x |
| 7 | XDG/USD | 83.179 | 0.0464495 | +1.07% | 1.45x |
| 8 | TAO/USD | 80.686 | 150.5483 | +0.65% | 2.20x |
| 9 | XBT/USD | 79.222 | 44517.4 | +1.00% | 2.88x |
| 10 | DRV/USD | 77.802 | 0.35343 | +0.65% | 1.66x |
| 11 | BNB/USD | 77.632 | 442.26 | +0.68% | 0.99x |
| 12 | SUI/USD | 68.476 | 0.5725 | +0.67% | 29.19x |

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

- Persisted scans: 3228; predictions: 29697; observations: 1957742.
- Matured sampled outcomes across 1/6/24/48h: 83231; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 512 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47635592009 · **Generation:** 3228 · **Legacy run:** 47635592009
**Main quote time:** 2026-12-06T09:56:24.300436+00:00 · **Legacy report time:** 2026-12-06T09:56:50.330134+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | INJ/USD ⭐ | 5.221 | 113.57 | +0.48% | 3.06x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ETH/USD ⭐ | 1405.08 | 112.28 | +0.47% | 3.92x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | SOL/USD ⭐ | 59.4 | 106.89 | +0.66% | 2.91x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | HYPE/USD ⭐ | 61.34 | 103.15 | +0.61% | 2.48x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | BCH/USD ⭐ | 170.36 | 99.95 | +0.76% | 2.03x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 6 | XBT/USD ⭐ | 44517.4 | 99.23 | +1.00% | 2.88x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | TAO/USD ⭐ | 150.5483 | 95.89 | +0.65% | 2.20x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 8 | XDG/USD ⭐ | 0.0464495 | 93.02 | +1.07% | 1.45x | STRONG 100/100 | HIGH 55/100 | Watch |
| 9 | PEPE/USD | 3.175e-06 | 92.19 | -0.72% | 1.81x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 10 | DRV/USD ⭐ | 0.35343 | 87.59 | +0.65% | 1.66x | STRONG 99/100 | HIGH 60/100 | Consider small entry |
| 11 | SUI/USD | 0.5725 | 86.81 | +0.67% | 29.19x | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 12 | BNB/USD | 442.26 | 80.91 | +0.68% | 0.99x | STRONG 70/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1407.63 | 100.00 | +0.47% | 3.92x | 96327 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | HYPE/USD ⭐ | 61.32 | 100.00 | +0.61% | 2.48x | 48364 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | SOL/USD ⭐ | 59.41 | 100.00 | +0.66% | 2.91x | 75751 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XBT/USD ⭐ | 44561.5 | 100.00 | +1.00% | 2.88x | 293284 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | XDG/USD ⭐ | 0.0465274 | 100.00 | +1.07% | 1.45x | 24964 | STRONG 100/100 | HIGH 55/100 | Watch |
| 6 | INJ/USD ⭐ | 5.232 | 94.44 | +0.48% | 3.06x | 23315 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | TAO/USD ⭐ | 150.6185 | 91.73 | +0.65% | 2.20x | 18660 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | BCH/USD ⭐ | 170.08 | 86.42 | +0.76% | 2.03x | 8429 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 9 | ARB/USD | 0.1063 | 86.01 | +0.57% | 2.16x | 5015 | STRONG 88/100 | HIGH 67/100 | Consider small entry |
| 10 | AAVE/USD | 79.3 | 85.08 | +0.54% | 2.25x | 9275 | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 11 | DRV/USD ⭐ | 0.35343 | 82.04 | +0.65% | 1.66x | 5985 | STRONG 96/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** INJ/USD, ETH/USD, SOL/USD, HYPE/USD, BCH/USD, XBT/USD, TAO/USD, XDG/USD, DRV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
