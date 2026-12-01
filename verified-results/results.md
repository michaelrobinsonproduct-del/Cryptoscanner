# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T18:33:27.733317+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46715359572
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 894a411a8c84b0428e458de4cbf29226c3103833 (atomic ledger/results publication)
**Ledger generation:** 2622 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 3.3091 | 103.061 | 90.414 | +5.47% | +0.23% | 2.15x | 5.7 | 2026-12-01T18:33:20.132742+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ENA/USD | 0.109 | 93.603 | 80.855 | +5.01% | +0.28% | 2.14x | 9.2 | 2026-12-01T18:33:20.132742+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ZEC/USD | 874.52 | 83.587 | 78.467 | +3.74% | +1.80% | 0.61x | 5.4 | 2026-12-01T18:33:20.132742+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | XBT/USD | 60502.8 | 82.100 | 66.335 | +1.62% | +0.15% | 3.15x | 0.0 | 2026-12-01T18:33:20.132742+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 5 | XRP/USD | 0.9534 | 78.945 | 63.239 | +1.22% | +0.14% | 5.91x | 0.6 | 2026-12-01T18:33:20.132742+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 6 | ETH/USD | 1683.34 | 78.646 | 63.328 | +1.19% | +0.06% | 6.96x | 0.1 | 2026-12-01T18:33:20.132742+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 7 | SOL/USD | 73.21 | 76.407 | 61.270 | +0.99% | +0.03% | 2.94x | 1.4 | 2026-12-01T18:33:20.132742+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 8 | VVV/USD | 25.122 | 68.878 | 69.206 | +3.06% | +0.46% | 0.74x | 9.2 | 2026-12-01T18:33:20.132742+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | XLM/USD | 0.126128 | 63.720 | 64.144 | +1.62% | -0.06% | 0.99x | 0.1 | 2026-12-01T18:33:20.132742+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 10 | SUI/USD | 0.6814 | 61.628 | 66.296 | +1.82% | +0.26% | 0.40x | 2.9 | 2026-12-01T18:33:20.132742+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | HYPE/USD | 68.94 | 59.775 | 64.265 | +1.43% | +0.26% | 0.42x | 1.4 | 2026-12-01T18:33:20.132742+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | WLFI/USD | 0.01436 | 58.714 | 67.649 | +9.79% | -1.50% | 0.86x | 27.9 | 2026-12-01T18:33:20.132742+00:00 | Not calibrated | WEAK 24/100 | EXTREME 89/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 90.414 | 3.3091 | +0.23% | 2.15x |
| 2 | ENA/USD | 80.855 | 0.109 | +0.28% | 2.14x |
| 3 | ZEC/USD | 78.467 | 874.52 | +1.80% | 0.61x |
| 4 | VVV/USD | 69.206 | 25.122 | +0.46% | 0.74x |
| 5 | WLFI/USD | 67.649 | 0.01436 | -1.50% | 0.86x |
| 6 | XBT/USD | 66.335 | 60502.8 | +0.15% | 3.15x |
| 7 | SUI/USD | 66.296 | 0.6814 | +0.26% | 0.40x |
| 8 | HYPE/USD | 64.265 | 68.94 | +0.26% | 0.42x |
| 9 | XLM/USD | 64.144 | 0.126128 | -0.06% | 0.99x |
| 10 | ETH/USD | 63.328 | 1683.34 | +0.06% | 6.96x |
| 11 | XRP/USD | 63.239 | 0.9534 | +0.14% | 5.91x |
| 12 | SOL/USD | 61.270 | 73.21 | +0.03% | 2.94x |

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

- Persisted scans: 2622; predictions: 23660; observations: 1589378.
- Matured sampled outcomes across 1/6/24/48h: 63167; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 217 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46715359572 · **Generation:** 2622 · **Legacy run:** 46715359572
**Main quote time:** 2026-12-01T18:33:27.733317+00:00 · **Legacy report time:** 2026-12-01T18:34:36.620858+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 3.3091 | 103.06 | +0.23% | 2.15x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ENA/USD ⭐ | 0.109 | 93.60 | +0.28% | 2.14x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ZEC/USD | 874.52 | 83.59 | +1.80% | 0.61x | STRONG 72/100 | VERY_HIGH 70/100 | Watch |
| 4 | XBT/USD ⭐ | 60502.8 | 82.10 | +0.15% | 3.15x | STRONG 96/100 | HIGH 55/100 | Watch |
| 5 | XRP/USD | 0.9534 | 78.94 | +0.14% | 5.91x | STRONG 84/100 | HIGH 55/100 | Watch |
| 6 | ETH/USD | 1683.34 | 78.65 | +0.06% | 6.96x | STRONG 84/100 | HIGH 55/100 | Watch |
| 7 | SOL/USD | 73.21 | 76.41 | +0.03% | 2.94x | STRONG 83/100 | HIGH 55/100 | Watch |
| 8 | VVV/USD | 25.122 | 68.88 | +0.46% | 0.74x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 9 | XLM/USD | 0.126128 | 63.72 | -0.06% | 0.99x | WEAK 37/100 | HIGH 68/100 | Watch |
| 10 | SUI/USD | 0.6814 | 61.63 | +0.26% | 0.40x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 11 | HYPE/USD | 68.94 | 59.77 | +0.26% | 0.42x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 12 | WLFI/USD | 0.01436 | 58.71 | -1.50% | 0.86x | WEAK 24/100 | EXTREME 89/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 3.3144 | 93.82 | +0.23% | 2.15x | 19593 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ENA/USD ⭐ | 0.1091 | 87.62 | +0.28% | 2.14x | 5120 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XBT/USD ⭐ | 60546.4 | 80.75 | +0.15% | 3.15x | 175729 | STRONG 95/100 | HIGH 55/100 | Watch |
| 4 | OP/USD | 0.07435 | 79.40 | +0.56% | 3.64x | 1009 | STRONG 95/100 | HIGH 60/100 | Consider small entry |
| 5 | DOT/USD | 0.6771 | 69.10 | +0.25% | 1.04x | 8816 | STRONG 70/100 | HIGH 67/100 | Watch |

**Same-run overlap:** NEAR/USD, ENA/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
