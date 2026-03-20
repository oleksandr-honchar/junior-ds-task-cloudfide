## Solution Logic

The `add_virtual_column` function follows a strict validation and execution pipeline to ensure data integrity:

* **Strict Validation:** Uses Regex (`^[A-Za-z_]+$`) to verify that the new column name and all operands follow standard naming conventions.
* **Binary Operations:** Identifies exactly one mathematical operator (`+`, `-`, or `*`) to ensure a robust, unambiguous operation.
* **Data Integrity:** Verifies that both operands extracted from the `role` string exist as valid columns within the input DataFrame.
* **Immutability:** Operates on a copy of the original DataFrame (`df.copy()`) to prevent accidental modification of the source data.
* **Fail-Safe Error Handling:** Returns an empty DataFrame (`pd.DataFrame([])`) if any naming, existence or operator validation step fails.