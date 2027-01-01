# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T11:31:27.826847+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53131631642
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** fce68f1d55385d4bfd5f49e292526176b35a1c78 (atomic ledger/results publication)
**Ledger generation:** 6146 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.67 | 99.597 | 97.007 | +6.92% | -1.04% | 1.78x | 6.0 | 2027-01-01T11:31:21.796959+00:00 | Not calibrated | STRONG 70/100 | HIGH 65/100 | Watch | WATCH |
| 2 | FARTCOIN/USD | 0.06634 | 97.605 | 80.111 | +11.23% | +0.50% | 5.22x | 15.0 | 2027-01-01T11:31:21.796959+00:00 | Not calibrated | STRONG 99/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | NIGHT/USD | 0.04343 | 92.574 | 79.637 | +7.05% | -0.41% | 3.02x | 9.2 | 2027-01-01T11:31:21.796959+00:00 | Not calibrated | STRONG 76/100 | HIGH 61/100 | Watch | WATCH |
| 4 | STRK/USD | 0.08179 | 83.806 | 87.418 | +6.03% | +0.47% | 0.41x | 19.6 | 2027-01-01T11:31:21.796959+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | ENA/USD | 0.1289 | 76.875 | 78.962 | +5.48% | +0.47% | 0.56x | 7.8 | 2027-01-01T11:31:21.796959+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | DGAI/USD | 0.76848 | 74.809 | 71.522 | +5.36% | +0.71% | 0.98x | 21.8 | 2027-01-01T11:31:21.796959+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 7 | DOT/USD | 0.5395 | 74.234 | 61.356 | +3.45% | -0.42% | 13.16x | 1.9 | 2027-01-01T11:31:21.796959+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 8 | ADA/USD | 0.128153 | 71.903 | 72.553 | +2.85% | -0.36% | 1.12x | 4.8 | 2027-01-01T11:31:21.796959+00:00 | Not calibrated | MODERATE 46/100 | HIGH 68/100 | Watch | WATCH |
| 9 | TIA/USD | 0.2645 | 70.301 | 73.154 | +9.07% | +0.38% | 0.52x | 7.6 | 2027-01-01T11:31:21.796959+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0465343 | 67.020 | 52.808 | +1.01% | -0.16% | 8.28x | 1.3 | 2027-01-01T11:31:21.796959+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 11 | LINK/USD | 7.55549 | 66.210 | 67.082 | +2.09% | -0.16% | 0.99x | 5.1 | 2027-01-01T11:31:21.796959+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 12 | HYPE/USD | 71.37 | 64.793 | 68.204 | +1.99% | -0.79% | 1.05x | 1.4 | 2027-01-01T11:31:21.796959+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 97.007 | 2.67 | -1.04% | 1.78x |
| 2 | STRK/USD | 87.418 | 0.08179 | +0.47% | 0.41x |
| 3 | FARTCOIN/USD | 80.111 | 0.06634 | +0.50% | 5.22x |
| 4 | NIGHT/USD | 79.637 | 0.04343 | -0.41% | 3.02x |
| 5 | ENA/USD | 78.962 | 0.1289 | +0.47% | 0.56x |
| 6 | TIA/USD | 73.154 | 0.2645 | +0.38% | 0.52x |
| 7 | ADA/USD | 72.553 | 0.128153 | -0.36% | 1.12x |
| 8 | DGAI/USD | 71.522 | 0.76848 | +0.71% | 0.98x |
| 9 | HYPE/USD | 68.204 | 71.37 | -0.79% | 1.05x |
| 10 | LINK/USD | 67.082 | 7.55549 | -0.16% | 0.99x |
| 11 | DOT/USD | 61.356 | 0.5395 | -0.42% | 13.16x |
| 12 | XDG/USD | 52.808 | 0.0465343 | -0.16% | 8.28x |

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

- Persisted scans: 6146; predictions: 59643; observations: 3711917.
- Matured sampled outcomes across 1/6/24/48h: 185180; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1402 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 53131631642 · **Generation:** 6146 · **Legacy run:** 53131631642
**Main quote time:** 2027-01-01T11:31:27.826847+00:00 · **Legacy report time:** 2027-01-01T11:32:09.599547+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 2.67 | 99.60 | -1.04% | 1.78x | STRONG 70/100 | HIGH 65/100 | Watch |
| 2 | FARTCOIN/USD ⭐ | 0.06634 | 97.60 | +0.50% | 5.22x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | NIGHT/USD | 0.04343 | 92.57 | -0.41% | 3.02x | STRONG 76/100 | HIGH 61/100 | Watch |
| 4 | STRK/USD | 0.08179 | 83.81 | +0.47% | 0.41x | MODERATE 67/100 | VERY_HIGH 76/100 | Watch |
| 5 | ENA/USD | 0.1289 | 76.88 | +0.47% | 0.56x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 6 | DGAI/USD | 0.76848 | 74.81 | +0.71% | 0.98x | MODERATE 57/100 | VERY_HIGH 74/100 | Watch |
| 7 | DOT/USD | 0.5395 | 74.23 | -0.42% | 13.16x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 8 | ADA/USD | 0.128153 | 71.90 | -0.36% | 1.12x | MODERATE 46/100 | HIGH 68/100 | Watch |
| 9 | TIA/USD | 0.2645 | 70.30 | +0.38% | 0.52x | MODERATE 65/100 | VERY_HIGH 75/100 | Watch |
| 10 | XDG/USD | 0.0465343 | 67.02 | -0.16% | 8.28x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 11 | LINK/USD | 7.55549 | 66.21 | -0.16% | 0.99x | WEAK 38/100 | HIGH 68/100 | Watch |
| 12 | HYPE/USD | 71.37 | 64.79 | -0.79% | 1.05x | WEAK 42/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FARTCOIN/USD ⭐ | 0.0663 | 87.08 | +0.50% | 5.22x | 3248 | STRONG 100/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** FARTCOIN/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
