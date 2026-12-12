# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T09:10:08.551259+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48955678052
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** afc7afcc07d08908732da1ef86c832ad49290bb8 (atomic ledger/results publication)
**Ledger generation:** 3885 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 747.3 | 93.935 | 82.901 | +4.23% | +0.27% | 1.97x | 3.5 | 2026-12-12T09:09:59.518476+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | SOL/USD | 57.84 | 62.016 | 60.856 | +0.96% | +0.14% | 1.05x | 1.7 | 2026-12-12T09:09:59.518476+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 3 | PONS/USD | 0.1326 | 61.959 | 68.835 | +10.96% | -0.60% | 0.61x | 15.1 | 2026-12-12T09:09:59.518476+00:00 | Not calibrated | WEAK 31/100 | EXTREME 94/100 | Do nothing | WATCH |
| 4 | HYPE/USD | 60.08 | 59.669 | 56.496 | +0.45% | +0.13% | 1.25x | 3.3 | 2026-12-12T09:09:59.518476+00:00 | Not calibrated | MODERATE 55/100 | HIGH 55/100 | Watch | WATCH |
| 5 | XBT/USD | 47633.2 | 59.322 | 65.437 | +1.49% | +0.25% | 0.26x | 0.0 | 2026-12-12T09:09:59.518476+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | ETH/USD | 1464.52 | 58.032 | 62.561 | +1.08% | +0.32% | 0.38x | 0.1 | 2026-12-12T09:09:59.518476+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | ADA/USD | 0.125728 | 57.117 | 47.500 | +0.50% | +0.26% | 1.83x | 4.2 | 2026-12-12T09:09:59.518476+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 8 | XRP/USD | 0.77988 | 55.196 | 60.172 | +0.75% | +0.08% | 0.46x | 0.1 | 2026-12-12T09:09:59.518476+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0478224 | 52.834 | 50.998 | +1.15% | +0.09% | 1.14x | 0.6 | 2026-12-12T09:09:59.518476+00:00 | Not calibrated | MODERATE 51/100 | HIGH 62/100 | Watch | WATCH |
| 10 | LINK/USD | 7.2568 | 50.507 | 53.246 | +0.40% | +0.14% | 0.66x | 4.1 | 2026-12-12T09:09:59.518476+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | SUI/USD | 0.5846 | 50.503 | 56.584 | +1.28% | +0.27% | 0.25x | 1.7 | 2026-12-12T09:09:59.518476+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | VVV/USD | 22.266 | 46.955 | 54.755 | +1.82% | +0.01% | 0.22x | 6.3 | 2026-12-12T09:09:59.518476+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 82.901 | 747.3 | +0.27% | 1.97x |
| 2 | PONS/USD | 68.835 | 0.1326 | -0.60% | 0.61x |
| 3 | XBT/USD | 65.437 | 47633.2 | +0.25% | 0.26x |
| 4 | ETH/USD | 62.561 | 1464.52 | +0.32% | 0.38x |
| 5 | SOL/USD | 60.856 | 57.84 | +0.14% | 1.05x |
| 6 | XRP/USD | 60.172 | 0.77988 | +0.08% | 0.46x |
| 7 | SUI/USD | 56.584 | 0.5846 | +0.27% | 0.25x |
| 8 | HYPE/USD | 56.496 | 60.08 | +0.13% | 1.25x |
| 9 | VVV/USD | 54.755 | 22.266 | +0.01% | 0.22x |
| 10 | LINK/USD | 53.246 | 7.2568 | +0.14% | 0.66x |
| 11 | XDG/USD | 50.998 | 0.0478224 | +0.09% | 1.14x |
| 12 | ADA/USD | 47.500 | 0.125728 | +0.26% | 1.83x |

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

- Persisted scans: 3885; predictions: 36857; observations: 2351170.
- Matured sampled outcomes across 1/6/24/48h: 106613; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 800 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48955678052 · **Generation:** 3885 · **Legacy run:** 48955678052
**Main quote time:** 2026-12-12T09:10:08.551259+00:00 · **Legacy report time:** 2026-12-12T09:10:45.245323+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 747.3 | 93.93 | +0.27% | 1.97x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 2 | SOL/USD ⭐ | 57.84 | 62.02 | +0.14% | 1.05x | MODERATE 66/100 | HIGH 62/100 | Watch |
| 3 | PONS/USD | 0.1326 | 61.96 | -0.60% | 0.61x | WEAK 31/100 | EXTREME 94/100 | Do nothing |
| 4 | HYPE/USD ⭐ | 60.08 | 59.67 | +0.13% | 1.25x | MODERATE 65/100 | HIGH 55/100 | Watch |
| 5 | XBT/USD | 47633.2 | 59.32 | +0.25% | 0.26x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 6 | ETH/USD | 1464.52 | 58.03 | +0.32% | 0.38x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 7 | ADA/USD | 0.125728 | 57.12 | +0.26% | 1.83x | STRONG 74/100 | HIGH 55/100 | Watch |
| 8 | XRP/USD | 0.77988 | 55.20 | +0.08% | 0.46x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 9 | XDG/USD ⭐ | 0.0478224 | 52.83 | +0.09% | 1.14x | MODERATE 61/100 | HIGH 62/100 | Watch |
| 10 | LINK/USD | 7.2568 | 50.51 | +0.14% | 0.66x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |
| 11 | SUI/USD | 0.5846 | 50.50 | +0.27% | 0.25x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 12 | VVV/USD | 22.266 | 46.95 | +0.01% | 0.22x | WEAK 43/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD ⭐ | 57.9 | 61.92 | +0.14% | 1.05x | 34553 | MODERATE 66/100 | HIGH 62/100 | Watch |
| 2 | XDG/USD ⭐ | 0.047872 | 58.73 | +0.09% | 1.14x | 4677 | MODERATE 64/100 | HIGH 62/100 | Watch |
| 3 | DGAI/USD | 0.78387 | 57.12 | +0.32% | 1.21x | 37106 | MODERATE 54/100 | VERY_HIGH 74/100 | Watch |
| 4 | HYPE/USD ⭐ | 60.08 | 55.50 | +0.13% | 1.25x | 10698 | MODERATE 63/100 | HIGH 55/100 | Watch |

**Same-run overlap:** SOL/USD, HYPE/USD, XDG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
