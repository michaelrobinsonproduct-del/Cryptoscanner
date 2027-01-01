# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T17:03:58.310359+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53169156651
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5ae50378050aae63c480f83ec9f87f1594197a43 (atomic ledger/results publication)
**Ledger generation:** 6168 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.6785 | 102.847 | 97.572 | +7.26% | +0.33% | 1.36x | 4.9 | 2027-01-01T17:03:50.112757+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | HYPE/USD | 72.85 | 78.573 | 83.022 | +4.10% | +0.55% | 0.28x | 1.4 | 2027-01-01T17:03:50.112757+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | DGAI/USD | 0.78185 | 78.418 | 80.644 | +7.19% | -0.26% | 0.91x | 19.1 | 2027-01-01T17:03:50.112757+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | SUI/USD | 0.5612 | 77.740 | 67.938 | +2.20% | -0.11% | 2.03x | 1.8 | 2027-01-01T17:03:50.112757+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 5 | TIA/USD | 0.2566 | 74.908 | 71.186 | +5.81% | +0.04% | 1.35x | 3.9 | 2027-01-01T17:03:50.112757+00:00 | Not calibrated | STRONG 72/100 | HIGH 60/100 | Watch | WATCH |
| 6 | ADA/USD | 0.129105 | 70.461 | 78.229 | +3.62% | +0.00% | 0.22x | 4.2 | 2027-01-01T17:03:50.112757+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | PUMP/USD | 0.003898 | 70.461 | 83.045 | +6.15% | -1.03% | 0.25x | 10.3 | 2027-01-01T17:03:50.112757+00:00 | Not calibrated | WEAK 35/100 | EXTREME 86/100 | Do nothing | WATCH |
| 8 | NIGHT/USD | 0.04305 | 68.487 | 76.622 | +6.11% | +0.07% | 0.15x | 4.7 | 2027-01-01T17:03:50.112757+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 9 | ENA/USD | 0.1284 | 67.921 | 71.593 | +5.07% | -0.31% | 0.79x | 7.8 | 2027-01-01T17:03:50.112757+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 10 | STRK/USD | 0.07971 | 65.014 | 72.523 | +3.33% | -0.21% | 0.36x | 8.8 | 2027-01-01T17:03:50.112757+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | ZEC/USD | 1035.72 | 64.867 | 69.180 | +2.43% | +0.22% | 0.46x | 5.7 | 2027-01-01T17:03:50.112757+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | LINK/USD | 7.55158 | 60.876 | 68.153 | +2.04% | +0.31% | 0.12x | 2.2 | 2027-01-01T17:03:50.112757+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 97.572 | 2.6785 | +0.33% | 1.36x |
| 2 | PUMP/USD | 83.045 | 0.003898 | -1.03% | 0.25x |
| 3 | HYPE/USD | 83.022 | 72.85 | +0.55% | 0.28x |
| 4 | DGAI/USD | 80.644 | 0.78185 | -0.26% | 0.91x |
| 5 | ADA/USD | 78.229 | 0.129105 | +0.00% | 0.22x |
| 6 | NIGHT/USD | 76.622 | 0.04305 | +0.07% | 0.15x |
| 7 | STRK/USD | 72.523 | 0.07971 | -0.21% | 0.36x |
| 8 | ENA/USD | 71.593 | 0.1284 | -0.31% | 0.79x |
| 9 | TIA/USD | 71.186 | 0.2566 | +0.04% | 1.35x |
| 10 | ZEC/USD | 69.180 | 1035.72 | +0.22% | 0.46x |
| 11 | LINK/USD | 68.153 | 7.55158 | +0.31% | 0.12x |
| 12 | SUI/USD | 67.938 | 0.5612 | -0.11% | 2.03x |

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

- Persisted scans: 6168; predictions: 59907; observations: 3725248.
- Matured sampled outcomes across 1/6/24/48h: 186370; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 53169156651 · **Generation:** 6168 · **Legacy run:** 53169156651
**Main quote time:** 2027-01-01T17:03:58.310359+00:00 · **Legacy report time:** 2027-01-01T17:04:51.951712+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.6785 | 102.85 | +0.33% | 1.36x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | HYPE/USD | 72.85 | 78.57 | +0.55% | 0.28x | MODERATE 69/100 | VERY_HIGH 70/100 | Watch |
| 3 | DGAI/USD | 0.78185 | 78.42 | -0.26% | 0.91x | WEAK 39/100 | VERY_HIGH 74/100 | Watch |
| 4 | SUI/USD | 0.5612 | 77.74 | -0.11% | 2.03x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 5 | TIA/USD | 0.2566 | 74.91 | +0.04% | 1.35x | STRONG 72/100 | HIGH 60/100 | Watch |
| 6 | ADA/USD | 0.129105 | 70.46 | +0.00% | 0.22x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 7 | PUMP/USD | 0.003898 | 70.46 | -1.03% | 0.25x | WEAK 35/100 | EXTREME 86/100 | Do nothing |
| 8 | NIGHT/USD | 0.04305 | 68.49 | +0.07% | 0.15x | MODERATE 54/100 | VERY_HIGH 75/100 | Watch |
| 9 | ENA/USD | 0.1284 | 67.92 | -0.31% | 0.79x | WEAK 39/100 | HIGH 68/100 | Watch |
| 10 | STRK/USD | 0.07971 | 65.01 | -0.21% | 0.36x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 11 | ZEC/USD | 1035.72 | 64.87 | +0.22% | 0.46x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 12 | LINK/USD | 7.55158 | 60.88 | +0.31% | 0.12x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.679 | 89.74 | +0.33% | 1.36x | 20632 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | MON/USD | 0.00899 | 80.23 | +0.11% | 3.28x | 4429 | STRONG 80/100 | HIGH 61/100 | Watch |
| 3 | INJ/USD | 5.133 | 79.78 | +0.35% | 1.65x | 3922 | STRONG 85/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** NEAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
