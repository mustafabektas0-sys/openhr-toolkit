# OpenHR Toolkit

OpenHR Toolkit is an early-stage open-source project for practical, privacy-conscious HR operations.
The first release focuses on **sample-data personnel and attendance tracking**.

> Status: prototype / v0.1.0. Not a payroll engine and not legal or tax advice.

## Features in this starter version

- View a small set of fictional employees.
- Record daily attendance using sample data.
- Calculate daily overtime against a configurable standard day.
- Export attendance records to CSV.
- Run automated tests for the calculation logic.

## Quick start

Requires Python 3.10 or newer.

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
streamlit run app.py
```

Open the local address shown by Streamlit in your browser.

## Privacy and security

- Use fictional data only in this prototype.
- Do not enter real employee names, Turkish ID numbers, addresses, salary details,
  health data, bank details, or other personal/sensitive information.
- This prototype stores data only in the running session and is not designed for
  production use, multi-user access, or statutory payroll calculations.

## Project roadmap

1. Validate attendance and shift rules with anonymized examples.
2. Add configurable shift templates and monthly summaries.
3. Add import/export validation and stronger automated tests.
4. Review privacy, security, accessibility, and documentation before any production use.

## Contributing

Bug reports, documentation improvements, and tests are welcome. Please do not submit
personal or confidential employee information in issues or pull requests.

## License

MIT. See [LICENSE](LICENSE).
