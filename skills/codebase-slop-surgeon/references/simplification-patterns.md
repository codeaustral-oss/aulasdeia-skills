# Simplification patterns and counterexamples

## TypeScript — constrain the state space

Before, rendering silently gives loading precedence over errors and data.

```ts
type View = {
  isLoading: boolean
  isError: boolean
  hasData: boolean
  data?: string
}

function label(v: View): string {
  if (v.isLoading) return "Loading"
  if (v.isError) return "Failed"
  if (v.hasData && v.data !== undefined) return v.data
  return "Empty"
}
```

After, construct a variant at each transition. Preserve the empty string.

```ts
type View =
  | { kind: "loading" }
  | { kind: "failed" }
  | { kind: "ready", data: string }
  | { kind: "empty" }

function unreachable(value: never): never {
  throw new Error("Unhandled view")
}

function label(v: View): string {
  switch (v.kind) {
    case "loading": return "Loading"
    case "failed": return "Failed"
    case "ready": return v.data
    case "empty": return "Empty"
    default: return unreachable(v)
  }
}
```

Enumerate the eight flag combinations against missing, empty and nonempty data.
Compare old labels with new labels through a temporary converter that follows
the original priority. Migrate producers before removing the converter.
If another consumer reads stale data while loading, model a refreshing variant.
Preserve the external format until all readers migrate.

## Python — remove an empty service

Before, the service contributes one extra call frame.

```python
class PriceService:
    def __init__(self, catalog):
        self.catalog = catalog

    def price(self, sku):
        return self.catalog.price(sku)


def quote(catalog, sku):
    return PriceService(catalog).price(sku)
```

After, the catalog remains injectable.

```python
def quote(catalog, sku):
    return catalog.price(sku)
```

Compare both versions using the same contract test.

```python
from unittest.mock import Mock

def check_quote(quote):
    catalog = Mock()
    result = object()
    catalog.price.return_value = result
    assert quote(catalog, "A") is result
    catalog.price.assert_called_once_with("A")
    failure = LookupError("missing")
    catalog.price.side_effect = failure
    try:
        quote(catalog, "B")
    except LookupError as caught:
        assert caught is failure
    else:
        raise AssertionError("lost catalog error")
    assert catalog.price.call_count == 2
```

Keep the service if its constructor establishes a transaction, the class is a
public extension point or a decorator owns instrumentation. Check runtime
registries as well as direct references before removing the class.

## Go — preserve short-circuit order

Before, a nested pipeline decides whether to persist a record.

```go
func save(r *Record, allowed func() bool, put func(*Record) error) error {
    if r != nil {
        if allowed() {
            if r.Valid() {
                return put(r)
            }
            return ErrInvalid
        }
        return ErrDenied
    }
    return ErrMissing
}
```

After, the successful path is the last statement.

```go
func save(r *Record, allowed func() bool, put func(*Record) error) error {
    if r == nil {
        return ErrMissing
    }
    if !allowed() {
        return ErrDenied
    }
    if !r.Valid() {
        return ErrInvalid
    }
    return put(r)
}
```

| Input | Calls in order | Result |
| --- | --- | --- |
| Missing | None | ErrMissing |
| Denied and invalid | allowed | ErrDenied |
| Allowed and invalid | allowed, Valid | ErrInvalid |
| Allowed and valid | allowed, Valid, put | Exact put result |

Use spies for order and a sentinel write failure for identity.
Moving validation ahead of permission checks would expose information
about records the caller cannot access. Keep existing defer placement.

## Rule of Three — distinguish policy from arithmetic

Three screens compute invoice totals in integer cents. Two round tax per
line and one rounds after aggregating. A shared tax helper with a boolean
switch hides the difference. Keep rounding policy local. Extract only a
shared operation such as summing already-rounded cents if all callers
agree on currency, overflow behavior and handling of missing amounts.
Test zero, negative adjustments and the first rounding boundary.

## Prevent generated code from adding new debt

Merge these options into the project's existing TypeScript configuration.

```json
{
  "compilerOptions": {
    "strict": true,
    "noUnusedLocals": true,
    "noUnusedParameters": true,
    "noUncheckedIndexedAccess": true,
    "noFallthroughCasesInSwitch": true
  }
}
```

For a flat ESLint setup that already registers the TypeScript plugin and
provides type information, merge this entry after the existing presets.

```js
export default [{
  files: ["**/*.ts", "**/*.tsx"],
  rules: {
    "complexity": ["error", 10],
    "max-depth": ["error", 3],
    "no-empty": "error",
    "@typescript-eslint/switch-exhaustiveness-check": "error"
  }
}]
```

For an existing Ruff configuration, merge the following selections.

```toml
[tool.ruff.lint]
extend-select = ["F401", "F841", "C901", "SIM102", "S110"]

[tool.ruff.lint.mccabe]
max-complexity = 10
```

Verify detection with an unused local, a fourth nested conditional, a
missing union arm and an empty exception handler in temporary fixtures.
Record the exact rule IDs. Remove fixtures and run the complete checks.
Use the same thresholds for generated patches and hand-written code.
