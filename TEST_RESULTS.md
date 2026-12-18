# Test Results

Command:

```bash
python -m unittest -v test_chatbot.py
```

Result:

```text
test_dataset_has_nine_records ... ok
test_company_year_pairs_are_unique ... ok
test_no_missing_core_values ... ok
test_values_are_numeric ... ok
test_empty_query ... ok
test_ratio_not_supported ... ok
test_unknown_company ... ok
test_apple_net_income_2024 ... ok
test_apple_operating_cash_flow_2025 ... ok
test_microsoft_revenue_2025 ... ok
test_tesla_assets_2025 ... ok
test_missing_year_defaults_to_latest ... ok
test_same_company_two_years ... ok
test_two_companies_one_year ... ok
test_highest_net_income_latest_year ... ok
test_lowest_operating_cash_flow_2024 ... ok
test_follow_up_year_keeps_company_and_metric ... ok
test_reset_clears_state ... ok
----------------------------------------------------------------------
Ran 18 tests in 0.031s

OK
```

## Manual Checks

| Query | Expected | Result |
|---|---|---|
| What was Microsoft's revenue in 2025? | 281,724 | Pass |
| What was Apple's net income in 2024? | 93,736 | Pass |
| What were Tesla's total assets in 2025? | 137,806 | Pass |
| What was Apple's operating cash flow in 2025? | 111,482 | Pass |
| Compare Microsoft's revenue in 2023 and 2025. | 211,915 and 281,724 | Pass |
| Compare Microsoft and Apple revenue in 2025. | 281,724 and 416,161 | Pass |
| Which company had the highest net income? | Apple, 112,010 | Pass |
| Which company had the lowest operating cash flow in 2024? | Tesla, 14,923 | Pass |
| Follow-up: What about 2024? | Keeps prior company and metric | Pass |
| Unknown company: Amazon | Helpful error message | Pass |
| Ratio question: profit margin | Scope limitation message | Pass |
