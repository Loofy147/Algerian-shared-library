# Catalog fixture format

[Catalog data](catalog.json) uses synthetic identifiers. The request and response match the [wire example](../docs/invocation.md). The parse is fixed for the entire fixture.

Each case contains a name, a list of row keys, request overrides and an expected result. The runner applies `as_of` to the request and `lot_ref` to its inputs. An integer denotes a successful quantity in pieces. A field name denotes a clarification. The string `conflict` denotes irreconcilable rows.

Each row follows the order in `columns`. A row key identifies a fixture record only. Rows selected together form one snapshot. These fixtures are independent and do not simulate persistent state.
