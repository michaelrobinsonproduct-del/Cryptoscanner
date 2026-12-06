# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T09:46:25.431384+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47634718600
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** ff536f9e814c8ce701ad0e4d56359fbde28467d8 (atomic ledger/results publication)
**Ledger generation:** 3227 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1399.6 | 109.254 | 92.766 | +5.40% | +0.30% | 2.79x | 0.1 | 2026-12-06T09:46:19.581770+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | INJ/USD | 5.189 | 109.121 | 96.583 | +6.35% | +1.28% | 1.61x | 5.8 | 2026-12-06T09:46:19.581770+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | STRK/USD | 0.06806 | 101.328 | 82.353 | +7.13% | +0.80% | 3.79x | 35.3 | 2026-12-06T09:46:19.581770+00:00 | Not calibrated | STRONG 90/100 | HIGH 67/100 | Consider small entry | WATCH |
| 4 | PEPE/USD | 3.171e-06 | 101.194 | 83.508 | +5.49% | +0.54% | 3.75x | 12.6 | 2026-12-06T09:46:19.581770+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 5 | TAO/USD | 150.6124 | 99.556 | 80.041 | +4.50% | +0.90% | 3.16x | 12.9 | 2026-12-06T09:46:19.581770+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 6 | HYPE/USD | 60.95 | 99.269 | 80.640 | +3.78% | +0.73% | 3.58x | 1.6 | 2026-12-06T09:46:19.581770+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | SOL/USD | 59.04 | 92.661 | 84.975 | +4.40% | +0.53% | 1.50x | 1.7 | 2026-12-06T09:46:19.581770+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | BCH/USD | 169.9 | 83.443 | 85.713 | +7.63% | +0.60% | 0.47x | 11.8 | 2026-12-06T09:46:19.581770+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | SUI/USD | 0.5696 | 81.347 | 64.852 | +1.53% | +0.30% | 17.87x | 1.8 | 2026-12-06T09:46:19.581770+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 10 | XDG/USD | 0.0460082 | 81.261 | 78.798 | +3.41% | +0.41% | 1.04x | 0.2 | 2026-12-06T09:46:19.581770+00:00 | Not calibrated | STRONG 76/100 | HIGH 62/100 | Watch | WATCH |
| 11 | DRV/USD | 0.35185 | 74.304 | 74.434 | +6.76% | +0.31% | 0.83x | 13.7 | 2026-12-06T09:46:19.581770+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 12 | BNB/USD | 440.27 | 73.708 | 74.890 | +3.65% | +0.39% | 0.69x | 1.8 | 2026-12-06T09:46:19.581770+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | INJ/USD | 96.583 | 5.189 | +1.28% | 1.61x |
| 2 | ETH/USD | 92.766 | 1399.6 | +0.30% | 2.79x |
| 3 | BCH/USD | 85.713 | 169.9 | +0.60% | 0.47x |
| 4 | SOL/USD | 84.975 | 59.04 | +0.53% | 1.50x |
| 5 | PEPE/USD | 83.508 | 3.171e-06 | +0.54% | 3.75x |
| 6 | STRK/USD | 82.353 | 0.06806 | +0.80% | 3.79x |
| 7 | HYPE/USD | 80.640 | 60.95 | +0.73% | 3.58x |
| 8 | TAO/USD | 80.041 | 150.6124 | +0.90% | 3.16x |
| 9 | XDG/USD | 78.798 | 0.0460082 | +0.41% | 1.04x |
| 10 | BNB/USD | 74.890 | 440.27 | +0.39% | 0.69x |
| 11 | DRV/USD | 74.434 | 0.35185 | +0.31% | 0.83x |
| 12 | SUI/USD | 64.852 | 0.5696 | +0.30% | 17.87x |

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

- Persisted scans: 3227; predictions: 29685; observations: 1957135.
- Matured sampled outcomes across 1/6/24/48h: 83187; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 511 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 2; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47634718600 · **Generation:** 3227 · **Legacy run:** 47634718600
**Main quote time:** 2026-12-06T09:46:25.431384+00:00 · **Legacy report time:** 2026-12-06T09:46:54.215037+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1399.6 | 109.25 | +0.30% | 2.79x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | INJ/USD ⭐ | 5.189 | 109.12 | +1.28% | 1.61x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | STRK/USD ⭐ | 0.06806 | 101.33 | +0.80% | 3.79x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 4 | PEPE/USD ⭐ | 3.171e-06 | 101.19 | +0.54% | 3.75x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 5 | TAO/USD ⭐ | 150.6124 | 99.56 | +0.90% | 3.16x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 6 | HYPE/USD ⭐ | 60.95 | 99.27 | +0.73% | 3.58x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | SOL/USD ⭐ | 59.04 | 92.66 | +0.53% | 1.50x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | BCH/USD | 169.9 | 83.44 | +0.60% | 0.47x | MODERATE 67/100 | VERY_HIGH 76/100 | Watch |
| 9 | SUI/USD | 0.5696 | 81.35 | +0.30% | 17.87x | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 10 | XDG/USD ⭐ | 0.0460082 | 81.26 | +0.41% | 1.04x | STRONG 86/100 | HIGH 62/100 | Watch |
| 11 | DRV/USD | 0.35185 | 74.30 | +0.31% | 0.83x | MODERATE 62/100 | VERY_HIGH 73/100 | Watch |
| 12 | BNB/USD | 440.27 | 73.71 | +0.39% | 0.69x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1399.22 | 100.00 | +0.30% | 2.79x | 95987 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | HYPE/USD ⭐ | 60.99 | 100.00 | +0.73% | 3.58x | 48275 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | SOL/USD ⭐ | 59.05 | 100.00 | +0.53% | 1.50x | 75689 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | TAO/USD ⭐ | 150.5278 | 95.71 | +0.90% | 3.16x | 18590 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | STRK/USD ⭐ | 0.06792 | 95.39 | +0.80% | 3.79x | 30270 | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 6 | XDG/USD ⭐ | 0.0460082 | 93.72 | +0.41% | 1.04x | 24876 | STRONG 92/100 | HIGH 62/100 | Watch |
| 7 | PEPE/USD ⭐ | 3.173e-06 | 92.46 | +0.54% | 3.75x | 10518 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 8 | INJ/USD ⭐ | 5.214 | 91.30 | +1.28% | 1.61x | 23169 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 9 | ARB/USD | 0.105 | 89.20 | +2.03% | 2.93x | 5003 | STRONG 95/100 | HIGH 61/100 | Consider small entry |
| 10 | AAVE/USD | 79.26 | 86.07 | +0.73% | 1.93x | 9234 | STRONG 88/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ETH/USD, INJ/USD, STRK/USD, PEPE/USD, TAO/USD, HYPE/USD, SOL/USD, XDG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
