# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T13:00:19.685376+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52968306824
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 05cff28264a30d5af572258c145abd4d1a14464e (atomic ledger/results publication)
**Ledger generation:** 6052 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.6912 | 108.742 | 88.446 | +5.57% | +1.06% | 6.07x | 11.2 | 2026-12-31T13:00:11.157554+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | CC/USD | 0.10536 | 97.885 | 97.152 | +8.25% | +0.17% | 0.99x | 5.7 | 2026-12-31T13:00:11.157554+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 3 | HYPE/USD | 71.45 | 96.170 | 99.300 | +7.98% | -0.42% | 0.90x | 1.4 | 2026-12-31T13:00:11.157554+00:00 | Not calibrated | MODERATE 53/100 | HIGH 68/100 | Watch | WATCH |
| 4 | STRK/USD | 0.08227 | 95.243 | 92.689 | +11.80% | +0.23% | 1.14x | 14.6 | 2026-12-31T13:00:11.157554+00:00 | Not calibrated | STRONG 78/100 | HIGH 68/100 | Watch | WATCH |
| 5 | SOL/USD | 62.46 | 94.642 | 77.873 | +3.50% | +0.35% | 5.22x | 3.2 | 2026-12-31T13:00:11.157554+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | ZEC/USD | 1056.74 | 93.242 | 97.633 | +8.56% | +0.17% | 0.48x | 4.7 | 2026-12-31T13:00:11.157554+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | LTC/USD | 41.61 | 93.229 | 77.868 | +3.61% | +0.07% | 3.67x | 4.8 | 2026-12-31T13:00:11.157554+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Watch | WATCH |
| 8 | PUMP/USD | 0.003819 | 92.884 | 92.439 | +9.68% | -0.34% | 1.21x | 10.5 | 2026-12-31T13:00:11.157554+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 9 | SUI/USD | 0.5736 | 92.678 | 77.067 | +3.28% | +0.12% | 30.08x | 1.7 | 2026-12-31T13:00:11.157554+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0480352 | 84.453 | 69.159 | +2.13% | +0.06% | 2.75x | 0.0 | 2026-12-31T13:00:11.157554+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 11 | DASH/USD | 35.975 | 77.432 | 84.121 | +5.14% | -0.28% | 0.47x | 7.2 | 2026-12-31T13:00:11.157554+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | ETH/USD | 1638.22 | 74.008 | 74.136 | +2.74% | -0.11% | 1.04x | 0.1 | 2026-12-31T13:00:11.157554+00:00 | Not calibrated | MODERATE 47/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 99.300 | 71.45 | -0.42% | 0.90x |
| 2 | ZEC/USD | 97.633 | 1056.74 | +0.17% | 0.48x |
| 3 | CC/USD | 97.152 | 0.10536 | +0.17% | 0.99x |
| 4 | STRK/USD | 92.689 | 0.08227 | +0.23% | 1.14x |
| 5 | PUMP/USD | 92.439 | 0.003819 | -0.34% | 1.21x |
| 6 | NEAR/USD | 88.446 | 2.6912 | +1.06% | 6.07x |
| 7 | DASH/USD | 84.121 | 35.975 | -0.28% | 0.47x |
| 8 | SOL/USD | 77.873 | 62.46 | +0.35% | 5.22x |
| 9 | LTC/USD | 77.868 | 41.61 | +0.07% | 3.67x |
| 10 | SUI/USD | 77.067 | 0.5736 | +0.12% | 30.08x |
| 11 | ETH/USD | 74.136 | 1638.22 | -0.11% | 1.04x |
| 12 | XDG/USD | 69.159 | 0.0480352 | +0.06% | 2.75x |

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

- Persisted scans: 6052; predictions: 58644; observations: 3655002.
- Matured sampled outcomes across 1/6/24/48h: 180418; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1255 (sampled only; not a success-rate estimate).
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

**Writer:** 52968306824 · **Generation:** 6052 · **Legacy run:** 52968306824
**Main quote time:** 2026-12-31T13:00:19.685376+00:00 · **Legacy report time:** 2026-12-31T13:00:52.819702+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.6912 | 108.74 | +1.06% | 6.07x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | CC/USD | 0.10536 | 97.89 | +0.17% | 0.99x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 3 | HYPE/USD | 71.45 | 96.17 | -0.42% | 0.90x | MODERATE 53/100 | HIGH 68/100 | Watch |
| 4 | STRK/USD ⭐ | 0.08227 | 95.24 | +0.23% | 1.14x | STRONG 88/100 | HIGH 68/100 | Watch |
| 5 | SOL/USD ⭐ | 62.46 | 94.64 | +0.35% | 5.22x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | ZEC/USD | 1056.74 | 93.24 | +0.17% | 0.48x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 7 | LTC/USD ⭐ | 41.61 | 93.23 | +0.07% | 3.67x | STRONG 100/100 | HIGH 55/100 | Watch |
| 8 | PUMP/USD | 0.003819 | 92.88 | -0.34% | 1.21x | MODERATE 51/100 | VERY_HIGH 74/100 | Watch |
| 9 | SUI/USD ⭐ | 0.5736 | 92.68 | +0.12% | 30.08x | STRONG 100/100 | HIGH 55/100 | Watch |
| 10 | XDG/USD | 0.0480352 | 84.45 | +0.06% | 2.75x | STRONG 87/100 | HIGH 55/100 | Watch |
| 11 | DASH/USD | 35.975 | 77.43 | -0.28% | 0.47x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 12 | ETH/USD | 1638.22 | 74.01 | -0.11% | 1.04x | MODERATE 47/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 41.59 | 98.13 | +0.07% | 3.67x | 19657 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | SUI/USD ⭐ | 0.5742 | 97.50 | +0.12% | 30.08x | 8609 | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | SOL/USD ⭐ | 62.47 | 96.81 | +0.35% | 5.22x | 37260 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | NEAR/USD ⭐ | 2.6824 | 96.18 | +1.06% | 6.07x | 27565 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 5 | STRK/USD ⭐ | 0.08227 | 86.25 | +0.23% | 1.14x | 20771 | STRONG 83/100 | HIGH 68/100 | Watch |
| 6 | ADA/USD | 0.130548 | 77.93 | +0.07% | 1.84x | 9621 | STRONG 74/100 | HIGH 55/100 | Watch |

**Same-run overlap:** NEAR/USD, STRK/USD, SOL/USD, LTC/USD, SUI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
