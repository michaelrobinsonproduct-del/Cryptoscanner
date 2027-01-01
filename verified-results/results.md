# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T13:31:41.688806+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53144683726
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b01c405db07b9da26e8c0104814b45b58c1a19f8 (atomic ledger/results publication)
**Ledger generation:** 6154 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 36.565 | 104.547 | 78.438 | +5.26% | +2.22% | 4.48x | 9.6 | 2027-01-01T13:31:32.998142+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | PUMP/USD | 0.003888 | 102.573 | 81.434 | +5.88% | +1.23% | 4.01x | 7.7 | 2027-01-01T13:31:32.998142+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | NEAR/USD | 2.7119 | 93.437 | 96.866 | +8.59% | -0.12% | 0.72x | 6.3 | 2027-01-01T13:31:32.998142+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.04337 | 92.727 | 80.398 | +6.90% | +0.05% | 2.21x | 2.3 | 2027-01-01T13:31:32.998142+00:00 | Not calibrated | STRONG 91/100 | HIGH 60/100 | Watch | WATCH |
| 5 | HYPE/USD | 72.7 | 92.688 | 81.520 | +3.89% | +0.61% | 1.81x | 1.4 | 2027-01-01T13:31:32.998142+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | ADA/USD | 0.129227 | 84.798 | 78.684 | +3.72% | +0.02% | 1.60x | 4.6 | 2027-01-01T13:31:32.998142+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 7 | SOL/USD | 60.94 | 83.688 | 68.360 | +2.03% | +0.07% | 7.40x | 1.6 | 2027-01-01T13:31:32.998142+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 8 | STRK/USD | 0.08019 | 82.665 | 75.809 | +3.95% | -0.75% | 2.06x | 13.7 | 2027-01-01T13:31:32.998142+00:00 | Not calibrated | MODERATE 66/100 | HIGH 67/100 | Watch | WATCH |
| 9 | ETH/USD | 1622.18 | 77.876 | 65.295 | +1.55% | +0.25% | 2.13x | 1.0 | 2027-01-01T13:31:32.998142+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 10 | TIA/USD | 0.2671 | 75.060 | 73.678 | +10.14% | -0.30% | 1.29x | 7.5 | 2027-01-01T13:31:32.998142+00:00 | Not calibrated | MODERATE 48/100 | HIGH 66/100 | Watch | WATCH |
| 11 | DRIFT/USD | 0.006569 | 73.649 | 75.682 | +9.83% | +0.00% | 0.80x | 1.5 | 2027-01-01T13:31:32.998142+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 12 | XLM/USD | 0.107958 | 70.116 | 65.474 | +1.64% | +0.06% | 1.43x | 1.9 | 2027-01-01T13:31:32.998142+00:00 | Not calibrated | STRONG 70/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 96.866 | 2.7119 | -0.12% | 0.72x |
| 2 | HYPE/USD | 81.520 | 72.7 | +0.61% | 1.81x |
| 3 | PUMP/USD | 81.434 | 0.003888 | +1.23% | 4.01x |
| 4 | NIGHT/USD | 80.398 | 0.04337 | +0.05% | 2.21x |
| 5 | ADA/USD | 78.684 | 0.129227 | +0.02% | 1.60x |
| 6 | VVV/USD | 78.438 | 36.565 | +2.22% | 4.48x |
| 7 | STRK/USD | 75.809 | 0.08019 | -0.75% | 2.06x |
| 8 | DRIFT/USD | 75.682 | 0.006569 | +0.00% | 0.80x |
| 9 | TIA/USD | 73.678 | 0.2671 | -0.30% | 1.29x |
| 10 | SOL/USD | 68.360 | 60.94 | +0.07% | 7.40x |
| 11 | XLM/USD | 65.474 | 0.107958 | +0.06% | 1.43x |
| 12 | ETH/USD | 65.295 | 1622.18 | +0.25% | 2.13x |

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

- Persisted scans: 6154; predictions: 59739; observations: 3716765.
- Matured sampled outcomes across 1/6/24/48h: 185626; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1402 (sampled only; not a success-rate estimate).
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

**Writer:** 53144683726 · **Generation:** 6154 · **Legacy run:** 53144683726
**Main quote time:** 2027-01-01T13:31:41.688806+00:00 · **Legacy report time:** 2027-01-01T13:32:16.803436+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 36.565 | 104.55 | +2.22% | 4.48x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PUMP/USD ⭐ | 0.003888 | 102.57 | +1.23% | 4.01x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | NEAR/USD | 2.7119 | 93.44 | -0.12% | 0.72x | MODERATE 52/100 | VERY_HIGH 76/100 | Watch |
| 4 | NIGHT/USD | 0.04337 | 92.73 | +0.05% | 2.21x | STRONG 91/100 | HIGH 60/100 | Watch |
| 5 | HYPE/USD ⭐ | 72.7 | 92.69 | +0.61% | 1.81x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | ADA/USD | 0.129227 | 84.80 | +0.02% | 1.60x | STRONG 77/100 | HIGH 55/100 | Watch |
| 7 | SOL/USD | 60.94 | 83.69 | +0.07% | 7.40x | STRONG 87/100 | HIGH 55/100 | Watch |
| 8 | STRK/USD | 0.08019 | 82.66 | -0.75% | 2.06x | MODERATE 66/100 | HIGH 67/100 | Watch |
| 9 | ETH/USD | 1622.18 | 77.88 | +0.25% | 2.13x | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 10 | TIA/USD | 0.2671 | 75.06 | -0.30% | 1.29x | MODERATE 48/100 | HIGH 66/100 | Watch |
| 11 | DRIFT/USD | 0.006569 | 73.65 | +0.00% | 0.80x | MODERATE 57/100 | VERY_HIGH 74/100 | Watch |
| 12 | XLM/USD | 0.107958 | 70.12 | +0.06% | 1.43x | STRONG 70/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 72.69 | 100.00 | +0.61% | 1.81x | 12663 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 36.739 | 97.53 | +2.22% | 4.48x | 7336 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | PUMP/USD ⭐ | 0.00388 | 90.14 | +1.23% | 4.01x | 5221 | STRONG 100/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** VVV/USD, PUMP/USD, HYPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
