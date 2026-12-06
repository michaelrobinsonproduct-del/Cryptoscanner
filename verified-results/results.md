# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T14:07:03.684781+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47658662591
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 4ef5342ad7fd661ea3a3a2de24f77672663d1538 (atomic ledger/results publication)
**Ledger generation:** 3254 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XDG/USD | 0.0478205 | 115.260 | 98.546 | +7.48% | +0.34% | 3.86x | 2.9 | 2026-12-06T14:06:57.597658+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | TAO/USD | 153.6773 | 113.445 | 96.507 | +6.63% | +0.39% | 9.96x | 7.0 | 2026-12-06T14:06:57.597658+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ETH/USD | 1419.62 | 109.820 | 98.979 | +6.91% | +0.73% | 1.72x | 2.0 | 2026-12-06T14:06:57.597658+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | XBT/USD | 45945.2 | 109.764 | 99.935 | +6.78% | +0.34% | 1.81x | 0.1 | 2026-12-06T14:06:57.597658+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | SUI/USD | 0.5921 | 109.750 | 92.117 | +5.54% | +0.53% | 3.62x | 3.4 | 2026-12-06T14:06:57.597658+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | INJ/USD | 5.372 | 108.217 | 96.277 | +10.10% | -0.61% | 4.96x | 7.4 | 2026-12-06T14:06:57.597658+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 7 | SOL/USD | 60.86 | 105.647 | 98.357 | +7.62% | +0.83% | 1.31x | 3.3 | 2026-12-06T14:06:57.597658+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 8 | HYPE/USD | 61.92 | 98.563 | 92.213 | +5.43% | +0.19% | 1.54x | 1.6 | 2026-12-06T14:06:57.597658+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 9 | BCH/USD | 173.84 | 91.640 | 88.262 | +10.12% | -0.30% | 1.49x | 4.6 | 2026-12-06T14:06:57.597658+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 10 | BNB/USD | 451.13 | 89.530 | 87.497 | +6.21% | +0.37% | 1.02x | 4.0 | 2026-12-06T14:06:57.597658+00:00 | Not calibrated | STRONG 80/100 | HIGH 62/100 | Watch | WATCH |
| 11 | UNI/USD | 4.0054 | 89.215 | 96.629 | +6.96% | +0.25% | 0.13x | 6.7 | 2026-12-06T14:06:57.597658+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XRP/USD | 0.76767 | 85.178 | 83.660 | +4.15% | +0.30% | 1.00x | 0.8 | 2026-12-06T14:06:57.597658+00:00 | Not calibrated | STRONG 78/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 99.935 | 45945.2 | +0.34% | 1.81x |
| 2 | ETH/USD | 98.979 | 1419.62 | +0.73% | 1.72x |
| 3 | XDG/USD | 98.546 | 0.0478205 | +0.34% | 3.86x |
| 4 | SOL/USD | 98.357 | 60.86 | +0.83% | 1.31x |
| 5 | UNI/USD | 96.629 | 4.0054 | +0.25% | 0.13x |
| 6 | TAO/USD | 96.507 | 153.6773 | +0.39% | 9.96x |
| 7 | INJ/USD | 96.277 | 5.372 | -0.61% | 4.96x |
| 8 | HYPE/USD | 92.213 | 61.92 | +0.19% | 1.54x |
| 9 | SUI/USD | 92.117 | 0.5921 | +0.53% | 3.62x |
| 10 | BCH/USD | 88.262 | 173.84 | -0.30% | 1.49x |
| 11 | BNB/USD | 87.497 | 451.13 | +0.37% | 1.02x |
| 12 | XRP/USD | 83.660 | 0.76767 | +0.30% | 1.00x |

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

- Persisted scans: 3254; predictions: 30009; observations: 1973524.
- Matured sampled outcomes across 1/6/24/48h: 84187; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 533 (sampled only; not a success-rate estimate).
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

**Writer:** 47658662591 · **Generation:** 3254 · **Legacy run:** 47658662591
**Main quote time:** 2026-12-06T14:07:03.684781+00:00 · **Legacy report time:** 2026-12-06T14:07:39.809821+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD ⭐ | 0.0478205 | 115.26 | +0.34% | 3.86x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | TAO/USD ⭐ | 153.6773 | 113.45 | +0.39% | 9.96x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ETH/USD ⭐ | 1419.62 | 109.82 | +0.73% | 1.72x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XBT/USD ⭐ | 45945.2 | 109.76 | +0.34% | 1.81x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | SUI/USD ⭐ | 0.5921 | 109.75 | +0.53% | 3.62x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | INJ/USD | 5.372 | 108.22 | -0.61% | 4.96x | STRONG 80/100 | HIGH 61/100 | Watch |
| 7 | SOL/USD ⭐ | 60.86 | 105.65 | +0.83% | 1.31x | STRONG 100/100 | HIGH 55/100 | Watch |
| 8 | HYPE/USD ⭐ | 61.92 | 98.56 | +0.19% | 1.54x | STRONG 94/100 | HIGH 55/100 | Watch |
| 9 | BCH/USD | 173.84 | 91.64 | -0.30% | 1.49x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 10 | BNB/USD ⭐ | 451.13 | 89.53 | +0.37% | 1.02x | STRONG 90/100 | HIGH 62/100 | Watch |
| 11 | UNI/USD | 4.0054 | 89.21 | +0.25% | 0.13x | STRONG 75/100 | VERY_HIGH 70/100 | Watch |
| 12 | XRP/USD ⭐ | 0.76767 | 85.18 | +0.30% | 1.00x | STRONG 88/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD ⭐ | 60.92 | 100.00 | +0.83% | 1.31x | 66704 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | XDG/USD ⭐ | 0.0478233 | 100.00 | +0.34% | 3.86x | 20585 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ETH/USD ⭐ | 1422.04 | 99.72 | +0.73% | 1.72x | 76624 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | SUI/USD ⭐ | 0.5929 | 99.46 | +0.53% | 3.62x | 18419 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | XRP/USD ⭐ | 0.7692 | 97.53 | +0.30% | 1.00x | 62569 | STRONG 94/100 | HIGH 62/100 | Watch |
| 6 | XBT/USD ⭐ | 46023.9 | 97.45 | +0.34% | 1.81x | 249982 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | TAO/USD ⭐ | 153.7708 | 97.28 | +0.39% | 9.96x | 15239 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | HYPE/USD ⭐ | 61.92 | 96.27 | +0.19% | 1.54x | 37262 | STRONG 93/100 | HIGH 55/100 | Watch |
| 9 | NEAR/USD | 2.9315 | 94.85 | +0.62% | 3.95x | 31969 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 10 | BNB/USD ⭐ | 451.28 | 87.37 | +0.37% | 1.02x | 9950 | STRONG 89/100 | HIGH 62/100 | Watch |

**Same-run overlap:** XDG/USD, TAO/USD, ETH/USD, XBT/USD, SUI/USD, SOL/USD, HYPE/USD, BNB/USD, XRP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
