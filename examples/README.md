# typed-time-provider examples

Run from project root after installing the package in editable mode:

```bash
python -m pip install -e ".[dev]"

python -m examples.basic_wall_clock_usage
python -m examples.basic_time_formatter_usage
python -m examples.basic_monotonic_clock_usage
python -m examples.dependency_injection_usage
python -m examples.runtime_contract_validation_usage
python -m examples.semantic_time_units_usage
```

The examples show:

* wall-clock UNIX timestamp capture
* timestamp formatting
* monotonic elapsed-time and deadline checks
* dependency injection through protocols
* runtime contract validation at composition boundaries
* semantic typed time units