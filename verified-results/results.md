# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T03:56:36.815350+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49207984755
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 09d4ddceca4162e25d9daaa1fd4c1bf2f4d15f43 (atomic ledger/results publication)
**Ledger generation:** 4068 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TIA/USD | 0.2443 | 73.221 | 53.685 | +3.82% | +0.91% | 8.55x | 8.2 | 2026-12-14T03:56:28.731889+00:00 | Not calibrated | STRONG 92/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | MON/USD | 0.00701 | 68.826 | 46.117 | +3.70% | +1.59% | 2.48x | 28.6 | 2026-12-14T03:56:28.731889+00:00 | Not calibrated | STRONG 79/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | UNI/USD | 4.0152 | 68.200 | 50.395 | +1.50% | +0.56% | 15.27x | 5.2 | 2026-12-14T03:56:28.731889+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 4 | SOL/USD | 57.75 | 65.241 | 57.168 | +0.56% | +0.40% | 1.61x | 3.5 | 2026-12-14T03:56:28.731889+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 5 | XPL/USD | 0.02705 | 63.775 | 49.328 | +2.89% | -0.11% | 7.66x | 7.4 | 2026-12-14T03:56:28.731889+00:00 | Not calibrated | MODERATE 62/100 | HIGH 66/100 | Watch | WATCH |
| 6 | TRUMP/USD | 0.7646 | 62.945 | 54.900 | +4.35% | +1.04% | 1.28x | 14.4 | 2026-12-14T03:56:28.731889+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | NEAR/USD | 2.5252 | 61.898 | 59.542 | +0.76% | +0.53% | 0.97x | 1.6 | 2026-12-14T03:56:28.731889+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 8 | XDG/USD | 0.0481836 | 60.709 | 43.378 | +0.66% | +0.47% | 5.56x | 0.6 | 2026-12-14T03:56:28.731889+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 9 | CC/USD | 0.07201 | 58.810 | 49.758 | +2.68% | +0.47% | 1.67x | 5.6 | 2026-12-14T03:56:28.731889+00:00 | Not calibrated | STRONG 74/100 | HIGH 60/100 | Watch | WATCH |
| 10 | DOT/USD | 0.5677 | 49.065 | 44.038 | +2.05% | +0.67% | 1.17x | 5.3 | 2026-12-14T03:56:28.731889+00:00 | Not calibrated | MODERATE 60/100 | HIGH 67/100 | Watch | WATCH |
| 11 | NIGHT/USD | 0.0386 | 42.554 | 48.968 | +1.47% | -0.36% | 0.54x | 2.6 | 2026-12-14T03:56:28.731889+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | PEPE/USD | 3.656e-06 | 40.703 | 42.412 | +1.02% | +0.69% | 0.48x | 5.5 | 2026-12-14T03:56:28.731889+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 59.542 | 2.5252 | +0.53% | 0.97x |
| 2 | SOL/USD | 57.168 | 57.75 | +0.40% | 1.61x |
| 3 | TRUMP/USD | 54.900 | 0.7646 | +1.04% | 1.28x |
| 4 | TIA/USD | 53.685 | 0.2443 | +0.91% | 8.55x |
| 5 | UNI/USD | 50.395 | 4.0152 | +0.56% | 15.27x |
| 6 | CC/USD | 49.758 | 0.07201 | +0.47% | 1.67x |
| 7 | XPL/USD | 49.328 | 0.02705 | -0.11% | 7.66x |
| 8 | NIGHT/USD | 48.968 | 0.0386 | -0.36% | 0.54x |
| 9 | MON/USD | 46.117 | 0.00701 | +1.59% | 2.48x |
| 10 | DOT/USD | 44.038 | 0.5677 | +0.67% | 1.17x |
| 11 | XDG/USD | 43.378 | 0.0481836 | +0.47% | 5.56x |
| 12 | PEPE/USD | 42.412 | 3.656e-06 | +0.69% | 0.48x |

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

- Persisted scans: 4068; predictions: 39014; observations: 2461292.
- Matured sampled outcomes across 1/6/24/48h: 115418; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49207984755 · **Generation:** 4068 · **Legacy run:** 49207984755
**Main quote time:** 2026-12-14T03:56:36.815350+00:00 · **Legacy report time:** 2026-12-14T03:57:30.230250+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TIA/USD ⭐ | 0.2443 | 73.22 | +0.91% | 8.55x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | MON/USD ⭐ | 0.00701 | 68.83 | +1.59% | 2.48x | STRONG 89/100 | VERY_HIGH 72/100 | Watch |
| 3 | UNI/USD ⭐ | 4.0152 | 68.20 | +0.56% | 15.27x | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 4 | SOL/USD ⭐ | 57.75 | 65.24 | +0.40% | 1.61x | STRONG 88/100 | HIGH 55/100 | Consider small entry |
| 5 | XPL/USD | 0.02705 | 63.77 | -0.11% | 7.66x | MODERATE 62/100 | HIGH 66/100 | Watch |
| 6 | TRUMP/USD ⭐ | 0.7646 | 62.94 | +1.04% | 1.28x | STRONG 71/100 | VERY_HIGH 73/100 | Watch |
| 7 | NEAR/USD | 2.5252 | 61.90 | +0.53% | 0.97x | MODERATE 61/100 | HIGH 62/100 | Watch |
| 8 | XDG/USD | 0.0481836 | 60.71 | +0.47% | 5.56x | STRONG 85/100 | HIGH 55/100 | Watch |
| 9 | CC/USD ⭐ | 0.07201 | 58.81 | +0.47% | 1.67x | STRONG 84/100 | HIGH 60/100 | Consider small entry |
| 10 | DOT/USD ⭐ | 0.5677 | 49.06 | +0.67% | 1.17x | STRONG 70/100 | HIGH 67/100 | Watch |
| 11 | NIGHT/USD | 0.0386 | 42.55 | -0.36% | 0.54x | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | PEPE/USD | 3.656e-06 | 40.70 | +0.69% | 0.48x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00701 | 79.76 | +1.59% | 2.48x | 2942 | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 2 | TRUMP/USD ⭐ | 0.7646 | 67.77 | +1.04% | 1.28x | 1744 | STRONG 74/100 | VERY_HIGH 73/100 | Watch |
| 3 | TIA/USD ⭐ | 0.2443 | 67.03 | +0.91% | 8.55x | 1181 | STRONG 99/100 | HIGH 67/100 | Consider small entry |
| 4 | CC/USD ⭐ | 0.07201 | 64.40 | +0.47% | 1.67x | 3784 | STRONG 87/100 | HIGH 60/100 | Consider small entry |
| 5 | UNI/USD ⭐ | 4.0152 | 63.22 | +0.56% | 15.27x | 6964 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 6 | SOL/USD ⭐ | 57.78 | 59.48 | +0.40% | 1.61x | 26067 | STRONG 85/100 | HIGH 55/100 | Consider small entry |
| 7 | DOT/USD ⭐ | 0.5678 | 58.85 | +0.67% | 1.17x | 9003 | STRONG 74/100 | HIGH 67/100 | Watch |
| 8 | ETH/USD | 1472.99 | 56.79 | +0.30% | 1.22x | 30049 | MODERATE 63/100 | HIGH 62/100 | Watch |

**Same-run overlap:** TIA/USD, MON/USD, UNI/USD, SOL/USD, TRUMP/USD, CC/USD, DOT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
