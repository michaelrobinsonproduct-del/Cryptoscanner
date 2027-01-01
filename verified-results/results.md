# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T13:17:19.548968+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53142997141
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6a953827ff40799bc3d15da63f3a5182491e39f4 (atomic ledger/results publication)
**Ledger generation:** 6153 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.7157 | 96.281 | 97.422 | +8.75% | +0.76% | 0.50x | 5.2 | 2027-01-01T13:17:11.335338+00:00 | Not calibrated | STRONG 78/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | STRK/USD | 0.0809 | 92.764 | 84.172 | +4.87% | -1.28% | 3.86x | 9.9 | 2027-01-01T13:17:11.335338+00:00 | Not calibrated | STRONG 76/100 | HIGH 65/100 | Do nothing | WATCH |
| 3 | WLD/USD | 0.238 | 92.684 | 73.240 | +5.50% | +0.89% | 19.58x | 4.2 | 2027-01-01T13:17:11.335338+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | USELESS/USD | 0.10333 | 85.485 | 75.517 | +6.41% | +0.94% | 1.52x | 21.3 | 2027-01-01T13:17:11.335338+00:00 | Not calibrated | STRONG 78/100 | HIGH 67/100 | Consider small entry | WATCH |
| 5 | SOL/USD | 60.88 | 84.552 | 67.656 | +1.93% | +0.38% | 14.97x | 1.6 | 2027-01-01T13:17:11.335338+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | TIA/USD | 0.2667 | 80.987 | 75.502 | +9.98% | +0.19% | 1.45x | 3.8 | 2027-01-01T13:17:11.335338+00:00 | Not calibrated | STRONG 75/100 | HIGH 60/100 | Watch | WATCH |
| 7 | NIGHT/USD | 0.04323 | 80.589 | 79.178 | +6.56% | +0.56% | 0.86x | 4.6 | 2027-01-01T13:17:11.335338+00:00 | Not calibrated | STRONG 70/100 | HIGH 67/100 | Watch | WATCH |
| 8 | ETH/USD | 1618.18 | 80.393 | 64.035 | +1.30% | +0.27% | 3.51x | 0.1 | 2027-01-01T13:17:11.335338+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | HYPE/USD | 72.34 | 78.175 | 77.223 | +3.37% | +0.92% | 0.63x | 2.8 | 2027-01-01T13:17:11.335338+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | ADA/USD | 0.129016 | 74.945 | 77.417 | +3.55% | +0.61% | 0.45x | 4.8 | 2027-01-01T13:17:11.335338+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | DRIFT/USD | 0.00657 | 67.851 | 74.925 | +9.85% | +0.15% | 0.22x | 3.0 | 2027-01-01T13:17:11.335338+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 12 | XRP/USD | 0.74951 | 67.410 | 64.709 | +1.45% | +0.33% | 1.11x | 0.9 | 2027-01-01T13:17:11.335338+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 97.422 | 2.7157 | +0.76% | 0.50x |
| 2 | STRK/USD | 84.172 | 0.0809 | -1.28% | 3.86x |
| 3 | NIGHT/USD | 79.178 | 0.04323 | +0.56% | 0.86x |
| 4 | ADA/USD | 77.417 | 0.129016 | +0.61% | 0.45x |
| 5 | HYPE/USD | 77.223 | 72.34 | +0.92% | 0.63x |
| 6 | USELESS/USD | 75.517 | 0.10333 | +0.94% | 1.52x |
| 7 | TIA/USD | 75.502 | 0.2667 | +0.19% | 1.45x |
| 8 | DRIFT/USD | 74.925 | 0.00657 | +0.15% | 0.22x |
| 9 | WLD/USD | 73.240 | 0.238 | +0.89% | 19.58x |
| 10 | SOL/USD | 67.656 | 60.88 | +0.38% | 14.97x |
| 11 | XRP/USD | 64.709 | 0.74951 | +0.33% | 1.11x |
| 12 | ETH/USD | 64.035 | 1618.18 | +0.27% | 3.51x |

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

- Persisted scans: 6153; predictions: 59727; observations: 3716159.
- Matured sampled outcomes across 1/6/24/48h: 185566; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1402 (sampled only; not a success-rate estimate).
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

**Writer:** 53142997141 · **Generation:** 6153 · **Legacy run:** 53142997141
**Main quote time:** 2027-01-01T13:17:19.548968+00:00 · **Legacy report time:** 2027-01-01T13:18:15.918000+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 2.7157 | 96.28 | +0.76% | 0.50x | STRONG 78/100 | VERY_HIGH 70/100 | Watch |
| 2 | STRK/USD | 0.0809 | 92.76 | -1.28% | 3.86x | STRONG 76/100 | HIGH 65/100 | Do nothing |
| 3 | WLD/USD ⭐ | 0.238 | 92.68 | +0.89% | 19.58x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | USELESS/USD ⭐ | 0.10333 | 85.49 | +0.94% | 1.52x | STRONG 88/100 | HIGH 67/100 | Consider small entry |
| 5 | SOL/USD | 60.88 | 84.55 | +0.38% | 14.97x | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 6 | TIA/USD ⭐ | 0.2667 | 80.99 | +0.19% | 1.45x | STRONG 85/100 | HIGH 60/100 | Watch |
| 7 | NIGHT/USD | 0.04323 | 80.59 | +0.56% | 0.86x | STRONG 70/100 | HIGH 67/100 | Watch |
| 8 | ETH/USD | 1618.18 | 80.39 | +0.27% | 3.51x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 9 | HYPE/USD | 72.34 | 78.18 | +0.92% | 0.63x | MODERATE 69/100 | VERY_HIGH 70/100 | Watch |
| 10 | ADA/USD | 0.129016 | 74.94 | +0.61% | 0.45x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 11 | DRIFT/USD | 0.00657 | 67.85 | +0.15% | 0.22x | MODERATE 54/100 | VERY_HIGH 82/100 | Watch |
| 12 | XRP/USD | 0.74951 | 67.41 | +0.33% | 1.11x | MODERATE 69/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD | 0.003835 | 92.21 | +2.08% | 3.20x | 5043 | STRONG 96/100 | HIGH 61/100 | Consider small entry |
| 2 | DOT/USD | 0.5419 | 87.89 | +0.39% | 1.31x | 8829 | STRONG 89/100 | HIGH 55/100 | Watch |
| 3 | SUI/USD | 0.562 | 87.11 | +0.82% | 3.38x | 6600 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 4 | WLD/USD ⭐ | 0.2377 | 84.79 | +0.89% | 19.58x | 4583 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | USELESS/USD ⭐ | 0.10352 | 81.74 | +0.94% | 1.52x | 4357 | STRONG 91/100 | HIGH 61/100 | Consider small entry |
| 6 | TIA/USD ⭐ | 0.2668 | 81.31 | +0.19% | 1.45x | 4091 | STRONG 86/100 | HIGH 60/100 | Watch |

**Same-run overlap:** WLD/USD, USELESS/USD, TIA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
