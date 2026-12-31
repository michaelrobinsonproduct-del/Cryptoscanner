# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T11:17:06.227474+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52953812765
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 675439fc62dc1df87df0dfa87efe10bbb11fb584 (atomic ledger/results publication)
**Ledger generation:** 6045 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 1064.68 | 109.477 | 96.619 | +9.38% | +1.46% | 1.55x | 6.8 | 2026-12-31T11:16:58.727637+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | CC/USD | 0.10543 | 109.128 | 95.262 | +8.32% | +0.77% | 2.00x | 9.5 | 2026-12-31T11:16:58.727637+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | HYPE/USD | 71.22 | 107.902 | 98.596 | +7.63% | +0.55% | 1.66x | 2.8 | 2026-12-31T11:16:58.727637+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | PUMP/USD | 0.003632 | 95.348 | 77.868 | +4.31% | +0.50% | 4.16x | 5.5 | 2026-12-31T11:16:58.727637+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | DASH/USD | 36.084 | 88.589 | 87.429 | +5.46% | +0.55% | 0.84x | 8.9 | 2026-12-31T11:16:58.727637+00:00 | Not calibrated | STRONG 74/100 | HIGH 62/100 | Watch | WATCH |
| 6 | STRK/USD | 0.08138 | 85.610 | 95.078 | +10.59% | -0.68% | 0.40x | 9.8 | 2026-12-31T11:16:58.727637+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | LIGHTER/USD | 2.576 | 83.466 | 85.947 | +7.07% | +0.20% | 0.65x | 11.6 | 2026-12-31T11:16:58.727637+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | LTC/USD | 41.27 | 81.208 | 71.924 | +2.76% | +0.17% | 1.84x | 4.8 | 2026-12-31T11:16:58.727637+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 9 | ATOM/USD | 0.9753 | 75.856 | 72.241 | +6.50% | -0.08% | 1.40x | 10.3 | 2026-12-31T11:16:58.727637+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 10 | NEAR/USD | 2.6402 | 75.319 | 76.037 | +3.57% | -0.00% | 0.93x | 8.0 | 2026-12-31T11:16:58.727637+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 11 | GBP/USD | 1.27537 | 71.770 | 56.934 | +0.43% | -0.03% | 2.98x | 2.1 | 2026-12-31T11:16:58.727637+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 12 | ETH/USD | 1636.18 | 71.121 | 72.751 | +2.61% | +0.37% | 0.65x | 1.0 | 2026-12-31T11:16:58.727637+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 98.596 | 71.22 | +0.55% | 1.66x |
| 2 | ZEC/USD | 96.619 | 1064.68 | +1.46% | 1.55x |
| 3 | CC/USD | 95.262 | 0.10543 | +0.77% | 2.00x |
| 4 | STRK/USD | 95.078 | 0.08138 | -0.68% | 0.40x |
| 5 | DASH/USD | 87.429 | 36.084 | +0.55% | 0.84x |
| 6 | LIGHTER/USD | 85.947 | 2.576 | +0.20% | 0.65x |
| 7 | PUMP/USD | 77.868 | 0.003632 | +0.50% | 4.16x |
| 8 | NEAR/USD | 76.037 | 2.6402 | -0.00% | 0.93x |
| 9 | ETH/USD | 72.751 | 1636.18 | +0.37% | 0.65x |
| 10 | ATOM/USD | 72.241 | 0.9753 | -0.08% | 1.40x |
| 11 | LTC/USD | 71.924 | 41.27 | +0.17% | 1.84x |
| 12 | GBP/USD | 56.934 | 1.27537 | -0.03% | 2.98x |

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

- Persisted scans: 6045; predictions: 58560; observations: 3650767.
- Matured sampled outcomes across 1/6/24/48h: 180016; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1245 (sampled only; not a success-rate estimate).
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

**Writer:** 52953812765 · **Generation:** 6045 · **Legacy run:** 52953812765
**Main quote time:** 2026-12-31T11:17:06.227474+00:00 · **Legacy report time:** 2026-12-31T11:17:57.122572+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 1064.68 | 109.48 | +1.46% | 1.55x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | CC/USD ⭐ | 0.10543 | 109.13 | +0.77% | 2.00x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | HYPE/USD ⭐ | 71.22 | 107.90 | +0.55% | 1.66x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | PUMP/USD ⭐ | 0.003632 | 95.35 | +0.50% | 4.16x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | DASH/USD | 36.084 | 88.59 | +0.55% | 0.84x | STRONG 74/100 | HIGH 62/100 | Watch |
| 6 | STRK/USD | 0.08138 | 85.61 | -0.68% | 0.40x | MODERATE 48/100 | VERY_HIGH 76/100 | Watch |
| 7 | LIGHTER/USD | 2.576 | 83.47 | +0.20% | 0.65x | MODERATE 57/100 | VERY_HIGH 76/100 | Watch |
| 8 | LTC/USD ⭐ | 41.27 | 81.21 | +0.17% | 1.84x | STRONG 86/100 | HIGH 55/100 | Watch |
| 9 | ATOM/USD | 0.9753 | 75.86 | -0.08% | 1.40x | MODERATE 53/100 | VERY_HIGH 72/100 | Watch |
| 10 | NEAR/USD | 2.6402 | 75.32 | -0.00% | 0.93x | WEAK 43/100 | HIGH 68/100 | Watch |
| 11 | GBP/USD | 1.27537 | 71.77 | -0.03% | 2.98x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 12 | ETH/USD | 1636.18 | 71.12 | +0.37% | 0.65x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 71.44 | 98.68 | +0.55% | 1.66x | 17984 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PUMP/USD ⭐ | 0.003632 | 95.75 | +0.50% | 4.16x | 6971 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | CC/USD ⭐ | 0.10543 | 93.07 | +0.77% | 2.00x | 17623 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | ZEC/USD ⭐ | 1066.34 | 91.61 | +1.46% | 1.55x | 48879 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | DRV/USD | 0.3265 | 83.10 | +0.17% | 1.20x | 2035 | MODERATE 67/100 | HIGH 67/100 | Watch |
| 6 | LTC/USD ⭐ | 41.3 | 80.26 | +0.17% | 1.84x | 19546 | STRONG 85/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ZEC/USD, CC/USD, HYPE/USD, PUMP/USD, LTC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
