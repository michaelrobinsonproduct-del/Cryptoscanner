# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T14:01:49.984802+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53147995137
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2b92f807af31d8ecff0308a7f230e124551e0582 (atomic ledger/results publication)
**Ledger generation:** 6156 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | USELESS/USD | 0.10747 | 102.315 | 80.287 | +10.67% | +1.77% | 2.32x | 14.0 | 2027-01-01T14:01:43.210954+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | ADA/USD | 0.130728 | 98.982 | 87.297 | +4.92% | +0.51% | 1.91x | 4.3 | 2027-01-01T14:01:43.210954+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | VVV/USD | 37.041 | 98.576 | 89.821 | +6.63% | +0.78% | 1.49x | 5.7 | 2027-01-01T14:01:43.210954+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Watch | WATCH |
| 4 | ENA/USD | 0.1288 | 90.923 | 75.923 | +5.40% | +0.00% | 5.97x | 7.8 | 2027-01-01T14:01:43.210954+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 5 | NEAR/USD | 2.6984 | 89.912 | 97.587 | +8.05% | -0.51% | 0.49x | 4.8 | 2027-01-01T14:01:43.210954+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | SUI/USD | 0.5646 | 88.343 | 73.874 | +2.82% | -0.11% | 2.69x | 1.8 | 2027-01-01T14:01:43.210954+00:00 | Not calibrated | STRONG 74/100 | HIGH 61/100 | Watch | WATCH |
| 7 | NIGHT/USD | 0.04351 | 83.501 | 80.444 | +7.25% | +0.12% | 1.25x | 2.3 | 2027-01-01T14:01:43.210954+00:00 | Not calibrated | MODERATE 67/100 | HIGH 67/100 | Watch | WATCH |
| 8 | PUMP/USD | 0.003838 | 80.394 | 74.319 | +4.52% | -0.93% | 2.07x | 5.2 | 2027-01-01T14:01:43.210954+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 9 | HYPE/USD | 72.47 | 79.700 | 78.527 | +3.56% | +0.15% | 1.04x | 2.8 | 2027-01-01T14:01:43.210954+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 10 | DOT/USD | 0.5448 | 70.914 | 69.125 | +4.47% | -0.17% | 1.26x | 1.8 | 2027-01-01T14:01:43.210954+00:00 | Not calibrated | MODERATE 45/100 | HIGH 61/100 | Watch | WATCH |
| 11 | XRP/USD | 0.75085 | 63.248 | 66.246 | +1.64% | -0.12% | 0.76x | 0.4 | 2027-01-01T14:01:43.210954+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 12 | ZEC/USD | 1026.92 | 62.308 | 65.354 | +1.56% | +0.22% | 0.58x | 1.2 | 2027-01-01T14:01:43.210954+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 97.587 | 2.6984 | -0.51% | 0.49x |
| 2 | VVV/USD | 89.821 | 37.041 | +0.78% | 1.49x |
| 3 | ADA/USD | 87.297 | 0.130728 | +0.51% | 1.91x |
| 4 | NIGHT/USD | 80.444 | 0.04351 | +0.12% | 1.25x |
| 5 | USELESS/USD | 80.287 | 0.10747 | +1.77% | 2.32x |
| 6 | HYPE/USD | 78.527 | 72.47 | +0.15% | 1.04x |
| 7 | ENA/USD | 75.923 | 0.1288 | +0.00% | 5.97x |
| 8 | PUMP/USD | 74.319 | 0.003838 | -0.93% | 2.07x |
| 9 | SUI/USD | 73.874 | 0.5646 | -0.11% | 2.69x |
| 10 | DOT/USD | 69.125 | 0.5448 | -0.17% | 1.26x |
| 11 | XRP/USD | 66.246 | 0.75085 | -0.12% | 0.76x |
| 12 | ZEC/USD | 65.354 | 1026.92 | +0.22% | 0.58x |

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

- Persisted scans: 6156; predictions: 59763; observations: 3717977.
- Matured sampled outcomes across 1/6/24/48h: 185698; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1402 (sampled only; not a success-rate estimate).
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

**Writer:** 53147995137 · **Generation:** 6156 · **Legacy run:** 53147995137
**Main quote time:** 2027-01-01T14:01:49.984802+00:00 · **Legacy report time:** 2027-01-01T14:02:32.006014+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | USELESS/USD ⭐ | 0.10747 | 102.32 | +1.77% | 2.32x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | ADA/USD ⭐ | 0.130728 | 98.98 | +0.51% | 1.91x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | VVV/USD ⭐ | 37.041 | 98.58 | +0.78% | 1.49x | STRONG 100/100 | HIGH 55/100 | Watch |
| 4 | ENA/USD | 0.1288 | 90.92 | +0.00% | 5.97x | STRONG 90/100 | HIGH 55/100 | Watch |
| 5 | NEAR/USD | 2.6984 | 89.91 | -0.51% | 0.49x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 6 | SUI/USD | 0.5646 | 88.34 | -0.11% | 2.69x | STRONG 74/100 | HIGH 61/100 | Watch |
| 7 | NIGHT/USD ⭐ | 0.04351 | 83.50 | +0.12% | 1.25x | STRONG 77/100 | HIGH 67/100 | Watch |
| 8 | PUMP/USD | 0.003838 | 80.39 | -0.93% | 2.07x | STRONG 70/100 | HIGH 61/100 | Watch |
| 9 | HYPE/USD ⭐ | 72.47 | 79.70 | +0.15% | 1.04x | STRONG 75/100 | HIGH 62/100 | Watch |
| 10 | DOT/USD | 0.5448 | 70.91 | -0.17% | 1.26x | MODERATE 45/100 | HIGH 61/100 | Watch |
| 11 | XRP/USD | 0.75085 | 63.25 | -0.12% | 0.76x | WEAK 37/100 | HIGH 68/100 | Watch |
| 12 | ZEC/USD | 1026.92 | 62.31 | +0.22% | 0.58x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ADA/USD ⭐ | 0.130884 | 100.00 | +0.51% | 1.91x | 14003 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 37.03 | 89.07 | +0.78% | 1.49x | 7669 | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | USELESS/USD ⭐ | 0.10727 | 87.94 | +1.77% | 2.32x | 4481 | STRONG 99/100 | HIGH 67/100 | Consider small entry |
| 4 | NIGHT/USD ⭐ | 0.04353 | 85.72 | +0.12% | 1.25x | 6543 | STRONG 78/100 | HIGH 67/100 | Watch |
| 5 | HYPE/USD ⭐ | 72.49 | 84.63 | +0.15% | 1.04x | 12815 | STRONG 77/100 | HIGH 62/100 | Watch |

**Same-run overlap:** USELESS/USD, ADA/USD, VVV/USD, NIGHT/USD, HYPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
